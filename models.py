from pydantic import BaseModel
from typing import Optional


class Restaurant(BaseModel):
    restaurant_id: int
    name: str
    city: str
    cuisines: str
    average_cost_for_two: int
    currency: str
    has_online_delivery: str
    aggregate_rating: float
    rating_text: str
    votes: int


class RecommendationResponse(BaseModel):
    total: int
    filters_applied: dict
    restaurants: list[Restaurant]