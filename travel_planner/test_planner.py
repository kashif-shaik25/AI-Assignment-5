import unittest

from planner_agent import TravelPlannerAgent
from user_preferences import UserPreferences


class TestTravelPlanner(unittest.TestCase):

    def setUp(self):
        self.agent = TravelPlannerAgent()
        self.base_prefs = UserPreferences(
            destinations=["Paris"],
            num_days=3,
            budget_tier="mid",
            travel_style="cultural_explorer",
            dietary_restrictions=[],
            interests=["history"],
            group_size=1
        )

    def test_query_places_returns_correct_city(self):
        places = self.agent.query_places("Paris", ["cultural"])
        self.assertTrue(all(p["city"] == "Paris" for p in places))

    def test_query_restaurants_respects_budget(self):
        rests = self.agent.query_restaurants("Paris", [], "budget")
        tier_order = ["budget", "mid", "premium", "luxury"]
        for r in rests:
            self.assertLessEqual(tier_order.index(r["price_tier"]), tier_order.index("budget"))

    def test_wine_recommendation_returns_list(self):
        wines = self.agent.recommend_wine("seafood", "mid")
        self.assertIsInstance(wines, list)
        self.assertGreater(len(wines), 0)

    def test_cost_estimate_positive(self):
        cost = self.agent.estimate_cost(self.base_prefs)
        self.assertGreater(cost["total_cost_usd"], 0)

    def test_generate_plan_correct_day_count(self):
        plan = self.agent.generate_plan(self.base_prefs)
        self.assertEqual(len(plan["itinerary"]), self.base_prefs.num_days)

    def test_generate_plan_has_wine_for_wine_interest(self):
        prefs = UserPreferences(
            destinations=["Paris"], num_days=2, budget_tier="mid",
            travel_style="cultural_explorer", dietary_restrictions=[],
            interests=["wine"], group_size=1
        )
        plan = self.agent.generate_plan(prefs)
        self.assertIsNotNone(plan["itinerary"][0]["wine_pairing"])

    def test_multi_city_plan(self):
        prefs = UserPreferences(
            destinations=["Paris", "Barcelona"], num_days=4,
            budget_tier="mid", travel_style="cultural_explorer",
            dietary_restrictions=[], interests=[], group_size=1
        )
        plan = self.agent.generate_plan(prefs)
        cities_in_plan = {day["city"] for day in plan["itinerary"]}
        self.assertIn("Paris", cities_in_plan)
        self.assertIn("Barcelona", cities_in_plan)


if __name__ == "__main__":
    unittest.main()
