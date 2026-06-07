# Restaurant Recommendation API

A FastAPI REST service serving 9500+ real restaurants with filtering by cuisine, city, rating, and delivery.

## Tech Stack
- Python 3.13, FastAPI, Pandas, Pydantic, Uvicorn

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /restaurants | List/filter restaurants |
| GET | /restaurants?cuisine=Italian | Filter by cuisine |
| GET | /restaurants?city=Mumbai&min_rating=4.0 | Filter by city + rating |
| GET | /restaurants?delivery=true&top=10 | Top 10 with delivery |
| GET | /restaurants/{id} | Get restaurant by ID |
| GET | /restaurants/cuisines | All cuisine types |
| GET | /restaurants/cities | All cities |

## Run Locally
```bash
git clone https://github.com/Nikitayadav12/restaurant-api.git
cd restaurant-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000/docs