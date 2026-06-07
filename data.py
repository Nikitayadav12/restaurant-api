import pandas as pd
from pathlib import Path

CSV_PATH = Path(__file__).parent / "restaurants.csv"


def load_data() -> pd.DataFrame:
    df = pd.read_csv(CSV_PATH, encoding='latin-1')

    # Rename columns to clean snake_case
    df = df.rename(columns={
        'Restaurant ID': 'restaurant_id',
        'Restaurant Name': 'name',
        'City': 'city',
        'Cuisines': 'cuisines',
        'Average Cost for two': 'average_cost_for_two',
        'Currency': 'currency',
        'Has Online delivery': 'has_online_delivery',
        'Aggregate rating': 'aggregate_rating',
        'Rating text': 'rating_text',
        'Votes': 'votes',
    })

    # Keep only needed columns
    df = df[[
        'restaurant_id', 'name', 'city', 'cuisines',
        'average_cost_for_two', 'currency',
        'has_online_delivery', 'aggregate_rating',
        'rating_text', 'votes'
    ]]

    # Drop rows with missing cuisines or rating
    df = df.dropna(subset=['cuisines', 'aggregate_rating'])

    # Remove unrated restaurants
    df = df[df['aggregate_rating'] > 0]

    return df


def filter_by_cuisine(df: pd.DataFrame, cuisine: str) -> pd.DataFrame:
    return df[df['cuisines'].str.contains(cuisine, case=False, na=False)]


def filter_by_city(df: pd.DataFrame, city: str) -> pd.DataFrame:
    return df[df['city'].str.lower() == city.lower()]


def filter_by_min_rating(df: pd.DataFrame, min_rating: float) -> pd.DataFrame:
    return df[df['aggregate_rating'] >= min_rating]


def filter_by_delivery(df: pd.DataFrame, delivery: bool) -> pd.DataFrame:
    value = "Yes" if delivery else "No"
    return df[df['has_online_delivery'] == value]


def get_top_n(df: pd.DataFrame, n: int) -> pd.DataFrame:
    return df.sort_values('aggregate_rating', ascending=False).head(n)