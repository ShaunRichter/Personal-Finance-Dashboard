from plaid import Plaid, PlaidEnvironment
from secret import CLIENT_ID, PRODUCTION_SECRET

# Initialize the Plaid client
client = Plaid(
    environment=PlaidEnvironment.PRODUCTION,
    client_id=CLIENT_ID,
    secret=PRODUCTION_SECRET
)

def create_link_token():
    response = client.link.create_token(
        user={"client_user_id": "user_001"},
        client_name="Personal Finance Dashboard",
        products=["transactions"],
        country_codes=["US"],
        language="en"
    )

    return response.link_token
