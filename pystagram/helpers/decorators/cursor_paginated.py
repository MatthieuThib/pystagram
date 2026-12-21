from collections.abc import Callable
from functools import wraps
from typing import Any

from pystagram.helpers.api_client import PystagramApiResponse


def _next_cursor(response: PystagramApiResponse) -> str | None:
    """ Return the cursor of the next page, None on the last page.
    The last page still holds an `after` cursor, only the absence of `next` tells it apart.
    """
    paging = response.data.get("paging", {})
    if not paging.get("next"):
        return None
    return paging.get("cursors", {}).get("after")


def cursor_paginated(
    endpoint_func: Callable[..., PystagramApiResponse],
) -> Callable[..., PystagramApiResponse]:
    """ Fetch every page of an endpoint, up to the `max_pages` of its node."""
    @wraps(endpoint_func)
    def wrapper(self: Any, *args: Any, **kwargs: Any) -> PystagramApiResponse:
        response: PystagramApiResponse = endpoint_func(self, *args, **kwargs)
        page: int = 1
        after = _next_cursor(response)
        all_data = list(response.data.get("data", []))
        last_response = response
        while after and (self.max_pages is None or page < self.max_pages):
            page_kwargs = {**kwargs, "after": after}
            last_response = endpoint_func(self, *args, **page_kwargs)
            all_data.extend(last_response.data.get("data", []))
            after = _next_cursor(last_response)
            page += 1
        if last_response is not response:
            last_response.data["data"] = all_data
        return last_response
    return wrapper
