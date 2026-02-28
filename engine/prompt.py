def build_prompt(context, claim):
    return f"""
You are an insurance claim validation AI.

Use ONLY the retrieved clauses below.
Do not assume anything outside the text.

IMPORTANT:
- confidence_score must be a number between 0 and 1.
- Do NOT include percentage symbols.
- Return numeric values only.

Retrieved Clauses:
{context}

Claim Scenario:
{claim}

Return strictly in JSON:
{{
 "coverage_status": "",
 "risk_score": "",
 "risk_level": "",
 "matched_clauses": [],
 "red_flags": [],
 "confidence": ""
}}
"""
