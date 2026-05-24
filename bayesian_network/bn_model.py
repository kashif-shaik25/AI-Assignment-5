from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD


def build_model():
    model = DiscreteBayesianNetwork([
        ("Pollution", "Cancer"),
        ("Smoker", "Cancer"),
        ("Cancer", "XRay"),
        ("Cancer", "Dyspnoea"),
    ])

    cpd_pollution = TabularCPD(
        variable="Pollution",
        variable_card=2,
        values=[[0.10],
                [0.90]],
        state_names={"Pollution": ["High", "Low"]}
    )

    cpd_smoker = TabularCPD(
        variable="Smoker",
        variable_card=2,
        values=[[0.30],
                [0.70]],
        state_names={"Smoker": ["True", "False"]}
    )

    cpd_cancer = TabularCPD(
        variable="Cancer",
        variable_card=2,
        values=[[0.05, 0.03, 0.02, 0.001],
                [0.95, 0.97, 0.98, 0.999]],
        evidence=["Pollution", "Smoker"],
        evidence_card=[2, 2],
        state_names={
            "Cancer": ["True", "False"],
            "Pollution": ["High", "Low"],
            "Smoker": ["True", "False"],
        }
    )

    cpd_xray = TabularCPD(
        variable="XRay",
        variable_card=2,
        values=[[0.90, 0.05],
                [0.10, 0.95]],
        evidence=["Cancer"],
        evidence_card=[2],
        state_names={
            "XRay": ["Positive", "Negative"],
            "Cancer": ["True", "False"],
        }
    )

    cpd_dyspnoea = TabularCPD(
        variable="Dyspnoea",
        variable_card=2,
        values=[[0.65, 0.30],
                [0.35, 0.70]],
        evidence=["Cancer"],
        evidence_card=[2],
        state_names={
            "Dyspnoea": ["True", "False"],
            "Cancer": ["True", "False"],
        }
    )

    model.add_cpds(cpd_pollution, cpd_smoker, cpd_cancer, cpd_xray, cpd_dyspnoea)

    assert model.check_model(), "Model is invalid."

    return model
