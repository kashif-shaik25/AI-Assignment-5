import json

from planner_agent import TravelPlannerAgent
from user_preferences import UserPreferences

if __name__ == "__main__":
    agent = TravelPlannerAgent()

    prefs = UserPreferences(
        destinations=["Paris", "Barcelona"],
        num_days=6,
        budget_tier="mid",
        travel_style="cultural_explorer",
        dietary_restrictions=["vegetarian"],
        interests=["history", "art", "wine"],
        group_size=2
    )

    plan = agent.generate_plan(prefs)
    print(json.dumps(plan, indent=2))
