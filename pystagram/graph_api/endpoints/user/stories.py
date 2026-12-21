from typing import NoReturn
from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import GraphApiNodeProtocol
from pystagram.components.fields import MediaFields
from pystagram.helpers.errors import (
    PystagramApiEndpointError,
    PystagramApiNotSupportedError,
)


class Stories:
    """ The `Stories` node of the Instagram Graph API.
    :param user: An instance of the :class:`User` class.
    :type user: :class:`User`
    """
    def __init__(self, user: GraphApiNodeProtocol) -> None:
        """ Initialize the `Stories` node of the Instagram Graph API."""
        self.user = user

    def get(self, user_id: str | None = None, access_token: str | None = None, fields: list[str | MediaFields] | None = None, limit: int | None = None, after: str | None = None) -> PystagramApiResponse:
        """ Get a collection of story Instagram Media objects on an Instagram User.
        :param user_id: The ID of the user to get stories from, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :param fields: A list of :class:`pystagram.components.fields.MediaFields` to get, defaults to None
        :type fields: list[str | MediaFields] | None, optional
        :param limit: The number of results to get per page, defaults to None
        :type limit: int, optional
        :param after: The cursor to get the next page of results, defaults to None
        :type after: str, optional
        :return: The response from the `GET /{user-id}/stories` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        user_id = user_id or self.user.graph_api.user_id
        params = {
            "fields": format_fields(fields),
            "limit": limit,
            "after": after,
            "access_token": access_token or self.user.graph_api._access_token,
        }
        return self.user.graph_api.api_request(method="GET", endpoint=f"/{user_id}/stories", params=params)

    def create(self, *args, **kwargs) -> NoReturn:
        """ [Not Supported] Create a story Instagram Media.
        :raises PystagramApiEndpointError: User story creation is supported by the User Media node
        """
        raise PystagramApiEndpointError(
            "User story creation is supported by the User Media node, "
            "consider using the User Media node to update a media."
            "See the :class:`pystagram.graph_api.endpoints.user.media.media.Media` class for additional details."
        )

    def update(self, *args, **kwargs) -> NoReturn:
        """ [Not Supported] Update a story Instagram Media.
        :raises PystagramApiNotSupportedError: Instagram user story update is not supported by the Instagram Graph API.
        """
        raise PystagramApiNotSupportedError("Story update is not supported by the Instagram Graph API")

    def delete(self, *args, **kwargs) -> NoReturn:
        """ [Not Supported] Delete a story Instagram Media.
        :raises PystagramApiEndpointError: Story deletion is only supported by the Media node.
        """
        raise PystagramApiEndpointError(
            "Story deletion is only supported by the Media node, consider using `media.delete`. "
            "See the :class:`pystagram.graph_api.endpoints.media.media.Media` class for additional details."
        )
