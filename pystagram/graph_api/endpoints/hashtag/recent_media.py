from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import MediaFields


class RecentMedia:
    """ The `RecentMedia` node of the Instagram Graph API.
    :param hashtag: An instance of the :class:`Hashtag` class.
    :type hashtag: :class:`Hashtag`
    """
    def __init__(self, hashtag: GraphApiNodeProtocol) -> None:
        """ Initialize the `RecentMedia` node of the Instagram Graph API."""
        self.hashtag = hashtag

    def get(self, hashtag_id: str, user_id: str | None = None, fields: list[str | MediaFields] | None = None, access_token: str | None = None, limit: int | None = None, after: str | None = None) -> PystagramApiResponse:
        """ Get a list of the most recently published photo and video Instagram Media objects published with a specific hashtag.
        :param hashtag_id: The ID of the hashtag to get recent media from.
        :type hashtag_id: str
        :param user_id: The ID of the Instagram user performing the query, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param fields: A list of :class:`pystagram.components.fields.media_fields.MediaFields` to get from the recent media, defaults to None
        :type fields: list[str | MediaFields] | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :param limit: The number of results to get per page, defaults to None
        :type limit: int, optional
        :param after: The cursor to get the next page of results, defaults to None
        :type after: str, optional
        :return: The response from the `GET /{hashtag-id}/recent_media` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "user_id": user_id or self.hashtag.graph_api.user_id,
            "fields": format_fields(fields),
            "limit": limit,
            "after": after,
            "access_token": access_token or self.hashtag.graph_api._access_token,
        }
        return self.hashtag.graph_api.api_request(method="GET", endpoint=f"/{hashtag_id}/recent_media", params=params)
