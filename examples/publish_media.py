import os

# Importing the necessary modules
from pystagram import AccessTokenFlow, ApiHost, PystagramClient
from pystagram.components.containers import ImageContainer

# The host depends on the login the access token comes from
client = PystagramClient(flow=AccessTokenFlow(os.environ["ACCESS_TOKEN"], host=ApiHost.FACEBOOK))

# Creating an ImageContainer with the image URL and caption
container = ImageContainer(
    image_url="https://www.example.com/image.jpg",  # The URL of the image
    caption="your caption #hashtag",  # The caption for the image
    # Additional parameters can be added here
)

# Creating a media object with the ImageContainer
response = client.user.media.create(container)
# Extracting the ID of the created media object
container_id = response.data.get("id")
assert container_id is not None

# Publishing the created media object
client.user.media_publish.create(container_id=container_id)
