MANDATORY_FIELDS = [
    "policy_number",
    "policyholder_name",
    "incident_date",
    "incident_location",
    "description",
    "asset_type",
    "estimated_damage",
    "claim_type",
    "initial_estimate"
]

def validate(fields):
    return [field for field in MANDATORY_FIELDS if not fields.get(field)]
