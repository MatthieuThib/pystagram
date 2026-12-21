from collections.abc import Sequence

from pystagram.components.breakdown import Breakdown
from pystagram.components.metric_type import MetricType
from pystagram.components.timeframe import Timeframe
from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.components.metrics import InsightMetrics
from pystagram.components.periods import Periods
from pystagram.components.strtotime import Strtotime
from pystagram.components.timestamp import Timestamp
from pystagram.helpers.decorators import cursor_paginated
from pystagram.helpers.formatters import enum_value, format_fields, format_values
from pystagram.helpers.protocols import GraphApiNodeProtocol


class Insights:
    """ The `Insights` node of the Instagram Graph API.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `Insights` node of the Instagram Graph API."""
        self.user = user
        self.max_pages = self.user.graph_api.MAX_PAGES

    @cursor_paginated
    def get(self, metric: Sequence[str | InsightMetrics], period: Periods, since: Timestamp | Strtotime | None = None, until: Timestamp | Strtotime | None = None, user_id: str | None = None, after: str | None = None, access_token: str | None = None, metric_type: MetricType | None = None, breakdown: Breakdown | Sequence[Breakdown] | None = None, timeframe: Timeframe | None = None) -> PystagramApiResponse:
        """ Get insights on an Instagram user

        :param metric: A list of :class:`pystagram.components.metrics.insight_metrics.InsightMetrics` to get insights on.
        :type metric: Sequence[str | InsightMetrics]
        :param period: The period of time to get insights from.
        :type period: Periods
        :param since: The start time of the insights, defaults to None
        :type since: Timestamp | Strtotime | None, optional
        :param until: The end time of the insights, defaults to None
        :type until: Timestamp | Strtotime | None, optional
        :param user_id: The ID of the user to get insights from, inferred from the `User` instance if None, defaults to None
        :type user_id: str, optional
        :param after: The cursor to get the next page of insights, defaults to None
        :type after: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :param metric_type: How to aggregate the results, required by most metrics, defaults to None
        :type metric_type: MetricType | None, optional
        :param breakdown: How to break down the results, only with `MetricType.TOTAL_VALUE`, defaults to None
        :type breakdown: Breakdown | Sequence[Breakdown] | None, optional
        :param timeframe: The period covered by demographic metrics, which replaces `since` and `until`, defaults to None
        :type timeframe: Timeframe | None, optional
        :return: The response from the `GET /{user-id}/insights` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "metric": format_values(metric),
            "period": enum_value(period),
            "metric_type": enum_value(metric_type),
            "breakdown": enum_value(breakdown) if isinstance(breakdown, str) else format_fields(breakdown),
            "timeframe": enum_value(timeframe),
            "since": since,
            "until": until,
            "after": after,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="GET", endpoint=f"/{user_id}/insights", params=params)
