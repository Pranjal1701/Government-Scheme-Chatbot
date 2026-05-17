import json

def extract_metadata_llm(text, chatbot):
    """
    Use LLM to extract structured eligibility metadata from scheme text
    """

    prompt = f"""
You are an expert at analyzing Indian government scheme documents.

From the following text extract structured eligibility metadata.

Return JSON only.

Fields:
state
disability_required
bpl_required
rural_required
income_max
min_age
category

Rules:
- If scheme is available across India return state = "All"
- disability_required = true only if scheme specifically targets disabled persons
- category can include SC, ST, OBC, General

Return JSON format:

{{
 "state": "...",
 "disability_required": true/false,
 "bpl_required": true/false,
 "rural_required": true/false,
 "income_max": number or null,
 "min_age": number or null,
 "category": []
}}

Text:
{text[:3000]}
"""

    response = chatbot.generate_answer(prompt)

    try:
        json_start = response.find("{")
        metadata = json.loads(response[json_start:])
        return metadata
    except:
        return {
            "state": "All",
            "disability_required": False,
            "bpl_required": False,
            "rural_required": False,
            "income_max": None,
            "min_age": None,
            "category": []
        }