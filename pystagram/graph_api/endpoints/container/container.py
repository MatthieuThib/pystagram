import os
import time
from typing import IO, NoReturn
from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import format_fields
from pystagram.helpers.protocols import PystagramGraphApiProtocol
from pystagram.components.fields import ContainerFields
from pystagram.helpers.decorators import facebook_login_only
from pystagram.helpers.errors import (
    PystagramApiEndpointError,
    PystagramApiError,
    PystagramApiNotSupportedError,
    PystagramApiTimeoutError,
    PystagramPublishingError,
)


class Container:
    """ The `Container` node of the Instagram Graph API.
    :param graph_api: An instance of the :class:`PystagramGraphApi` class.
    :type graph_api: :class:`PystagramGraphApi`
    """

    UPLOAD_URI: str = "rupload.facebook.com/ig-api-upload"
    """ The base URI of resumable uploads."""

    def __init__(self, graph_api: PystagramGraphApiProtocol) -> None:
        """ Initialize the `Container` node of the Instagram Graph API."""
        self.graph_api = graph_api

    def get(self, container_id: str, fields: list[str | ContainerFields] | None = None, access_token: str | None = None) -> PystagramApiResponse:
        """ Get fields and edges on an Instagram container.
        :param container_id: The ID of the container to get fields and edges from.
        :type container_id: str
        :param fields: A list of :class:`pystagram.components.fields.container_fields.ContainerFields` to get from the container, defaults to None
        :type fields: list[str | ContainerFields] | None, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /{container-id}` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "fields": format_fields(fields),
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(method="GET", endpoint=f"/{container_id}", params=params)

    def create(self, *args, **kwargs) -> NoReturn:
        """ [Not Supported] Create an Instagram container.
        :raises PystagramApiEndpointError: Container creation is only supported by the User Media node
        """
        raise PystagramApiEndpointError(
            "Container creation is only supported by the User Media node, "
            "consider using the User Media node to create a container."
            "See the :class:`pystagram.graph_api.endpoints.user.media.Media` class for additional details."
        )

    def update(self, *args, **kwargs) -> NoReturn:
        """ [Not Supported] Update an Instagram comment.
        :raises PystagramApiNotSupportedError: Container update is not supported by the Instagram Graph API.
        """
        raise PystagramApiNotSupportedError(
            "Container update is not supported by the Instagram Graph API, "
            "container will expire after 24 hours."
        )

    def delete(self, *args, **kwargs) -> NoReturn:
        """ [Not Supported] Delete an Instagram comment.
        :raises PystagramApiNotSupportedError: Container deletion is not supported by the Instagram Graph API.
        """
        raise PystagramApiNotSupportedError(
            "Container deletion is not supported by the Instagram Graph API, "
            "container will expire after 24 hours."
        )

    @facebook_login_only
    def upload(self, container_id: str, video: str | os.PathLike[str] | IO[bytes], offset: int = 0, access_token: str | None = None, timeout: float = 600.0) -> PystagramApiResponse:
        """ Upload a video file to a container created with `resumable=True`.
        :param container_id: The ID of the container.
        :type container_id: str
        :param video: The path of the video, or a seekable file opened in binary mode.
        :type video: str | os.PathLike[str] | IO[bytes]
        :param offset: The position of the first byte to send, see :meth:`resume_upload` to continue an interrupted upload, defaults to 0
        :type offset: int, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :param timeout: Seconds to wait for the API to answer, defaults to 600
        :type timeout: float, optional
        :return: The response from the `POST /{container-id}` endpoint of the upload host.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        if isinstance(video, (str, os.PathLike)):
            with open(video, "rb") as file:
                return self.upload(container_id, file, offset, access_token, timeout)

        token = access_token or self.graph_api._access_token
        if not token:
            raise PystagramApiError("An access token is required to upload a video.")
        file_size = video.seek(0, os.SEEK_END)
        video.seek(offset)
        return self.graph_api.api_request(
            method="POST",
            endpoint=f"/{container_id}",
            params={},
            base_url=f"https://{self.UPLOAD_URI}/{self.graph_api.api_version}",
            headers={
                "Authorization": f"OAuth {token}",
                "offset": str(offset),
                "file_size": str(file_size),
            },
            body=video,
            timeout=timeout,
        )

    @facebook_login_only
    def resume_upload(self, container_id: str, video: str | os.PathLike[str] | IO[bytes], access_token: str | None = None, timeout: float = 600.0) -> PystagramApiResponse:
        """ Continue an interrupted upload from the last byte received by the API.
        :param container_id: The ID of the container.
        :type container_id: str
        :param video: The path of the video, or a seekable file opened in binary mode.
        :type video: str | os.PathLike[str] | IO[bytes]
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :param timeout: Seconds to wait for the API to answer, defaults to 600
        :type timeout: float, optional
        :return: The response from the `POST /{container-id}` endpoint of the upload host, or the status of the container if the API already received the whole video.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        status = self.get(container_id, fields=[ContainerFields.VIDEO_STATUS], access_token=access_token)
        uploading_phase = status.data.get("video_status", {}).get("uploading_phase", {})
        offset = int(uploading_phase.get("bytes_transferred", 0))
        file_size = os.path.getsize(video) if isinstance(video, (str, os.PathLike)) else video.seek(0, os.SEEK_END)
        if 0 < file_size <= offset:
            return status
        return self.upload(container_id, video, offset, access_token, timeout)

    def wait_until_ready(self, container_id: str, timeout: float = 300.0, interval: float = 60.0, access_token: str | None = None) -> PystagramApiResponse:
        """ Wait for a container to be ready to be published, which takes some time with videos.
        :param container_id: The ID of the container.
        :type container_id: str
        :param timeout: The maximum number of seconds to wait, defaults to 300
        :type timeout: float, optional
        :param interval: The number of seconds between two checks, defaults to 60 as recommended by Meta
        :type interval: float, optional
        :param access_token: The access token of the Instagram user, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The status of the container.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        :raises PystagramPublishingError: The container is expired, or its media could not be processed.
        :raises PystagramApiTimeoutError: The container is still not ready after the timeout.
        """
        deadline = time.monotonic() + timeout
        while True:
            response = self.get(
                container_id, fields=[ContainerFields.STATUS_CODE, ContainerFields.STATUS], access_token=access_token
            )
            status_code = response.data.get("status_code")
            if status_code in ("FINISHED", "PUBLISHED"):
                return response
            if status_code in ("ERROR", "EXPIRED"):
                raise PystagramPublishingError(
                    f"Container {container_id} cannot be published: {response.data.get('status') or status_code}"
                )
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise PystagramApiTimeoutError(f"Container {container_id} is not ready after {timeout} seconds")
            time.sleep(min(interval, remaining))
