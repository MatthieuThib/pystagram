from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.protocols import GraphApiNodeProtocol


class PollAttachment:
    """ The `PollAttachment` node of the Instagram Graph API.
    :param media: An instance of the :class:`Media` class.
    :type media: :class:`Media`
    """
    def __init__(self, media: GraphApiNodeProtocol) -> None:
        """ Initialize the `PollAttachment` node of the Instagram Graph API."""
        self.media = media

    def get(self, media_id: str, access_token: str | None = None) -> PystagramApiResponse:
        """ Get the options and the votes of the poll attached to a media.
        :param media_id: The ID of the media
        :type media_id: str
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{media-id}/poll_attachment` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "access_token": access_token or self.media.graph_api._access_token,
        }
        return self.media.graph_api.api_request(method="GET", endpoint=f"/{media_id}/poll_attachment", params=params)
