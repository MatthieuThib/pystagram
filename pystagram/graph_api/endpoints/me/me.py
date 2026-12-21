from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.decorators import facebook_login_only
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import PystagramGraphApiProtocol
from pystagram.components.fields import MeFields, UserFields
from pystagram.graph_api.endpoints.me.accounts import Accounts
from pystagram.graph_api.endpoints.me.assigned_instagram_accounts import AssignedInstagramAccounts


class Me:
    """ The `Me` node of the Instagram Graph API.
    :param graph_api: An instance of the :class:`PystagramGraphApi` class.
    :type graph_api: :class:`PystagramGraphApi`
    """
    def __init__(self, graph_api: PystagramGraphApiProtocol) -> None:
        """ Initialize the `Me` node of the Instagram Graph API."""
        self.graph_api = graph_api

    def get(self, fields: list[str | MeFields | UserFields] | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get fields and edges on the User whose User Access Token is being used in the query.
        This endpoint translates to GET /{user-id}, based on the User ID identified by the access token used in the query.
        :param fields: A list of :class:`pystagram.components.fields.me_fields.MeFields` to get from the Facebook user, or of :class:`pystagram.components.fields.user_fields.UserFields` with Instagram Login, defaults to None
        :type fields: list[str | MeFields | UserFields] | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /me` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "fields": format_fields(fields),
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(method="GET", endpoint="/me", params=params)

    @property
    @facebook_login_only
    def accounts(self) -> Accounts:
        """ The `Account` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.me.accounts.Accounts` class for additional details.
        """
        return Accounts(self)

    @property
    @facebook_login_only
    def assigned_instagram_accounts(self) -> AssignedInstagramAccounts:
        """ The `AssignedInstagramAccounts` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.me.assigned_instagram_accounts.AssignedInstagramAccounts` class for additional details.
        """
        return AssignedInstagramAccounts(self)
