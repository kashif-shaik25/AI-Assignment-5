import unittest
import networkx as nx

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.inference import VariableElimination

from bn_model import build_model


class TestBayesianNetwork(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.model = build_model()
        assert cls.model.check_model()
        cls.ve = VariableElimination(cls.model)

    def test_model_is_valid(self):
        self.assertTrue(self.model.check_model())

    def test_dag_is_acyclic(self):
        self.assertTrue(nx.is_directed_acyclic_graph(self.model))

    def test_prior_cancer_probability(self):
        result = self.ve.query(["Cancer"])
        p_true = result.get_value(**{"Cancer": "True"})
        self.assertAlmostEqual(p_true, 0.012, places=2)

    def test_smoker_raises_cancer_probability(self):
        prior = self.ve.query(["Cancer"]).get_value(**{"Cancer": "True"})
        updated = self.ve.query(["Cancer"], evidence={"Smoker": "True"}).get_value(**{"Cancer": "True"})
        self.assertGreater(updated, prior)

    def test_positive_xray_raises_cancer_probability(self):
        prior = self.ve.query(["Cancer"]).get_value(**{"Cancer": "True"})
        updated = self.ve.query(["Cancer"], evidence={"XRay": "Positive"}).get_value(**{"Cancer": "True"})
        self.assertGreater(updated, prior)

    def test_probabilities_sum_to_one(self):
        result = self.ve.query(["Cancer"])
        total = sum(result.values.flatten())
        self.assertAlmostEqual(total, 1.0, places=5)

    def test_all_evidence_gives_highest_probability(self):
        p_all = self.ve.query(
            ["Cancer"],
            evidence={"Smoker": "True", "Pollution": "High", "XRay": "Positive"}
        ).get_value(**{"Cancer": "True"})
        p_xray = self.ve.query(
            ["Cancer"],
            evidence={"XRay": "Positive"}
        ).get_value(**{"Cancer": "True"})
        self.assertGreater(p_all, p_xray)

    def test_map_query_returns_all_variables(self):
        mpe = self.ve.map_query(
            ["Cancer", "Pollution"],
            evidence={"Smoker": "True", "XRay": "Positive"}
        )
        self.assertIn("Cancer", mpe)
        self.assertIn("Pollution", mpe)


if __name__ == "__main__":
    unittest.main()
