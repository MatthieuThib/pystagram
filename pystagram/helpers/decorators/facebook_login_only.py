from collections.abc import Callable
from functools import wraps
from typing import Any

from pystagram.flows.api_host import ApiHost
from pystagram.helpers.errors import PystagramLoginNotSupportedError


def facebook_login_only[**P, T](func: Callable[P, T]) -> Callable[P, T]:
    """ Reject calls made by a client using Instagram Login.
    Applies to the client and to its nodes, which hold it as `graph_api`. Unified Login is accepted, as it shares the host of Facebook Login.
    """
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        node: Any = args[0]
        client = getattr(node, "graph_api", node)
        if client.flow.host is ApiHost.INSTAGRAM:
            raise PystagramLoginNotSupportedError(f"{type(node).__name__}.{getattr(func, '__name__', '')}")
        return func(*args, **kwargs)
    return wrapper
