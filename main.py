from fastapi import FastAPI, Query, HTTPException
from typing import Optional
from models import Restaurant, RecommendationResponse
from data import (
    load_data,
    filter_by_cuisine,
    filter_by_city,
    filter_by_min_rating,
    filter_by_delivery,
    get_top_n,
)

app = FastAPI(
    title="Restaurant Recommendation API",
    description="Filter and discover 9500+ real restaurants by cuisine, city, rating, and delivery options. Data source: Zomato dataset.",
    version="1.0.0",
)

# Load data once on startup
df = load_data()


@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Restaurant Recommendation API is running.",
        "docs": "/docs",
        "total_restaurants": len(df),
    }


@app.get("/restaurants", response_model=RecommendationResponse, tags=["Restaurants"])
def get_restaurants(
    cuisine: Optional[str] = Query(None, description="Filter by cuisine e.g. Italian, Chinese, Biryani"),
    city: Optional[str] = Query(None, description="Filter by city e.g. Mumbai, Dubai, London"),
    min_rating: Optional[float] = Query(None, ge=0.0, le=5.0, description="Minimum aggregate rating (0-5)"),
    delivery: Optional[bool] = Query(None, description="Filter by online delivery availability"),
    top: Optional[int] = Query(None, ge=1, le=100, description="Return top N restaurants by rating"),
):
    result = df.copy()
    filters_applied = {}

    if cuisine:
        result = filter_by_cuisine(result, cuisine)
        filters_applied["cuisine"] = cuisine

    if city:
        result = filter_by_city(result, city)
        filters_applied["city"] = city

    if min_rating is not None:
        result = filter_by_min_rating(result, min_rating)
        filters_applied["min_rating"] = min_rating

    if delivery is not None:
        result = filter_by_delivery(result, delivery)
        filters_applied["delivery"] = delivery

    if top:
        result = get_top_n(result, top)
        filters_applied["top"] = top

    restaurants = [Restaurant(**row) for row in result.to_dict(orient="records")]

    return RecommendationResponse(
        total=len(restaurants),
        filters_applied=filters_applied,
        restaurants=restaurants,
    )


@app.get("/restaurants/cuisines", tags=["Meta"])
def get_cuisines():
    """Get all unique cuisine types in the dataset."""
    all_cuisines = df['cuisines'].str.split(',').explode().str.strip()
    unique_cuisines = sorted(all_cuisines.dropna().unique().tolist())
    return {"total": len(unique_cuisines), "cuisines": unique_cuisines}


@app.get("/restaurants/cities", tags=["Meta"])
def get_cities():
    """Get all unique cities in the dataset."""
    cities = sorted(df['city'].dropna().unique().tolist())
    return {"total": len(cities), "cities": cities}


@app.get("/restaurants/{restaurant_id}", response_model=Restaurant, tags=["Restaurants"])
def get_restaurant_by_id(restaurant_id: int):
    """Get a single restaurant by its ID."""
    row = df[df['restaurant_id'] == restaurant_id]
    if row.empty:
        raise HTTPException(
            status_code=404,
            detail=f"Restaurant with id {restaurant_id} not found."
        )
    return Restaurant(**row.iloc[0].to_dict())