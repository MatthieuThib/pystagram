from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.protocols import GraphApiNodeProtocol


class Likes:
    """ The `Likes` node of the Instagram Graph API.
    Requires the `instagram_manage_engagement` permission. More than 50 requests in 5 seconds block the account for an hour.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `Likes` node of the Instagram Graph API."""
        self.user = user

    def create(self, media_id: str | None = None, comment_id: str | None = None, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Like a media or a comment. Stories are not supported.
        :param media_id: The ID of the media, defaults to None
        :type media_id: str | None, optional
        :param comment_id: The ID of the comment or reply, defaults to None
        :type comment_id: str | None, optional
        :param user_id: The ID of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `POST /{user-id}/likes` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        if (media_id is None) == (comment_id is None):
            raise ValueError("Exactly one of media_id and comment_id should be provided.")
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "media_id": media_id,
            "comment_id": comment_id,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="POST", endpoint=f"/{user_id}/likes", params=params)

    def delete(self, media_id: str | None = None, comment_id: str | None = None, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Remove the like of a media or a comment.
        :param media_id: The ID of the media, defaults to None
        :type media_id: str | None, optional
        :param comment_id: The ID of the comment or reply, defaults to None
        :type comment_id: str | None, optional
        :param user_id: The ID of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `DELETE /{user-id}/likes` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        if (media_id is None) == (comment_id is None):
            raise ValueError("Exactly one of media_id and comment_id should be provided.")
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "media_id": media_id,
            "comment_id": comment_id,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="DELETE", endpoint=f"/{user_id}/likes", params=params)
