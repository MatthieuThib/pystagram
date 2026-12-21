from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import MediaFields

class Children:
    """ The `Children` node of the Instagram Graph API.
    :param media: An instance of the :class:`Media` class.
    :type media: :class:`Media`
    """
    def __init__(self, media: GraphApiNodeProtocol) -> None:
        """ Initialize the `Children` node of the Instagram Graph API."""
        self.media = media

    def get(self, media_id: str, access_token: str | None = None, fields: list[str | MediaFields] | None = None) -> PystagramApiResponse:
        """ Get a list of Instagram Media objects on an Instagram album Media object.
        :param media_id: The ID of the media to get children from.
        :type media_id: str
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :param fields: A list of :class:`pystagram.components.fields.MediaFields` to get, defaults to None
        :type fields: list[str | MediaFields] | None, optional
        :return: The response from the `GET /{media-id}/children` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "fields": format_fields(fields),
            "access_token": access_token or self.media.graph_api._access_token,
        }
        return self.media.graph_api.api_request(method="GET", endpoint=f"/{media_id}/children", params=params)
