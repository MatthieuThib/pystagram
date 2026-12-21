import os
import sys

from pystagram import AccessTokenFlow, ApiHost, PystagramClient
from pystagram.components.containers import ReelContainer

# The host depends on the login the access token comes from
client = PystagramClient(flow=AccessTokenFlow(os.environ["ACCESS_TOKEN"], host=ApiHost.FACEBOOK))

# Creating an empty container, then uploading a video from the disk: python upload_reel.py video.mp4
container_id = client.user.media.create(ReelContainer(resumable=True, caption="your caption #hashtag")).data["id"]
client.container.upload(container_id, sys.argv[1])

# Publishing the reel once it is processed
client.container.wait_until_ready(container_id)
client.user.media_publish.create(container_id=container_id)
