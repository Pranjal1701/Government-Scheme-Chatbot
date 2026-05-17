import re


def extract_metadata(text: str):
    """
    Improved metadata extractor:
    - Distinguishes REQUIRED vs MENTIONED
    - Prevents over-filtering
    - Supports hybrid scoring system
    """

    text_lower = text.lower()

    metadata = {
        # -------------------------
        #  HARD FILTER FIELD
        # -------------------------
        "state": "All",
        "disability_required": False,
        "bpl_required": False,
        "rural_required": False,
        "income_max": None,
        "min_age": None,

        # -------------------------
        #  SOFT ATTRIBUTES 
        # -------------------------
        "gender": None,
        "category": [],
        "minority": False,
        "widow": False,
        "student": False,
        "farmer": False,
        "employment": None,
        "education": None,
        "urban": False,
        "senior_citizen": False,
        "child_benefit": False,
        "pregnant_women": False,
        "self_employed": False,
        "unemployed": False,
        "skill_training": False,
        "housing_support": False,
        "healthcare": False,
        "insurance": False,
        "loan_support": False,
        "subsidy": False,
        "pension": False,
        "scholarship": False,
        "women_empowerment": False,
        "digital_service": False,
        "food_security": False,
        "agriculture_support": False,
        "startup_support": False,
        "bank_account_required": False
    }

    # -----------------------------
    # STATE DETECTION
    # -----------------------------
    states = [
        "andhra pradesh", "arunachal pradesh", "assam", "bihar",
        "chhattisgarh", "goa", "gujarat", "haryana", "himachal pradesh",
        "jharkhand", "karnataka", "kerala", "madhya pradesh",
        "maharashtra", "manipur", "meghalaya", "mizoram",
        "nagaland", "odisha", "punjab", "rajasthan",
        "sikkim", "tamil nadu", "telangana", "tripura",
        "uttar pradesh", "uttarakhand", "west bengal"
    ]

    for state in states:
        if state in text_lower:
            metadata["state"] = state.title()
            break

    # -----------------------------
    #  HARD CONDITIONS (STRICT MATCH)
    # -----------------------------

    if any(k in text_lower for k in [
        "only for disabled", "persons with disability", "divyangjan only"
    ]):
        metadata["disability_required"] = True

    if any(k in text_lower for k in [
        "bpl families only", "below poverty line only", "only for bpl"
    ]):
        metadata["bpl_required"] = True

    if any(k in text_lower for k in [
        "only for rural", "rural households only", "eligible rural families"
    ]):
        metadata["rural_required"] = True

    # -----------------------------
    # INCOME
    # -----------------------------
    income_match = re.search(
        r"income.*?(below|less than|upto|up to)\s*(\d[\d,]*)",
        text_lower
    )
    if income_match:
        try:
            metadata["income_max"] = int(income_match.group(2).replace(",", ""))
        except:
            pass

    # -----------------------------
    # AGE
    # -----------------------------
    age_match = re.search(
        r"(age.*?(above|minimum)|minimum age)\s*(\d{1,2})",
        text_lower
    )
    if age_match:
        try:
            metadata["min_age"] = int(age_match.group(3))
        except:
            pass

    # -----------------------------
    #  SOFT FEATURES (MENTION-BASED)
    # -----------------------------

    # Gender (soft unless strict wording)
    if any(k in text_lower for k in ["only for women", "female applicants only"]):
        metadata["gender"] = "female"
    elif "women" in text_lower:
        metadata["women_empowerment"] = True

    if "pregnant" in text_lower or "maternity" in text_lower:
        metadata["pregnant_women"] = True

    # Social category
    if "scheduled caste" in text_lower or " sc " in text_lower:
        metadata["category"].append("SC")

    if "scheduled tribe" in text_lower or " st " in text_lower:
        metadata["category"].append("ST")

    if "obc" in text_lower:
        metadata["category"].append("OBC")

    if "minority" in text_lower:
        metadata["minority"] = True

    if "widow" in text_lower:
        metadata["widow"] = True

    # Education
    if any(k in text_lower for k in ["education", "school", "college"]):
        metadata["education"] = "general"

    if "student" in text_lower:
        metadata["student"] = True

    if "scholarship" in text_lower:
        metadata["scholarship"] = True

    # Employment
    if "unemployed" in text_lower:
        metadata["unemployed"] = True
        metadata["employment"] = "unemployed"

    if "self employed" in text_lower or "self-employed" in text_lower:
        metadata["self_employed"] = True
        metadata["employment"] = "self"

    # Farming (soft)
    if "farmer" in text_lower or "agriculture" in text_lower:
        metadata["farmer"] = True
        metadata["agriculture_support"] = True

    # Benefits/services
    if "loan" in text_lower:
        metadata["loan_support"] = True

    if "subsidy" in text_lower:
        metadata["subsidy"] = True

    if "pension" in text_lower:
        metadata["pension"] = True

    if "insurance" in text_lower:
        metadata["insurance"] = True

    if "health" in text_lower or "hospital" in text_lower:
        metadata["healthcare"] = True

    if "housing" in text_lower or "house" in text_lower:
        metadata["housing_support"] = True

    if "skill" in text_lower or "training" in text_lower:
        metadata["skill_training"] = True

    if "startup" in text_lower or "entrepreneur" in text_lower:
        metadata["startup_support"] = True

    if "ration" in text_lower or "food security" in text_lower:
        metadata["food_security"] = True

    if "bank account" in text_lower or "jan dhan" in text_lower:
        metadata["bank_account_required"] = True

    if "digital" in text_lower:
        metadata["digital_service"] = True

    if "urban" in text_lower:
        metadata["urban"] = True

    if "senior citizen" in text_lower or "above 60" in text_lower:
        metadata["senior_citizen"] = True

    if "child" in text_lower:
        metadata["child_benefit"] = True

    return metadata