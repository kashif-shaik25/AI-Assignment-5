import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from bn_model import build_model


def draw_bayesian_network(model, title="Medical Diagnosis Bayesian Network"):
    G = nx.DiGraph(model.edges())

    pos = {
        "Pollution": (0, 1),
        "Smoker": (2, 1),
        "Cancer": (1, 0),
        "XRay": (0, -1),
        "Dyspnoea": (2, -1),
    }

    node_colors_map = {
        "Pollution": "#AED6F1",
        "Smoker": "#A9DFBF",
        "Cancer": "#F1948A",
        "XRay": "#F9E79F",
        "Dyspnoea": "#D2B4DE",
    }
    colors = [node_colors_map[n] for n in G.nodes()]

    nx.draw(G, pos, with_labels=True, node_color=colors,
            node_size=3500, font_size=10, font_weight="bold",
            arrows=True, arrowsize=25, edge_color="gray", width=2)
    plt.title(title, fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig("bn_graph.png", dpi=150)
    plt.close()
    print("Saved bn_graph.png")


if __name__ == "__main__":
    model = build_model()
    draw_bayesian_network(model)
