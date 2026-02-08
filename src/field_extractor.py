import re

def extract_fields(text):

    def search(pattern, cast=None):
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            value = match.group(1).strip()
            if cast:
                return cast(value)
            return value
        return None

    return {
        "policy_number": search(r'Policy Number:\s*([A-Z0-9\-]+)'),
        "policyholder_name": search(r'Policyholder Name:\s*(.+)'),
        "effective_dates": search(r'Effective Dates:\s*(.+)'),
        "incident_date": search(r'Incident Date:\s*([0-9/]+)'),
        "incident_time": search(r'Incident Time:\s*([0-9: AMPM]+)'),
        "incident_location": search(r'Location:\s*(.+)'),
        "description": search(r'Description:\s*(.+)'),
        "claimant": search(r'Claimant:\s*(.+)'),
        "third_parties": search(r'Third Parties:\s*(.+)'),
        "contact_details": search(r'Contact Details:\s*(.+)'),
        "asset_type": search(r'Asset Type:\s*(.+)'),
        "asset_id": search(r'Asset ID:\s*(.+)'),
        "estimated_damage": search(r'Estimated Damage:\s*([0-9,]+)', 
                                   cast=lambda x: float(x.replace(",", ""))),
        "claim_type": search(r'Claim Type:\s*(\w+)'),
        "attachments": search(r'Attachments:\s*(Yes|No)'),
        "initial_estimate": search(r'Initial Estimate:\s*([0-9,]+)', 
                                   cast=lambda x: float(x.replace(",", ""))),
    }
