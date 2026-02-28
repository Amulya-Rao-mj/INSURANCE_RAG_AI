def calculate_risk_score(response_json):
    """
    Converts LLM confidence output into:
    - numeric risk score (0–100)
    - risk level (Low / Medium / High)
    """

    confidence = response_json.get("confidence_score", 0)

    # Handle strings like "60%"
    if isinstance(confidence, str):
        confidence = confidence.strip().replace("%", "")

    try:
        confidence = float(confidence)
    except:
        confidence = 0

    # Normalize if model gives 0–100
    if confidence > 1:
        confidence = confidence / 100

    # Risk classification
    if confidence < 0.4:
        level = "High Risk"
    elif confidence < 0.7:
        level = "Medium Risk"
    else:
        level = "Low Risk"

    risk_score = round(confidence * 100, 2)

    return risk_score, level