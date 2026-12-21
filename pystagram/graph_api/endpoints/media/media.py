from typing import NoReturn
from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import PystagramGraphApiProtocol
from pystagram.components.fields import MediaFields
from pystagram.graph_api.endpoints.media.children import Children
from pystagram.graph_api.endpoints.media.collaborators import Collaborators
from pystagram.graph_api.endpoints.media.comments import Comments
from pystagram.graph_api.endpoints.media.insights import Insights
from pystagram.graph_api.endpoints.media.product_tags import ProductTags
from pystagram.graph_api.endpoints.media.poll_attachment import PollAttachment
from pystagram.graph_api.endpoints.media.prompt_response import PromptResponse
from pystagram.helpers.decorators import facebook_login_only
from pystagram.helpers.errors import PystagramApiEndpointError


class Media:
    """ The `Media` node of the Instagram Graph API.
    :param graph_api: An instance of the :class:`PystagramGraphApi` class.
    :type graph_api: :class:`PystagramGraphApi`
    """
    def __init__(self, graph_api: PystagramGraphApiProtocol) -> None:
        """ Initialize the `Media` node of the Instagram Graph API."""
        self.graph_api = graph_api

    def get(self, media_id: str, fields: list[str | MediaFields] | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get fields and edges on an Instagram media.
        :param media_id: The ID of the media to get fields and edges from.
        :type media_id: str
        :param fields: A list of :class:`pystagram.components.fields.media_fields.MediaFields` to get from the media, defaults to None
        :type fields: list[str | MediaFields] | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{media-id}` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "fields": format_fields(fields),
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(method="GET", endpoint=f"/{media_id}", params=params)

    def create(self, *args, **kwargs) -> NoReturn:
        """ [Not Supported] Create an Instagram Media.
        :raises PystagramApiEndpointError: Media creation is only supported by the User Media node
        """
        raise PystagramApiEndpointError(
            "Media creation is only supported by the User Media node, "
            "consider using the User Media node to create a media."
            "See the :class:`pystagram.graph_api.endpoints.user.media.Media` class for additional details."
        )

    def update(self, media_id: str, comment_enabled: bool | None = True, access_token: str | None = None) -> PystagramApiResponse:
        """ Update an Instagram media. Only the `comment_enabled` field can be updated.
        :param media_id: The ID of the media to update.
        :type media_id: str
        :param comment_enabled: Whether comments are enabled on the media, defaults to True
        :type comment_enabled: bool | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        """
        params = {
            "comment_enabled": comment_enabled,
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(method="POST", endpoint=f"/{media_id}", params=params)

    @facebook_login_only
    def delete(self, media_id: str, access_token: str | None = None) -> PystagramApiResponse:
        """ Delete a post, a story, a reel or a whole carousel. Requires the `instagram_manage_contents` permission.
        :param media_id: The ID of the media to delete. The media of a carousel cannot be deleted individually.
        :type media_id: str
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `DELETE /{media-id}` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(method="DELETE", endpoint=f"/{media_id}", params=params)

    @property
    def children(self) -> Children:
        """ The `Children` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.media.children.Children` class for more information.
        """
        return Children(self)

    @property
    @facebook_login_only
    def collaborators(self) -> Collaborators:
        """ The `Collaborators` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.media.collaborators.Collaborators` class for more information.
        """
        return Collaborators(self)

    @property
    def comments(self) -> Comments:
        """ The `Comments` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.media.comments.Comments` class for more information.
        """
        return Comments(self)

    @property
    def insights(self) -> Insights:
        """ The `Insights` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.media.insights.Insights` class for more information.
        """
        return Insights(self)

    @property
    @facebook_login_only
    def product_tags(self) -> ProductTags:
        """ The `ProductTags` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.media.product_tags.ProductTags` class for more information.
        """
        return ProductTags(self)

    @property
    @facebook_login_only
    def poll_attachment(self) -> PollAttachment:
        """ The `PollAttachment` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.media.poll_attachment.PollAttachment` class for more information.
        """
        return PollAttachment(self)

    @property
    @facebook_login_only
    def prompt_response(self) -> PromptResponse:
        """ The `PromptResponse` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.media.prompt_response.PromptResponse` class for more information.
        """
        return PromptResponse(self)
