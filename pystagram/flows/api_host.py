from enum import Enum


class ApiHost(str, Enum):
    """ Host of the API, which only accepts the access tokens of its own logins."""
    # Facebook Login
    FACEBOOK = "graph.facebook.com"
    # Unified Login, alias of FACEBOOK as both logins share the same host
    UNIFIED = "graph.facebook.com"
    # Instagram Login
    INSTAGRAM = "graph.instagram.com"
