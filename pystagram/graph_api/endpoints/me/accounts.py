from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.decorators import cursor_paginated
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import AccountFields


class Accounts:
    """ The `Accounts` node of the Instagram Graph API.
    :param me: An instance of the :class:`Me` class.
    :type me: :class:`Me`
    """
    def __init__(self, me: GraphApiNodeProtocol) -> None:
        """ Initialize the `Accounts` node of the Instagram Graph API."""
        self.me = me
        self.max_pages = self.me.graph_api.MAX_PAGES

    @cursor_paginated
    def get(self, fields: list[str | AccountFields] | None = None, access_token: str | None = None, limit: int | None = None, after: str | None = None) -> PystagramApiResponse:
        """ Get fields and edges on the facebook User accounts whose User Access Token is being used in the query. Paginated endpoint.
        This endpoint translates to GET /{user-id}/accounts, based on the User ID identified by the access token used in the query.
        :param fields: A list of :class:`pystagram.components.fields.account_fields.AccountFields` to get from the Accounts node, defaults to None
        :type fields: list[str | AccountFields] | None, optional
        :param limit: The number of accounts to get per page, defaults to None
        :type limit: int, optional
        :param after: The cursor to get the next page of accounts, defaults to None
        :type after: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /me/accounts` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "fields": format_fields(fields),
            "limit": limit,
            "after": after,
            "access_token": access_token or self.me.graph_api._access_token,
        }
        return self.me.graph_api.api_request(method="GET", endpoint="/me/accounts", params=params)
