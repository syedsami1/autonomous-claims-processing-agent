def route_claim(fields, missing_fields):
    description = (fields.get("description") or "").lower()

    if any(word in description for word in ["fraud", "inconsistent", "staged"]):
        return "Investigation Flag", "Description contains fraud-related indicators."

    if fields.get("claim_type") and fields["claim_type"].lower() == "injury":
        return "Specialist Queue", "Claim type is injury."

    if missing_fields:
        return "Manual Review", "Mandatory fields missing."

    if fields.get("estimated_damage") and fields["estimated_damage"] < 25000:
        return "Fast-track", "Estimated damage below 25,000."

    return "Standard Processing", "Meets standard processing criteria."
