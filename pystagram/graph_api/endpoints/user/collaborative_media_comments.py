from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import CommentFields


class CollaborativeMediaComments:
    """ The `CollaborativeMediaComments` node of the Instagram Graph API.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `CollaborativeMediaComments` node of the Instagram Graph API."""
        self.user = user

    def get(self, media_id: str, parent_comment_id: str | None = None, fields: list[str | CommentFields] | None = None, limit: int | None = None, after: str | None = None, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get the comments of a media on which an Instagram user is an accepted collaborator.
        :param media_id: The ID of the media
        :type media_id: str
        :param parent_comment_id: The ID of a comment, to get its replies instead, defaults to None
        :type parent_comment_id: str | None, optional
        :param fields: A list of :class:`pystagram.components.fields.CommentFields` to get, defaults to None
        :type fields: list[str | CommentFields] | None, optional
        :param limit: The number of results to get per page, defaults to None
        :type limit: int | None, optional
        :param after: The cursor to get the next page of results, defaults to None
        :type after: str | None, optional
        :param user_id: The ID of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{user-id}/collaborative_media_comments` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "media_id": media_id,
            "parent_comment_id": parent_comment_id,
            "fields": format_fields(fields),
            "limit": limit,
            "after": after,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="GET", endpoint=f"/{user_id}/collaborative_media_comments", params=params)
