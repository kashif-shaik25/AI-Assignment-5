import json
import sys
import os

import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_travel_planner"))
from knowledge_bases import TOURIST_PLACES_KB, WINE_ONTOLOGY_KB


def build_networkx_kg():
    kg = nx.DiGraph()

    for place in TOURIST_PLACES_KB:
        node_id = place["place_id"]
        kg.add_node(node_id, type="Place", name=place["name"], rating=place["rating"])

        city = place["city"]
        country = place["country"]

        if city not in kg.nodes:
            kg.add_node(city, type="City", country=country)
        if country not in kg.nodes:
            kg.add_node(country, type="Country")

        kg.add_edge(node_id, city, relation="locatedIn")
        kg.add_edge(city, country, relation="locatedIn")

    for wine in WINE_ONTOLOGY_KB["wines"]:
        wine_id = wine["wine_id"]
        kg.add_node(wine_id, type="Wine", name=wine["name"], style=wine["style"], rating=wine["rating"])
        region = wine["region"]
        if region not in kg.nodes:
            kg.add_node(region, type="Region")
        kg.add_edge(wine_id, region, relation="producedIn")

    return kg


def find_places_in(kg, city, min_rating=0.0):
    results = []
    for node, data in kg.nodes(data=True):
        if data.get("type") == "Place":
            for _, target, edge_data in kg.out_edges(node, data=True):
                if target == city and edge_data.get("relation") == "locatedIn":
                    if data.get("rating", 0) >= min_rating:
                        results.append((node, data["rating"]))
    return sorted(results, key=lambda x: x[1], reverse=True)


def visualise_kg(kg, output_path="kg_graph.png"):
    pos = nx.spring_layout(kg, seed=42)
    node_colors_map = {
        "City": "lightblue",
        "Place": "lightgreen",
        "Country": "lightyellow",
        "Wine": "pink",
        "Region": "lightsalmon"
    }
    colors = [node_colors_map.get(kg.nodes[n].get("type", ""), "white") for n in kg.nodes]
    edge_labels = {(u, v): d["relation"] for u, v, d in kg.edges(data=True)}

    plt.figure(figsize=(14, 10))
    nx.draw(kg, pos, with_labels=True, node_color=colors,
            node_size=2000, font_size=7, arrows=True)
    nx.draw_networkx_edge_labels(kg, pos, edge_labels=edge_labels, font_size=6)
    plt.title("Travel Domain Knowledge Graph")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Graph saved to {output_path}")


if __name__ == "__main__":
    kg = build_networkx_kg()

    print("Nodes:", kg.number_of_nodes())
    print("Edges:", kg.number_of_edges())

    print("\nPlaces in Paris (min rating 4.5):")
    for node_id, rating in find_places_in(kg, "Paris", min_rating=4.5):
        print(f"  {node_id} -> {rating}")

    centrality = nx.degree_centrality(kg)
    print("\nDegree centrality (top 5):")
    for node, score in sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"  {node}: {score:.4f}")

    data = nx.node_link_data(kg)
    with open("kg_graph.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print("\nGraph exported to kg_graph.json")

    visualise_kg(kg, output_path="kg_graph.png")
