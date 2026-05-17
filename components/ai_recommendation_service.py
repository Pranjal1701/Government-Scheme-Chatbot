import json
import re
from components.rag_retriever import SchemeRetriever

retriever = SchemeRetriever()


# ----------------------------------
# BUILD PROMPT
# ----------------------------------

def build_prompt(profile, candidate_schemes):

    scheme_list = ""

    for i, scheme in enumerate(candidate_schemes, 1):
        scheme_list += f"""
Scheme {i}:
Name: {scheme['scheme_name']}
Eligibility Score: {scheme['score']}
Missing Requirements: {scheme.get('missing_requirements', [])}
Description: {scheme['text']}
"""

    prompt = f"""
You are an expert AI system for Indian Government schemes.

IMPORTANT INSTRUCTIONS:
- You MUST return ONLY valid JSON.
- Do NOT write any text outside JSON.
- Each explanation MUST be detailed (100-150 words).
- Ensure the user is actually eligible before recommending.

User Profile:
Age: {profile['age']}
Gender: {profile['gender']}
Category: {profile['category']}
Income: {profile['income']}
State: {profile['state']}
District: {profile['district']}
Rural: {profile['rural']}
Education: {profile['education_level']}
Disability: {profile['disability']}
Minority: {profile['minority']}
BPL Card: {profile['bpl_card']}

Schemes:
{scheme_list}

TASK:
1. Select only relevant schemes
2. Explain eligibility clearly (detailed)
3. Explain benefits clearly (detailed)

STRICT OUTPUT FORMAT:

[
  {{
    "scheme_name": "...",
    "why_eligible": "... (100-150 words explanation)",
    "benefits": ",
  }}
]

If no schemes match, return:

[]
"""
    return prompt


# ----------------------------------
# HYBRID SCORING
# ----------------------------------

def compute_score(profile, metadata, vector_score):

    score = 0

    # 🔴 HARD MATCHES
    if metadata.get("state", "").lower() == profile["state"].lower():
        score += 40
    elif metadata.get("state", "").lower() == "all":
        score += 20

    if metadata.get("income_max") and profile["income"] <= metadata["income_max"]:
        score += 25

    # 🟡 SOFT MATCHES

    if metadata.get("gender") == profile["gender"]:
        score += 10

    if metadata.get("minority") and profile["minority"]:
        score += 10

    if metadata.get("student") and profile.get("education_level"):
        score += 10

    if metadata.get("farmer") and profile.get("occupation") == "farmer":
        score += 10

    if metadata.get("widow") and profile.get("marital_status") == "widowed":
        score += 10

    if metadata.get("skill_training"):
        score += 8

    if metadata.get("housing_support"):
        score += 8

    if metadata.get("loan_support"):
        score += 8

    if metadata.get("pension"):
        score += 8

    if metadata.get("scholarship"):
        score += 8

    # 🔵 VECTOR SCORE (IMPORTANT)
    vector_boost = 50 * (1 - vector_score)
    score += vector_boost

    return int(score)


# ----------------------------------
# MAIN PIPELINE
# ----------------------------------
def generate_ai_recommendations(profile, chatbot):

    candidate_schemes = retriever.search(profile, top_k=10)

    if not candidate_schemes:
        return []

    # Remove duplicates
    unique = {}
    for doc in candidate_schemes:
        unique[doc["scheme_name"]] = doc

    candidate_schemes = list(unique.values())

    # Score schemes
    scored = []

    for scheme in candidate_schemes:
        score = compute_score(
            profile,
            scheme["metadata"],
            scheme.get("vector_score", 1)
        )
        scheme["score"] = score
        scored.append((score, scheme))
        

    scored.sort(reverse=True, key=lambda x: x[0])

    top_schemes = [s[1] for s in scored[:5]]

    # Build prompt
    prompt = build_prompt(profile, top_schemes)

    # LLM call
    response = chatbot.generate_answer(prompt)
    #print("DEBUG - LLM RAW RESPONSE:\n", response)   # 

    try:
        match = re.search(r"\[\s*{.*?}\s*\]|\[\s*\]", response, re.DOTALL)

        if not match:
            print("❌ LLM DID NOT RETURN JSON")
            print(response)
            return []

        json_data = match.group()

        recommendations = json.loads(json_data)

        score_map = {s["scheme_name"]: s["score"] for s in candidate_schemes}

        for r in recommendations:
            r["score"] = score_map.get(r["scheme_name"], 0)

        return recommendations

    except Exception as e:
        print("❌ JSON ERROR:", e)
        print("RAW RESPONSE:", response)
        return []
