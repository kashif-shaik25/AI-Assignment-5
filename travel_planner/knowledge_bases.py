TOURIST_PLACES_KB = [
    {
        "place_id": "TP001",
        "name": "Eiffel Tower",
        "city": "Paris",
        "country": "France",
        "category": ["cultural", "historical"],
        "rating": 4.7,
        "avg_visit_duration_hours": 2.5,
        "entry_fee_usd": 28,
        "best_season": ["Spring", "Summer"],
        "coordinates": {"lat": 48.8584, "lon": 2.2945},
        "tags": ["iconic", "photography", "family-friendly"]
    },
    {
        "place_id": "TP002",
        "name": "Louvre Museum",
        "city": "Paris",
        "country": "France",
        "category": ["cultural", "historical"],
        "rating": 4.8,
        "avg_visit_duration_hours": 4.0,
        "entry_fee_usd": 22,
        "best_season": ["Spring", "Summer", "Autumn", "Winter"],
        "coordinates": {"lat": 48.8606, "lon": 2.3376},
        "tags": ["art", "history", "wheelchair-accessible"]
    },
    {
        "place_id": "TP003",
        "name": "Sagrada Familia",
        "city": "Barcelona",
        "country": "Spain",
        "category": ["religious", "cultural"],
        "rating": 4.9,
        "avg_visit_duration_hours": 2.0,
        "entry_fee_usd": 33,
        "best_season": ["Spring", "Autumn"],
        "coordinates": {"lat": 41.4036, "lon": 2.1744},
        "tags": ["architecture", "photography"]
    }
]

WINE_ONTOLOGY_KB = {
    "wines": [
        {
            "wine_id": "W001",
            "name": "Chateau Margaux",
            "style": "Red",
            "region": "Bordeaux",
            "country": "France",
            "grape_varieties": ["Cabernet Sauvignon", "Merlot"],
            "flavor_profile": ["tannic", "earthy", "black fruit"],
            "price_tier": "premium",
            "food_pairings": ["lamb", "beef", "aged cheese"],
            "rating": 4.9
        },
        {
            "wine_id": "W002",
            "name": "Albarino",
            "style": "White",
            "region": "Galicia",
            "country": "Spain",
            "grape_varieties": ["Albarino"],
            "flavor_profile": ["acidic", "citrus", "floral"],
            "price_tier": "mid",
            "food_pairings": ["seafood", "tapas", "salads"],
            "rating": 4.4
        },
        {
            "wine_id": "W003",
            "name": "Prosecco DOC",
            "style": "Sparkling",
            "region": "Veneto",
            "country": "Italy",
            "grape_varieties": ["Glera"],
            "flavor_profile": ["sweet", "fruity", "light"],
            "price_tier": "budget",
            "food_pairings": ["appetisers", "fruit desserts", "seafood"],
            "rating": 4.2
        }
    ],
    "pairing_rules": {
        "seafood":    ["White", "Sparkling", "Rose"],
        "red_meat":   ["Red"],
        "poultry":    ["White", "Rose", "light Red"],
        "vegetarian": ["White", "Rose"],
        "dessert":    ["Dessert", "Sparkling"],
        "spicy_food": ["White", "Rose"]
    }
}

FOOD_KB = [
    {
        "dish_id": "FD001",
        "name": "Croissant au beurre",
        "cuisine": "French",
        "city": "Paris",
        "meal_type": ["breakfast"],
        "dietary_tags": ["vegetarian"],
        "avg_cost_usd": 4,
        "recommended_pairing": "Coffee"
    },
    {
        "dish_id": "FD002",
        "name": "Paella Valenciana",
        "cuisine": "Spanish",
        "city": "Barcelona",
        "meal_type": ["lunch", "dinner"],
        "dietary_tags": ["gluten-free option"],
        "avg_cost_usd": 18,
        "recommended_pairing": "Albarino"
    },
    {
        "dish_id": "FD003",
        "name": "Creme Brulee",
        "cuisine": "French",
        "city": "Paris",
        "meal_type": ["dessert"],
        "dietary_tags": ["vegetarian"],
        "avg_cost_usd": 12,
        "recommended_pairing": "Sauternes"
    }
]

RESTAURANT_KB = [
    {
        "restaurant_id": "R001",
        "name": "Le Procope",
        "city": "Paris",
        "cuisine_types": ["French"],
        "price_tier": "mid",
        "dietary_options": ["vegetarian", "vegan on request"],
        "rating": 4.5,
        "booking_required": True,
        "featured_dishes": ["FD001", "FD003"]
    },
    {
        "restaurant_id": "R002",
        "name": "La Boqueria Tapas",
        "city": "Barcelona",
        "cuisine_types": ["Spanish", "Mediterranean"],
        "price_tier": "budget",
        "dietary_options": ["vegetarian", "seafood", "gluten-free"],
        "rating": 4.3,
        "booking_required": False,
        "featured_dishes": ["FD002"]
    }
]

PLAN_TEMPLATES = {
    "adventure_seeker": {
        "preferred_categories": ["adventure", "nature"],
        "daily_activity_hours": 8,
        "budget_multiplier": 1.0,
        "accommodation_type": "hostel/budget hotel",
        "transport_preference": "local_transit"
    },
    "cultural_explorer": {
        "preferred_categories": ["historical", "cultural", "religious"],
        "daily_activity_hours": 6,
        "budget_multiplier": 1.3,
        "accommodation_type": "boutique hotel",
        "transport_preference": "walking/metro"
    },
    "luxury_traveller": {
        "preferred_categories": ["cultural", "beach", "urban"],
        "daily_activity_hours": 4,
        "budget_multiplier": 3.0,
        "accommodation_type": "5-star hotel",
        "transport_preference": "private_transfer"
    },
    "family_vacation": {
        "preferred_categories": ["nature", "cultural", "beach"],
        "daily_activity_hours": 5,
        "budget_multiplier": 1.8,
        "accommodation_type": "family_suite",
        "transport_preference": "rental_car"
    }
}

COST_KB = {
    "accommodation_per_night_usd": {
        "hostel": 25,
        "budget hotel": 70,
        "boutique hotel": 150,
        "4-star hotel": 250,
        "5-star hotel": 500,
        "family_suite": 200
    },
    "transport_per_day_usd": {
        "local_transit": 10,
        "walking/metro": 8,
        "rental_car": 65,
        "private_transfer": 200,
        "intercity_train": 80
    },
    "meal_budget_per_day_usd": {
        "budget": 30,
        "mid": 70,
        "premium": 150,
        "luxury": 300
    },
    "city_cost_index": {
        "Paris": 1.4,
        "Barcelona": 1.1,
        "Rome": 1.2,
        "Amsterdam": 1.35,
        "Lisbon": 0.9
    }
}
