from typing import List

from knowledge_bases import (
    TOURIST_PLACES_KB, WINE_ONTOLOGY_KB, FOOD_KB,
    RESTAURANT_KB, PLAN_TEMPLATES, COST_KB
)
from user_preferences import UserPreferences


class TravelPlannerAgent:

    def __init__(self):
        self.places_kb = TOURIST_PLACES_KB
        self.wine_kb = WINE_ONTOLOGY_KB
        self.food_kb = FOOD_KB
        self.restaurant_kb = RESTAURANT_KB
        self.plan_templates = PLAN_TEMPLATES
        self.cost_kb = COST_KB

    def query_places(self, city: str, categories: List[str], season: str = None):
        results = []
        for place in self.places_kb:
            if place["city"].lower() != city.lower():
                continue
            if any(cat in place["category"] for cat in categories):
                if season is None or season in place["best_season"]:
                    results.append(place)
        return sorted(results, key=lambda p: p["rating"], reverse=True)

    def query_restaurants(self, city: str, dietary: List[str], budget_tier: str):
        tier_order = ["budget", "mid", "premium", "luxury"]
        max_idx = tier_order.index(budget_tier)
        results = []
        for r in self.restaurant_kb:
            if r["city"].lower() != city.lower():
                continue
            if tier_order.index(r["price_tier"]) > max_idx:
                continue
            if all(d in r["dietary_options"] for d in dietary if dietary):
                results.append(r)
        return sorted(results, key=lambda r: r["rating"], reverse=True)

    def recommend_wine(self, food_category: str, budget_tier: str):
        preferred_styles = self.wine_kb["pairing_rules"].get(food_category, ["White"])
        candidates = [
            w for w in self.wine_kb["wines"]
            if w["style"] in preferred_styles and w["price_tier"] == budget_tier
        ]
        if not candidates:
            candidates = [w for w in self.wine_kb["wines"] if w["style"] in preferred_styles]
        return sorted(candidates, key=lambda w: w["rating"], reverse=True)[:2]

    def estimate_cost(self, prefs: UserPreferences) -> dict:
        template = self.plan_templates.get(prefs.travel_style, {})
        budget_mult = template.get("budget_multiplier", 1.0)
        accommodation_type = template.get("accommodation_type", "budget hotel")
        transport_type = template.get("transport_preference", "local_transit")

        acc_cost_base = next(
            (v for k, v in self.cost_kb["accommodation_per_night_usd"].items()
             if k in accommodation_type), 70
        )
        transport_cost_base = self.cost_kb["transport_per_day_usd"].get(transport_type, 20)
        meal_cost_day = self.cost_kb["meal_budget_per_day_usd"].get(prefs.budget_tier, 50)

        city_indices = [self.cost_kb["city_cost_index"].get(d, 1.0) for d in prefs.destinations]
        avg_city_idx = sum(city_indices) / len(city_indices) if city_indices else 1.0

        daily_cost = (acc_cost_base + transport_cost_base + meal_cost_day) * avg_city_idx * budget_mult
        total_cost = daily_cost * prefs.num_days * prefs.group_size

        return {
            "daily_cost_per_person_usd": round(daily_cost, 2),
            "total_cost_usd": round(total_cost, 2),
            "breakdown": {
                "accommodation_per_night": round(acc_cost_base * avg_city_idx, 2),
                "transport_per_day": round(transport_cost_base * avg_city_idx, 2),
                "meals_per_day": round(meal_cost_day * avg_city_idx, 2)
            }
        }

    def generate_plan(self, prefs: UserPreferences) -> dict:
        template = self.plan_templates.get(prefs.travel_style, {})
        preferred_cats = template.get("preferred_categories", ["cultural"])

        days_per_city = prefs.num_days // len(prefs.destinations)
        itinerary = []
        day_num = 1

        for city in prefs.destinations:
            places = self.query_places(city, preferred_cats)
            restaurants = self.query_restaurants(city, prefs.dietary_restrictions, prefs.budget_tier)

            for d in range(days_per_city):
                day_places = places[d * 2: d * 2 + 2] if d * 2 < len(places) else places[:2]
                restaurant = restaurants[d % len(restaurants)] if restaurants else None

                day_plan = {
                    "day": day_num,
                    "city": city,
                    "places_to_visit": [p["name"] for p in day_places],
                    "entry_fees_usd": sum(p["entry_fee_usd"] for p in day_places),
                    "restaurant": restaurant["name"] if restaurant else "Self-catering",
                    "wine_pairing": None
                }

                if "wine" in prefs.interests:
                    food_cat = "seafood" if "seafood" in prefs.dietary_restrictions else "poultry"
                    wines = self.recommend_wine(food_cat, prefs.budget_tier)
                    day_plan["wine_pairing"] = [w["name"] for w in wines]

                itinerary.append(day_plan)
                day_num += 1

        cost_estimate = self.estimate_cost(prefs)

        return {
            "traveller_profile": prefs.travel_style,
            "destinations": prefs.destinations,
            "num_days": prefs.num_days,
            "itinerary": itinerary,
            "cost_estimate": cost_estimate,
            "personalisation_notes": (
                f"Plan tailored for '{prefs.travel_style}' style. "
                f"Dietary filters applied: {prefs.dietary_restrictions}. "
                f"Interests prioritised: {prefs.interests}."
            )
        }
