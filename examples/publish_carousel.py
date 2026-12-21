import os

from pystagram import AccessTokenFlow, ApiHost, PystagramClient
from pystagram.components.containers import CarouselContainer, ImageContainer, VideoContainer

# The host depends on the login the access token comes from
client = PystagramClient(flow=AccessTokenFlow(os.environ["ACCESS_TOKEN"], host=ApiHost.FACEBOOK))

# Creating the images and videos of the carousel
items = [
    ImageContainer("https://www.example.com/image.jpg", is_carousel_item=True),
    VideoContainer("https://www.example.com/video.mp4"),
]
children = [client.user.media.create(item).data["id"] for item in items]
for child in children:
    client.container.wait_until_ready(child)

# Creating the carousel, then publishing it
carousel_id = client.user.media.create(CarouselContainer(children, caption="your caption #hashtag")).data["id"]
client.container.wait_until_ready(carousel_id)
client.user.media_publish.create(container_id=carousel_id)
