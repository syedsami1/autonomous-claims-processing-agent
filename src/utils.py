import logging

logging.basicConfig(
    filename="claims_agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_claim_processing(filename, route):
    logging.info(f"Processed {filename} - Routed to: {route}")
