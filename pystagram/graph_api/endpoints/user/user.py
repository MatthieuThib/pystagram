from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.decorators import facebook_login_only
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import PystagramGraphApiProtocol
from pystagram.components.fields import UserFields
from pystagram.graph_api.endpoints.user.available_catalogs import AvailableCatalogs
from pystagram.graph_api.endpoints.user.business_discovery import BusinessDiscovery
from pystagram.graph_api.endpoints.user.catalog_product_search import CatalogProductSearch
from pystagram.graph_api.endpoints.user.likes import Likes
from pystagram.graph_api.endpoints.user.collaboration_invites import CollaborationInvites
from pystagram.graph_api.endpoints.user.collaborative_media import CollaborativeMedia
from pystagram.graph_api.endpoints.user.collaborative_media_comments import CollaborativeMediaComments
from pystagram.graph_api.endpoints.user.content_publishing_limit import ContentPublishingLimit
from pystagram.graph_api.endpoints.user.insights import Insights
from pystagram.graph_api.endpoints.user.live_media import LiveMedia
from pystagram.graph_api.endpoints.user.media import Media
from pystagram.graph_api.endpoints.user.media_publish import MediaPublish
from pystagram.graph_api.endpoints.user.mentioned_comment import MentionedComment
from pystagram.graph_api.endpoints.user.mentioned_media import MentionedMedia
from pystagram.graph_api.endpoints.user.mentions import Mentions
from pystagram.graph_api.endpoints.user.product_appeal import ProductAppeal
from pystagram.graph_api.endpoints.user.recently_searched_hashtags import RecentlySearchedHashtags
from pystagram.graph_api.endpoints.user.stories import Stories
from pystagram.graph_api.endpoints.user.tags import Tags


class User:
    """ The `User` node of the Instagram Graph API.
    :param graph_api: An instance of the :class:`PystagramGraphApi` class.
    :type graph_api: :class:`PystagramGraphApi`
    """
    def __init__(self, graph_api: PystagramGraphApiProtocol) -> None:
        """ Initialize the `User` node of the Instagram Graph API."""
        self.graph_api = graph_api

    def get(self, user_id: str | None = None, fields: list[str | UserFields] | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get fields and edges on an Instagram Business or Creator Account.
        :param user_id: The ID of the user to get fields and edges from, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param fields: A list of :class:`pystagram.components.fields.user_fields.UserFields` to get from the user, defaults to None
        :type fields: list[str | UserFields] | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{user-id}` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.graph_api.user_id
        params = {
            "fields": format_fields(fields),
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(method="GET", endpoint=f"/{user_id}", params=params)

    @property
    @facebook_login_only
    def available_catalogs(self) -> AvailableCatalogs:
        """ The `AvailableCatalogs` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.available_catalogs.AvailableCatalogs` class for additional details.
        """
        return AvailableCatalogs(self)

    @property
    @facebook_login_only
    def business_discovery(self) -> BusinessDiscovery:
        """ The `BusinessDiscovery` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.business_discovery.BusinessDiscovery` class for additional details.
        """
        return BusinessDiscovery(self)

    @property
    @facebook_login_only
    def catalog_product_search(self) -> CatalogProductSearch:
        """ The `CatalogProductSearch` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.catalog_product_search.CatalogProductSearch` class for additional details.
        """
        return CatalogProductSearch(self)

    @property
    def content_publishing_limit(self) -> ContentPublishingLimit:
        """ The `ContentPublishingLimit` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.content_publishing_limit.ContentPublishingLimit` class for additional details.
        """
        return ContentPublishingLimit(self)

    @property
    def insights(self) -> Insights:
        """ The `Insights` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.insights.Insights` class for additional details.
        """
        return Insights(self)

    @property
    def live_media(self) -> LiveMedia:
        """ The `LiveMedia` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.live_media.LiveMedia` class for additional details.
        """
        return LiveMedia(self)

    @property
    def media(self) -> Media:
        """ The `Media` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.media.Media` class for additional details.
        """
        return Media(self)

    @property
    def media_publish(self) -> MediaPublish:
        """ The `MediaPublish` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.media_publish.MediaPublish` class for additional details.
        """
        return MediaPublish(self)

    @property
    def mentions(self) -> Mentions:
        """ The `Mentions` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.mentions.Mentions` class for additional details.
        """
        return Mentions(self)

    @property
    def mentioned_comment(self) -> MentionedComment:
        """ The `MentionedComment` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.mentioned_comment.MentionedComment` class for additional details.
        """
        return MentionedComment(self)

    @property
    def mentioned_media(self) -> MentionedMedia:
        """ The `MentionedMedia` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.mentioned_media.MentionedMedia` class for additional details.
        """
        return MentionedMedia(self)

    @property
    @facebook_login_only
    def product_appeal(self) -> ProductAppeal:
        """ The `ProductAppeal` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.product_appeal.ProductAppeal` class for additional details.
        """
        return ProductAppeal(self)

    @property
    @facebook_login_only
    def recently_searched_hashtags(self) -> RecentlySearchedHashtags:
        """ The `RecentlySearchedHashtags` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.recently_searched_hashtags.RecentlySearchedHashtags` class for additional details.
        """
        return RecentlySearchedHashtags(self)

    @property
    def stories(self) -> Stories:
        """ The `Stories` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.stories.Stories` class for additional details.
        """
        return Stories(self)

    @property
    def tags(self) -> Tags:
        """ The `Tags` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.tags.Tags` class for additional details.
        """
        return Tags(self)

    @property
    @facebook_login_only
    def likes(self) -> Likes:
        """ The `Likes` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.likes.Likes` class for additional details.
        """
        return Likes(self)

    @property
    @facebook_login_only
    def collaboration_invites(self) -> CollaborationInvites:
        """ The `CollaborationInvites` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.collaboration_invites.CollaborationInvites` class for additional details.
        """
        return CollaborationInvites(self)

    @property
    @facebook_login_only
    def collaborative_media(self) -> CollaborativeMedia:
        """ The `CollaborativeMedia` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.collaborative_media.CollaborativeMedia` class for additional details.
        """
        return CollaborativeMedia(self)

    @property
    @facebook_login_only
    def collaborative_media_comments(self) -> CollaborativeMediaComments:
        """ The `CollaborativeMediaComments` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.collaborative_media_comments.CollaborativeMediaComments` class for additional details.
        """
        return CollaborativeMediaComments(self)
