from pystagram.components.audio import AudioType
from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import enum_value
from pystagram.helpers.protocols import PystagramGraphApiProtocol


class IgAudio:
    """ The `IgAudio` node of the Instagram Graph API.
    :param graph_api: An instance of the :class:`PystagramGraphApi` class.
    :type graph_api: :class:`PystagramGraphApi`
    """
    def __init__(self, graph_api: PystagramGraphApiProtocol) -> None:
        """ Initialize the `IgAudio` node of the Instagram Graph API."""
        self.graph_api = graph_api

    def get(self, audio_id: str, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get the metadata of an audio.
        :param audio_id: The ID of the audio.
        :type audio_id: str
        :param user_id: The ID of the Instagram user performing the query, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{audio-id}` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "user_id": user_id or self.graph_api.user_id,
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(method="GET", endpoint=f"/{audio_id}", params=params)

    def search(self, audio_type: AudioType, search_query: str | None = None, user_id: str | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Search for audios to attach to a reel, see :class:`pystagram.components.audio.AudioConfiguration`.
        The results are in the `audio` key of the response.
        :param audio_type: The type of audio to search for.
        :type audio_type: AudioType
        :param search_query: The keywords to search for, None to get trending audios, defaults to None
        :type search_query: str, optional
        :param user_id: The ID of the Instagram user performing the query, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type user_id: str, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /ig_audio` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "audio_type": enum_value(audio_type),
            "search_query": search_query,
            "user_id": user_id or self.graph_api.user_id,
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(method="GET", endpoint="/ig_audio", params=params)
