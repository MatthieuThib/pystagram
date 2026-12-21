from collections.abc import Sequence

from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.components.breakdown import Breakdown
from pystagram.components.metrics import MediaMetrics, ReelMetrics, StoryMetrics
from pystagram.helpers.formatters import enum_value, format_values
from pystagram.helpers.protocols import GraphApiNodeProtocol


class Insights:
    """ The `Insights` node of the Instagram Graph API.
    :param media: An instance of the :class:`Media` class.
    :type media: :class:`Media`
    """
    def __init__(self, media: GraphApiNodeProtocol) -> None:
        """ Initialize the `Insights` node of the Instagram Graph API."""
        self.media = media

    def get(self, media_id: str, metrics: Sequence[str | MediaMetrics | ReelMetrics | StoryMetrics], breakdown: Breakdown | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get insights data on an Instagram media.
        :param media_id: The ID of the media to get insights data from.
        :type media_id: str
        :param metrics: The metrics to get, which depend on the type of the media, see :mod:`pystagram.components.metrics`
        :type metrics: Sequence[str | MediaMetrics | ReelMetrics | StoryMetrics]
        :param breakdown: The breakdown of the insights data, only for the `navigation` and `profile_activity` metrics, defaults to None
        :type breakdown: Breakdown | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{media-id}/insights` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "metric": format_values(metrics),
            "breakdown": enum_value(breakdown),
            "access_token": access_token or self.media.graph_api._access_token,
        }
        return self.media.graph_api.api_request(method="GET", endpoint=f"/{media_id}/insights", params=params)
