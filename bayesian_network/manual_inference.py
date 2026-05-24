from itertools import product

P_Pollution = {"High": 0.10, "Low": 0.90}
P_Smoker = {"True": 0.30, "False": 0.70}

P_Cancer = {
    ("High", "True"):  {"True": 0.05, "False": 0.95},
    ("High", "False"): {"True": 0.03, "False": 0.97},
    ("Low",  "True"):  {"True": 0.02, "False": 0.98},
    ("Low",  "False"): {"True": 0.001, "False": 0.999},
}

P_XRay = {
    "True":  {"Positive": 0.90, "Negative": 0.10},
    "False": {"Positive": 0.05, "Negative": 0.95},
}

P_Dyspnoea = {
    "True":  {"True": 0.65, "False": 0.35},
    "False": {"True": 0.30, "False": 0.70},
}


def compute_joint(pollution_val, smoker_val, cancer_val, xray_val, dyspnoea_val):
    p = (P_Pollution[pollution_val]
         * P_Smoker[smoker_val]
         * P_Cancer[(pollution_val, smoker_val)][cancer_val]
         * P_XRay[cancer_val][xray_val]
         * P_Dyspnoea[cancer_val][dyspnoea_val])
    return p


def marginal_cancer():
    total_true = 0
    for poll, smoke, xray, dysp in product(
        ["High", "Low"], ["True", "False"], ["Positive", "Negative"], ["True", "False"]
    ):
        total_true += compute_joint(poll, smoke, "True", xray, dysp)
    return total_true


def conditional_cancer_given_xray_dyspnoea(xray_obs, dysp_obs):
    p_cancer_true = 0
    p_evidence = 0
    for poll, smoke in product(["High", "Low"], ["True", "False"]):
        p_true = compute_joint(poll, smoke, "True", xray_obs, dysp_obs)
        p_false = compute_joint(poll, smoke, "False", xray_obs, dysp_obs)
        p_cancer_true += p_true
        p_evidence += p_true + p_false
    return p_cancer_true / p_evidence if p_evidence > 0 else 0


if __name__ == "__main__":
    print(f"P(Cancer=True) = {marginal_cancer():.4f}")
    print(
        f"P(Cancer=True | XRay=Positive, Dyspnoea=True) = "
        f"{conditional_cancer_given_xray_dyspnoea('Positive', 'True'):.4f}"
    )
