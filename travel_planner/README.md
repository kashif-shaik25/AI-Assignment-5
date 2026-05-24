AI Travel Planner

This planner is an agent that pulls from five seperate knowledge bases to build a personalised day-by-day itinerary for a traveller. You give it your destinations, how many days you have, your budget tier, your travel style, any dietary restrictions, and a list of interests, and it assembles a plan that fits those constraints as closely as possible.

The tourist places knowledge base holds information about attarctions in each city including their category, rating, average visit duration, entry fee, and best season to visit. The agent filters this list by city and by the category preferences that come from your chosen travel style, then sorts by rating so the best places surface first.

The wine ontology knowledge base works as a lightweight version of an OWL ontology, pairing food categories with preferred wine styles and listing individual wines with their region, flavor profile, price tier, and rating. When wine appears in the interests list the agent looks up the appropriate pairing rules and selects wines that match both the food type and the budget tier.

The food knowledge base and restaurant knowledge base work together. Restaurants are filtered first by city, then by whether their price tier fits within the user's budget, and then by whether their dietary options cover the user's restrictions. Featured dishes link back to the food KB to provide context for what you might actually eat there.

The cost estimation knowledge base stores per-night accommodation rates, per-day transport costs, and per-day meal budgets for each budget tier. It also has a city cost index that scales everything up or down depending on how expensive the destination generally is. The estimate_cost method uses all of this together with a budget multiplier from the plan template to compute a total trip cost and a per-person daily breakdown.

The plan templates define four travel styles: adventure_seeker, cultural_explorer, luxury_traveller, and family_vacation. Each template sets the preferred attraction categories, the daily activity hours, a budget multiplier, the accommodation type, and the transport preference. The travel style you pick directly controls which attractions get surfaced, how the costs scale, and what kind of accommodation and transport are assumed in the estimate.

When you run main.py it creates an agent, passes in the sample preferences for a two-person six-day cultural trip across Paris and Barcelona with vegetarian restrictions and interests in history, art, and wine, then prints the full plan as formatted JSON. The output has a traveller_profile field, a destinations list, a num_days count, an itinerary array where each entry covers one day with places to visit and entry fees and the restaurant and the wine pairing if applicable, a cost_estimate block with the daily and total figures, and a personalisation_notes string explaining what filters were applied.
