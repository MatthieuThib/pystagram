from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import CommentFields


class PromptResponse:
    """ The `PromptResponse` node of the Instagram Graph API.
    :param media: An instance of the :class:`Media` class.
    :type media: :class:`Media`
    """
    def __init__(self, media: GraphApiNodeProtocol) -> None:
        """ Initialize the `PromptResponse` node of the Instagram Graph API."""
        self.media = media

    def get(self, media_id: str, fields: list[str | CommentFields] | None = None, limit: int | None = None, after: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get the comments answering the prompt attached to a media.
        :param media_id: The ID of the media
        :type media_id: str
        :param fields: A list of :class:`pystagram.components.fields.CommentFields` to get, defaults to None
        :type fields: list[str | CommentFields] | None, optional
        :param limit: The number of results to get per page, defaults to None
        :type limit: int | None, optional
        :param after: The cursor to get the next page of results, defaults to None
        :type after: str | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{media-id}/prompt_response` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "fields": format_fields(fields),
            "limit": limit,
            "after": after,
            "access_token": access_token or self.media.graph_api._access_token,
        }
        return self.media.graph_api.api_request(method="GET", endpoint=f"/{media_id}/prompt_response", params=params)
