from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.components.fields import MediaFields
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol


class MentionedMedia:
    """ The `MentionedMedia` node of the Instagram Graph API.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `MentionedMedia` node of the Instagram Graph API."""
        self.user = user

    def get(self, media_id: str, fields: list[str | MediaFields] | None = None, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get data on an Instagram Media in which an Instagram User has been @mentioned in a caption by another Instagram user.
        :param media_id: The ID of the media to get data from.
        :type media_id: str
        :param fields: A list of :class:`pystagram.components.fields.media_fields.MediaFields` to get from the media, defaults to None
        :type fields: list[str | MediaFields] | None, optional
        :param user_id: The ID of the user to get the mentioned media from, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{user-id}/mentioned_media` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        media_fields = f"{{{format_fields(fields)}}}" if fields else ""
        params = {
            "fields": f"mentioned_media.media_id({media_id}){media_fields}",
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(
            method="GET", endpoint=f"/{user_id}", params=params
        )
