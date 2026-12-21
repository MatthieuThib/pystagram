from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pystagram.helpers.protocols import PystagramApiClientProtocol


def find_page_account(client: PystagramApiClientProtocol) -> str | None:
    """ Return the ID of the first Instagram account linked to a Facebook Page of the user."""
    for page in client.me.accounts.get(fields=["instagram_business_account"]).data.get("data", []):
        account = page.get("instagram_business_account")
        if account:
            return str(account["id"])
    return None


def find_assigned_account(client: PystagramApiClientProtocol) -> str | None:
    """ Return the ID of the first Instagram account assigned to the system user."""
    accounts = client.me.assigned_instagram_accounts.get(fields=["id"]).data.get("data", [])
    return str(accounts[0]["id"]) if accounts else None


def find_instagram_account(client: PystagramApiClientProtocol) -> str | None:
    """ Return the ID of the Instagram account which owns the access token."""
    data = client.me.get(fields=["user_id"]).data
    # The user is documented as wrapped in a `data` list, but is returned unwrapped.
    if data.get("data"):
        data = data["data"][0]
    user_id = data.get("user_id")
    return str(user_id) if user_id else None
