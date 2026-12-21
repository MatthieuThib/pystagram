![Pystagram logo](https://raw.githubusercontent.com/MatthieuThib/pystagram/main/logo.svg)

[Home](https://github.com/MatthieuThib/pystagram) • [Docs](https://readthedocs.org/projects/pystagram/) • [PyPI](https://pypi.org/project/pystagram/) • [Features](#features) • [Installation](#installation) • [Usage](#usage) • [Contributors](#contributors)

[![Python Version](https://img.shields.io/pypi/pyversions/pystagram)](https://pypi.org/project/pystagram)
[![Tag](https://img.shields.io/github/v/tag/MatthieuThib/pystagram)](https://github.com/MatthieuThib/pystagram/tags)
[![GitHub Release](https://img.shields.io/badge/github-release-blue?logo=GitHub)](https://github.com/MatthieuThib/pystagram/releases/latest)
[![PyPI](https://img.shields.io/pypi/v/pystagram.svg?label=pip&logo=PyPI&logoColor=white)](https://pypi.org/project/pystagram)
[![PyPI Downloads](https://img.shields.io/pypi/dm/pystagram.svg?color=blue&label=Downloads&logo=pypi&logoColor=gold)](https://pypi.org/project/pystagram)
[![Wheel](https://img.shields.io/pypi/wheel/pystagram?color=blue)](https://pypi.org/project/pystagram)
[![GitHub Package](https://img.shields.io/badge/github-package-blue?logo=GitHub)](https://github.com/MatthieuThib/pystagram/pkgs/container/pystagram)
[![DockerHub](https://img.shields.io/badge/dockerhub-image-blue?logo=Docker)](https://hub.docker.com/repository/docker/matthieuthib/pystagram/general)
[![License](https://img.shields.io/github/license/MatthieuThib/pystagram?color=blue)](https://opensource.org/licenses/MIT)

**Pystagram** is a python client for Instagram APIs.

It provides a simple and easy to use interface for the [Instagram Platform](https://developers.facebook.com/documentation/instagram-platform/overview), version **v27.0** of the Graph API, whatever the way your users log in:

| Login | Flow | Facebook Page | Notes |
|---|---|---|---|
| Unified Login | `UnifiedLoginFlow` | Not required | Recommended by Meta for new integrations |
| Facebook Login | `FacebookLoginFlow` | Required | |
| Instagram Login | `InstagramLoginFlow` | Not required | Some endpoints are not available |
| None, you already have an access token | `AccessTokenFlow` | Depends on the token | No app ID or secret needed |

The client is the same for all of them: `PystagramClient(flow=...)`.

> Upgrading from 1.x? See the [migration guide](https://github.com/MatthieuThib/pystagram/blob/main/MIGRATION.md). The Instagram Basic Display API was shut down by Meta on December 4, 2024, and its client has been removed.

## Features

- get and publish media (images, reels, stories, carousels)
- manage and reply to comments
- get insights about accounts and media
- log users in with Instagram or Facebook

And, except with Instagram Login:

- upload local videos, with resumable uploads
- delete media
- perform hashtag searches and business discovery
- like media and comments
- manage collaborations and product tags
- search for audio to attach to reels

## Installation

### PyPI (Python)

[![PyPI](https://img.shields.io/pypi/v/pystagram.svg?label=pip&logo=PyPI&logoColor=white)](https://pypi.org/project/pystagram)

```bash
pip install pystagram
```

### Source Code (GitHub)

[![GitHub Release](https://img.shields.io/badge/github-release-blue?logo=GitHub)](https://github.com/MatthieuThib/pystagram/releases/latest)

```bash
git clone https://github.com/MatthieuThib/pystagram.git
cd pystagram
pip install .
```

## Usage

### Setup account

Follow the getting started guide of the login you use to get the necessary credentials:

- [Unified Login](https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-unified-login/get-started)
- [Facebook Login](https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-facebook-login/get-started)
- [Instagram Login](https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/get-started)

This will provide you with the following credentials:

- App ID and App Secret, to log users in (with Instagram Login, use the *Instagram* app ID and secret, which differ from those of the Meta app)
- Access Token, if you generate one from the App Dashboard

Instagram APIs use access tokens to authenticate requests. Those tokens are tied to specific permissions and can be generated for different purposes.
Before calling any endpoint, make sure that the access token has the necessary permissions to request the endpoint.

See the [Permissions](https://developers.facebook.com/docs/permissions) page for more information.

### Code examples

#### Using your own access token

```python
import os

from pystagram import AccessTokenFlow, ApiHost, PystagramClient

client = PystagramClient(flow=AccessTokenFlow(os.environ["ACCESS_TOKEN"], host=ApiHost.FACEBOOK))
```

Each host only accepts its own tokens: use `ApiHost.FACEBOOK`, `ApiHost.UNIFIED` or `ApiHost.INSTAGRAM`, depending on the login the token was created with.

#### Logging users in

```python
import os

from pystagram import InstagramLoginFlow, PystagramClient
from pystagram.components.scopes import Scopes

# Or FacebookLoginFlow(app_id, app_secret), or UnifiedLoginFlow(app_id, app_secret, config_id)
flow = InstagramLoginFlow(os.environ["INSTAGRAM_APP_ID"], os.environ["INSTAGRAM_APP_SECRET"])
client = PystagramClient(flow=flow)

# 1. Redirect the user to this URL. With UnifiedLoginFlow, the scopes are set in the login configuration instead.
redirect_uri = "https://www.example.com/callback"
url = client.flow.authorization_url(redirect_uri, [Scopes.INSTAGRAM_BUSINESS_BASIC], state="<RANDOM_VALUE>")

# 2. Check the state, then exchange the code received on the redirect URI. The client is ready to use.
token = client.authenticate("<CODE>", redirect_uri)
client.user.media.get()

# 3. Store token.access_token, and use it to create the client next time
client = PystagramClient(flow=flow, access_token=token.access_token)
```

A flow never keeps the access tokens of the users who log in: share it across your app, and create one client per user.

With Instagram Login, `client.refresh_token()` extends a token for 60 days. With the other logins, the user must log in again once the token has expired.

Any class with the members of the `pystagram.flows.Flow` protocol can be used as a flow.

#### Publishing an image

```python
from pystagram.components.containers import ImageContainer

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

# Publishing the created media object
client.user.media_publish.create(container_id=container_id)
```

#### Publishing a carousel

The images and videos of a carousel are created first, then referenced by their ID.

```python
from pystagram.components.containers import CarouselContainer, ImageContainer, VideoContainer

items = [
    ImageContainer("https://www.example.com/image.jpg", is_carousel_item=True),
    VideoContainer("https://www.example.com/video.mp4"),
]
children = [client.user.media.create(item).data["id"] for item in items]
for child in children:
    client.container.wait_until_ready(child)

carousel_id = client.user.media.create(CarouselContainer(children, caption="your caption")).data["id"]
client.container.wait_until_ready(carousel_id)
client.user.media_publish.create(container_id=carousel_id)
```

#### Publishing a local video

Not available with Instagram Login, which only accepts the URL of a video: `ReelContainer(video_url="https://www.example.com/video.mp4")`.

```python
from pystagram.components.containers import ReelContainer

container_id = client.user.media.create(ReelContainer(resumable=True, caption="your caption")).data["id"]
client.container.upload(container_id, "video.mp4")  # use resume_upload to continue after a network failure
client.container.wait_until_ready(container_id)
client.user.media_publish.create(container_id=container_id)
```

#### Getting insights

```python
from pystagram.components.metric_type import MetricType
from pystagram.components.metrics import InsightMetrics, ReelMetrics
from pystagram.components.periods import Periods

client.media.insights.get("<MEDIA_ID>", [ReelMetrics.VIEWS, ReelMetrics.REACH])
client.user.insights.get([InsightMetrics.VIEWS], Periods.DAY, metric_type=MetricType.TOTAL_VALUE)
```

### Errors

Every error extends `PystagramApiError`, from `pystagram.helpers.errors`:

| Error | Cause |
|---|---|
| `PystagramAuthenticationRequiredError` | The client has no access token yet, no request was sent |
| `PystagramOAuthError` | The access token is invalid or expired |
| `PystagramPermissionError` | A permission is missing |
| `PystagramRateLimitError` | Too many calls |
| `PystagramPublishingError` | A media could not be created or published |
| `PystagramApiRequestError` | Any other error returned by the API, and base class of the four errors above |
| `PystagramApiTimeoutError` | No answer in time |
| `PystagramApiNotSupportedError` | The operation does not exist in the API |
| `PystagramLoginNotSupportedError` | The operation is not available with Instagram Login (extends the error above) |

Errors returned by the API hold their `code`, `error_subcode`, `message` and `fbtrace_id`.

### Paginated endpoints

The API features paginated endpoints, which means that the response of a request can be split into multiple pages. The pystagram library handles this by decorating the endpoints' methods with a custom decorator `@cursor_paginated`. When called, the decorated method will iterate over all the pages until there are no more pages to fetch or the maximum number of pages is reached.
By default, the maximum number of pages is set to **None** (ie. no limit), but it can be changed by setting the attribute **MAX_PAGES** of the class to a different integer value.

```python
# Set the maximum number of pages to fetch from the API
client.MAX_PAGES = 5

# Request a cursor paginated endpoint
response = client.user.media.get()
```

## Contributors

[![Contributors](https://contrib.rocks/image?repo=MatthieuThib/pystagram)](https://github.com/MatthieuThib/pystagram/graphs/contributors)
