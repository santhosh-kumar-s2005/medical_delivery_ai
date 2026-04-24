def apply_rules(input_data, ml_class, confidence_score):

    crit = input_data.get("Essentiality_Level", "NA")

    if crit == "Life_Saving":
        return "HIGH_PRIORITY"

    if crit == "Critical":
        return "HIGH_PRIORITY"

    if crit == "Essential" and ml_class == "NORMAL":
        return "MEDIUM_PRIORITY"

    if ml_class == "MEDIUM_PRIORITY" and confidence_score >= 75:
        return "HIGH_PRIORITY"

    return ml_class
