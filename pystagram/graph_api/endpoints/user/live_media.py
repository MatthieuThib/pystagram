from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import MediaFields
from pystagram.components.strtotime import Strtotime
from pystagram.components.timestamp import Timestamp


class LiveMedia:
    """ The `LiveMedia` node of the Instagram Graph API.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `LiveMedia` node of the Instagram Graph API."""
        self.user = user

    def get(self, user_id: str | None = None, fields: list[str | MediaFields] | None = None, since: Timestamp | Strtotime | None = None, until: Timestamp | Strtotime | None = None, access_token: str | None = None, limit: int | None = None, after: str | None = None, before: str | None = None) -> PystagramApiResponse:
        """ Get a collection of live video IG Media on an IG User.
        :param user_id: The ID of the user to get live videos from, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param fields: A list of :class:`pystagram.components.fields.media_fields.MediaFields` to get from the live videos, defaults to None
        :type fields: list[str | MediaFields] | None, optional
        :param since: The Unix timestamp of the earliest live video to get, defaults to None
        :type since: Timestamp | Strtotime | None, optional
        :param until: The Unix timestamp of the latest live video to get, defaults to None
        :type until: Timestamp | Strtotime | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :param limit: The number of results to get per page, defaults to None
        :type limit: int, optional
        :param after: The cursor to get the next page of results, defaults to None
        :type after: str, optional
        :param before: The cursor to get the previous page of results, defaults to None
        :type before: str, optional
        :return: The response from the `GET /{user-id}/live_media` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "fields": format_fields(fields),
            "since": since,
            "until": until,
            "limit": limit,
            "after": after,
            "before": before,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="GET", endpoint=f"/{user_id}/live_media", params=params)
