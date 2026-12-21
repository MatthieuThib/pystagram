import builtins
from typing import Any

from pystagram.components.base_component import BaseComponent


class AudioConfiguration(BaseComponent):
    """ Audio to attach to a reel. Not available with Instagram Login.

    :param audio_id: ID of the audio, see the `ig_audio` node.
    :type audio_id: str
    :param audio_volume: Volume of the audio, from 1 to 100, defaults to 100.
    :type audio_volume: int, optional
    :param video_volume: Volume of the original audio of the video, from 1 to 100, defaults to 100.
    :type video_volume: int, optional
    """
    def __init__(self, audio_id: str, audio_volume: int = 100, video_volume: int = 100) -> None:
        self.audio_id = audio_id
        self.audio_volume = audio_volume
        self.video_volume = video_volume

    def dict(self) -> builtins.dict[str, Any]:
        """ Return a dictionary representation of the audio configuration."""
        return {
            "audio_id": self.audio_id,
            "audio_volume": self.audio_volume,
            "video_volume": self.video_volume,
        }
