from abc import ABC
from typing import Any

from pystagram.components.base_component import BaseComponent


def _to_param(value: Any) -> Any:
    """ Convert components, alone or in a list, to dictionaries."""
    if isinstance(value, BaseComponent):
        return value.dict()
    if isinstance(value, list):
        return [_to_param(item) for item in value]
    return value


class BaseContainer(ABC):
    """ Abstract class for an Instagram Container. Attributes are named after the parameters of the API."""
    @property
    def fields(self) -> dict[str, Any]:
        """ Returns the parameters of the container as a dictionary, leaving out those which are not set."""
        return {key: _to_param(value) for key, value in self.__dict__.items() if value is not None}

    def _set_video(self, video_url: str | None, resumable: bool) -> None:
        """ Set where the video comes from: a public URL, or a file uploaded once the container is created."""
        if (video_url is not None) == resumable:
            raise ValueError("Either provide a video_url or set resumable to True to upload a file.")
        self.video_url = video_url
        self.upload_type = "resumable" if resumable else None

    def _check_caption_add_ons(self) -> None:
        """ Check the poll or comment prompt attached to the caption."""
        fields = self.fields
        poll = "poll_attachment" in fields
        prompt = bool(fields.get("is_comment_prompt_used"))
        if poll and prompt:
            raise ValueError("poll_attachment and is_comment_prompt_used cannot be combined.")
        if (poll or prompt) and not fields.get("caption"):
            raise ValueError("A poll or a comment prompt requires a caption, which holds the question.")
        if fields.get("is_poll_duration_extended") and not poll:
            raise ValueError("is_poll_duration_extended requires a poll_attachment.")
