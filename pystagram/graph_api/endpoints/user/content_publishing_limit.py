from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import PublishingLimitFields
from pystagram.components.strtotime import Strtotime
from pystagram.components.timestamp import Timestamp


class ContentPublishingLimit:
    """ The `ContentPublishingLimit` node of the Instagram Graph API.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `ContentPublishingLimit` node of the Instagram Graph API."""
        self.user = user

    def get(self, user_id: str | None = None, fields: list[str | PublishingLimitFields] | None = None, since: Timestamp | Strtotime | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get the number of times an IG User has published and IG Container within a given time period.
        :param user_id: The ID of the user to get the content publishing limit from, inferred from the `User` instance if None, defaults to None
        :type user_id: str, optional
        :param fields: A list of :class:`pystagram.graph_api.components.fields.publishing_limit_fields.PublishingLimitFields` to get from the user, defaults to None
        :type fields: list[str | PublishingLimitFields] | None, optional
        :param since: The start time to get the content publishing limit from, defaults to None
        :type since: Timestamp | Strtotime | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `User` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{user-id}/content_publishing_limit` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "fields": format_fields(fields),
            "since": since,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="GET", endpoint=f"/{user_id}/content_publishing_limit", params=params)
