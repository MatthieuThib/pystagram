from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.protocols import GraphApiNodeProtocol


class CollaborationInvites:
    """ The `CollaborationInvites` node of the Instagram Graph API.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `CollaborationInvites` node of the Instagram Graph API."""
        self.user = user

    def get(self, limit: int | None = None, after: str | None = None, before: str | None = None, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get the pending collaboration invites received by an Instagram user.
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
        :return: The response from the `GET /{user-id}/collaboration_invites` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "limit": limit,
            "after": after,
            "before": before,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="GET", endpoint=f"/{user_id}/collaboration_invites", params=params)

    def create(self, media_id: str, accept: bool, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Answer a collaboration invite.
        :param media_id: The ID of the media
        :type media_id: str
        :param accept: Whether to accept or decline the invite
        :type accept: bool
        :param user_id: The ID of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `POST /{user-id}/collaboration_invites` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "media_id": media_id,
            "accept": accept,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="POST", endpoint=f"/{user_id}/collaboration_invites", params=params)
