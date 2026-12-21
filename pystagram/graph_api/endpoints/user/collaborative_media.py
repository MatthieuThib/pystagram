from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import MediaFields


class CollaborativeMedia:
    """ The `CollaborativeMedia` node of the Instagram Graph API.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `CollaborativeMedia` node of the Instagram Graph API."""
        self.user = user

    def get(self, fields: list[str | MediaFields] | None = None, limit: int | None = None, after: str | None = None, before: str | None = None, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get the media of other users on which an Instagram user is an accepted collaborator.
        :param fields: A list of :class:`pystagram.components.fields.MediaFields` to get, defaults to None
        :type fields: list[str | MediaFields] | None, optional
        :param limit: The number of results to get per page, defaults to None
        :type limit: int | None, optional
        :param after: The cursor to get the next page of results, defaults to None
        :type after: str | None, optional
        :param before: The cursor to get the previous page of results, defaults to None
        :type before: str | None, optional
        :param user_id: The ID of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{user-id}/collaborative_media` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "fields": format_fields(fields),
            "limit": limit,
            "after": after,
            "before": before,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="GET", endpoint=f"/{user_id}/collaborative_media", params=params)
