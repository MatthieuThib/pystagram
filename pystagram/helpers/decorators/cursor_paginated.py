from collections.abc import Callable
from functools import wraps
from typing import Any

from pystagram.helpers.api_client import PystagramApiResponse


def cursor_paginated(
    endpoint_func: Callable[..., PystagramApiResponse],
) -> Callable[..., PystagramApiResponse]:
    @wraps(endpoint_func)
    def wrapper(self: Any, *args: Any, **kwargs: Any) -> PystagramApiResponse:
        response: PystagramApiResponse = endpoint_func(self, *args, **kwargs)
        page: int = 1
        after: str | None = (
            response.data.get("paging", {})
            .get("cursors", {})
            .get("after")
        )
        all_data = list(response.data.get("data", []))
        last_response = response
        while after and (self.max_pages is None or page < self.max_pages):
            page_kwargs = {**kwargs, "after": after}
            last_response = endpoint_func(self, *args, **page_kwargs)
            all_data.extend(last_response.data.get("data", []))
            after = (
                last_response.data.get("paging", {})
                .get("cursors", {})
                .get("after")
            )
            page += 1
        if last_response is not response:
            last_response.data["data"] = all_data
        return last_response
    return wrapper
