import json
import re

def decision_loop(llm, prompt):
    response = llm.invoke(prompt)

    raw_output = response.content.strip()

    # 🔥 Remove markdown code fences if present
    raw_output = re.sub(r"```json", "", raw_output)
    raw_output = re.sub(r"```", "", raw_output)

    # 🔥 Try extracting JSON object safely
    try:
        json_start = raw_output.find("{")
        json_end = raw_output.rfind("}") + 1
        json_string = raw_output[json_start:json_end]

        parsed = json.loads(json_string)
        return parsed

    except Exception as e:
        # Fallback safe response
        return {
            "decision": "Error",
            "justification": f"Model did not return valid JSON. Raw output: {raw_output}",
            "matched_clauses": [],
            "confidence_score": 0
        }