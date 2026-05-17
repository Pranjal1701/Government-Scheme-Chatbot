import json
import re
from components.rag_retriever import SchemeRetriever

retriever = SchemeRetriever()


def verify_scheme(text):

    query_profile = {
        "age":0,
        "gender":"",
        "category":"",
        "income":0,
        "state":"",
        "rural":False,
        "disability":False,
        "bpl_card":False,
        "education_level":""
    }

    results = retriever.search(query_profile, top_k=3)

    return [r["scheme_name"] for r in results]


def detect_fraud_patterns(text):

    patterns = {
    "payment_request": r"(pay|deposit|transfer).*?(fee|money|amount|registration)",
    "suspicious_link": r"http[s]?://",
    "shortened_link": r"(bit\.ly|tinyurl|t\.co)",
    "otp_request": r"\bOTP\b",
    "urgent_language": r"(urgent|limited time|act now|last chance|immediately)",
    "lottery_style": r"(win|reward|cash prize)"
    }

    flags = []

    for name, pattern in patterns.items():
        if re.search(pattern, text.lower()):
            flags.append(name)

    return flags

def detect_fraud_scheme(scheme_text, chatbot):

    fraud_flags = detect_fraud_patterns(scheme_text)

    similar_schemes = verify_scheme(scheme_text)

    prompt = f"""
You are a cybersecurity and government scheme verification expert.

Message:
{scheme_text}

Fraud indicators detected:
{fraud_flags}

Similar official schemes found:
{similar_schemes}

Classify the message.

Return STRICT JSON:

{{
 "verdict":"SAFE / SUSPICIOUS / FRAUD",
 "confidence":"Low / Medium / High",
 "reasoning":"..."
}}
"""

    response = chatbot.generate_answer(prompt)

    try:
        json_start = response.find("{")
        json_end = response.rfind("}") + 1
        json_string = response[json_start:json_end]
        parsed = json.loads(json_string)
        return parsed

    except:
        return {
            "verdict": "UNKNOWN",
            "confidence": "Low",
            "reasoning": "AI response was not in expected JSON format."
        }