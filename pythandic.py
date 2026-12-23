from pydantic import BaseModel


class DayPlan(BaseModel):
    day: str
    activities: list[str]


class TravelItinerary(BaseModel):
    destination: str
    trip_duration_days: int
    budget_category: str
    top_attractions: list[str]
    daily_plan: list[DayPlan]