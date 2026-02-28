def chunk_policy(policy_text):
    clauses = [c.strip() for c in policy_text.split("\n") if c.strip()]
    return clauses