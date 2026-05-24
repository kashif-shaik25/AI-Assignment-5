import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "task2_travel_planner"))

from rdflib import Graph, Namespace, RDF, RDFS, OWL, Literal
from rdflib.namespace import XSD

from knowledge_bases import TOURIST_PLACES_KB, WINE_ONTOLOGY_KB

EX = Namespace("http://example.org/travel#")


def build_graph():
    g = Graph()
    g.bind("ex", EX)

    g.add((EX.TouristAttraction, RDF.type, OWL.Class))
    g.add((EX.City, RDF.type, OWL.Class))
    g.add((EX.Country, RDF.type, OWL.Class))
    g.add((EX.Wine, RDF.type, OWL.Class))

    return g


def populate_kg_from_kb(g, places_kb, ns):
    for place in places_kb:
        uri = ns[place["place_id"]]
        g.add((uri, RDF.type, ns.TouristAttraction))
        g.add((uri, RDFS.label, Literal(place["name"])))
        g.add((uri, ns.locatedIn, ns[place["city"].replace(" ", "_")]))
        g.add((uri, ns.hasRating, Literal(place["rating"], datatype=XSD.float)))
        g.add((uri, ns.hasEntryFee, Literal(place["entry_fee_usd"], datatype=XSD.float)))
        for cat in place["category"]:
            g.add((uri, ns.hasCategory, Literal(cat)))

    cities_seen = set()
    for place in places_kb:
        city = place["city"]
        country = place["country"]
        if city not in cities_seen:
            city_uri = ns[city.replace(" ", "_")]
            g.add((city_uri, RDF.type, ns.City))
            g.add((city_uri, RDFS.label, Literal(city)))
            g.add((city_uri, ns.locatedIn, ns[country.replace(" ", "_")]))
            cities_seen.add(city)

    countries_seen = set()
    for place in places_kb:
        country = place["country"]
        if country not in countries_seen:
            country_uri = ns[country.replace(" ", "_")]
            g.add((country_uri, RDF.type, ns.Country))
            g.add((country_uri, RDFS.label, Literal(country)))
            countries_seen.add(country)

    for wine in WINE_ONTOLOGY_KB["wines"]:
        wine_uri = ns[wine["wine_id"]]
        g.add((wine_uri, RDF.type, ns.Wine))
        g.add((wine_uri, RDFS.label, Literal(wine["name"])))
        g.add((wine_uri, ns.hasStyle, Literal(wine["style"])))
        g.add((wine_uri, ns.hasRegion, Literal(wine["region"])))
        g.add((wine_uri, ns.hasPriceTier, Literal(wine["price_tier"])))
        g.add((wine_uri, ns.hasRating, Literal(wine["rating"], datatype=XSD.float)))
        for pairing in wine["food_pairings"]:
            g.add((wine_uri, ns.pairsWithFood, Literal(pairing)))

    return g


def run_sparql_queries(g):
    query1 = """
PREFIX ex: <http://example.org/travel#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?place ?rating WHERE {
    ?place rdf:type ex:TouristAttraction ;
           ex:hasRating ?rating .
    FILTER (?rating >= 4.5)
}
ORDER BY DESC(?rating)
"""
    print("Query 1: Attractions rated 4.5 or above")
    for row in g.query(query1):
        label = str(row.place).split("#")[-1]
        print(f"  {label} -> {row.rating}")

    query2 = """
PREFIX ex: <http://example.org/travel#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?place ?label WHERE {
    ?place rdf:type ex:TouristAttraction ;
           ex:locatedIn ex:Paris ;
           rdfs:label ?label .
}
"""
    print("\nQuery 2: All attractions in Paris")
    for row in g.query(query2):
        print(f"  {row.label}")

    query3 = """
PREFIX ex: <http://example.org/travel#>
SELECT ?wine ?style WHERE {
    ?wine rdf:type ex:Wine ;
          ex:hasStyle ?style ;
          ex:hasPriceTier "mid" .
}
"""
    print("\nQuery 3: Mid-tier wines and their styles")
    for row in g.query(query3):
        label = str(row.wine).split("#")[-1]
        print(f"  {label} -> {row.style}")


if __name__ == "__main__":
    g = build_graph()
    g = populate_kg_from_kb(g, TOURIST_PLACES_KB, EX)
    run_sparql_queries(g)

    ttl_output = g.serialize(format="turtle")
    with open("travel_kg.ttl", "w", encoding="utf-8") as f:
        f.write(ttl_output)
    print("\nSerialized graph saved to travel_kg.ttl")
