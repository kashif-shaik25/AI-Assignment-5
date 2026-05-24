from pgmpy.inference import VariableElimination

from bn_model import build_model

model = build_model()
ve = VariableElimination(model)

prior_cancer = ve.query(variables=["Cancer"])
print("Prior P(Cancer):")
print(prior_cancer)

p_cancer_given_smoker = ve.query(
    variables=["Cancer"],
    evidence={"Smoker": "True"}
)
print("\nP(Cancer | Smoker=True):")
print(p_cancer_given_smoker)

p_cancer_given_evidence = ve.query(
    variables=["Cancer"],
    evidence={"XRay": "Positive", "Dyspnoea": "True"}
)
print("\nP(Cancer | XRay=Positive, Dyspnoea=True):")
print(p_cancer_given_evidence)

p_cancer_full = ve.query(
    variables=["Cancer"],
    evidence={"Smoker": "True", "Pollution": "High", "XRay": "Positive"}
)
print("\nP(Cancer | Smoker=True, Pollution=High, XRay=Positive):")
print(p_cancer_full)

mpe = ve.map_query(
    variables=["Cancer", "Pollution"],
    evidence={"Smoker": "True", "XRay": "Positive", "Dyspnoea": "True"}
)
print("\nMost Probable Explanation (Cancer, Pollution | evidence):")
print(mpe)
