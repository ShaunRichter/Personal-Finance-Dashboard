from plaid import Plaid, PlaidEnvironment
from secret import CLIENT_ID, SECRET


# Initialize the Plaid client
client = Plaid(
    environment=PlaidEnvironment.SANDBOX,
    client_id=CLIENT_ID,
    secret=SECRET
)


def connect_account():
    # Create a simulated bank connection
    response = client.sandbox.create_public_token(
        institution_id="ins_109508",
        initial_products=["transactions", "investments"]
    )

    public_token = response.public_token

    # Exchange the public token for an access token
    response = client.item.exchange_public_token(
        public_token=public_token
    )

    return response.access_token


def get_accounts(access_token):
    # Retrieve financial accounts
    response = client.accounts.get(
        access_token=access_token
    )

    for account in response.accounts:
        print(f"Name: {account.name}")
        print(f"Type: {account.type}")
        print(f"Subtype: {account.subtype}")
        print(f"Balance: ${account.balances.current}")
        print("-" * 40)


def main():
    access_token = connect_account()
    get_accounts(access_token)

if __name__ == "__main__":
    main()
