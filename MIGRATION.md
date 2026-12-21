# Migrating from 1.x to 2.0

Pystagram 2.0 targets version `v27.0` of the Graph API, instead of `v18.0` which expired on January 26, 2026.

## One client, several logins

`PystagramClient` replaces `PystagramGraphApi`, and takes the login to use as a `flow`: `FacebookLoginFlow`, `UnifiedLoginFlow`, `InstagramLoginFlow`, or `AccessTokenFlow` when you already have an access token.

```python
# 1.x
graph_api = PystagramGraphApi(app_id, app_secret, access_token)
# 2.0
client = PystagramClient(flow=FacebookLoginFlow(app_id, app_secret), access_token=access_token)
```

The endpoints are the same. `PystagramGraphApi` still works with the arguments of 1.x, but emits a `DeprecationWarning`. `PystagramGraphApi.oauth` has no equivalent on `PystagramClient`: `client.authenticate` directly returns a long-lived token.

## Basic Display API

Meta shut down the Instagram Basic Display API on December 4, 2024. `PystagramBasicDisplayApi` has been removed. Use `InstagramLoginFlow`, which does not need a Facebook Page. It only works with professional accounts (Business or Creator): Meta offers no replacement for personal accounts.

| 1.x | 2.0 |
|---|---|
| `PystagramBasicDisplayApi(app_id, app_secret)` | `PystagramClient(flow=InstagramLoginFlow(app_id, app_secret))`, with the *Instagram* app ID and secret |
| `oauth.authorize.get(...)` | `flow.authorization_url(...)`, which returns the URL |
| `oauth.access_token.create(...)`, then `access_token.get(...)` | `authenticate(...)`, which returns a long-lived token |
| `refresh_access_token.get(...)` | `refresh_token()` |
| `user.user_media.get(...)` | `user.media.get(...)` |
| `Scopes.USER_PROFILE`, `Scopes.USER_MEDIA` | `Scopes.INSTAGRAM_BUSINESS_BASIC` |

## Client

- POST parameters are sent in the body of the request instead of the URL.
- Requests time out after 30 seconds by default, see the `timeout` argument of `PystagramClient`.
- `user_id` is looked up once, then cached. It can be given to `PystagramClient`. An error is raised when no account is found, instead of returning an empty string.
- Requests without access token raise `PystagramAuthenticationRequiredError` before being sent.
- Paginated endpoints stop on the last page instead of requesting an additional empty one.

## Errors

`PystagramOAuthError` was raised for every error returned by the API. It is now limited to access token errors. **Catch `PystagramApiRequestError` to handle any API error**, or one of its subclasses: `PystagramPermissionError`, `PystagramRateLimitError`, `PystagramPublishingError`.

## Containers

| 1.x | 2.0 |
|---|---|
| `CarouselContainer(children=[ImageContainer(...)])` | `CarouselContainer(children=["<CONTAINER_ID>"])`, after creating each item |
| `VideoContainer(...)` to publish a video | `ReelContainer(...)`; `VideoContainer` is limited to the videos of a carousel |
| `VideoContainer(is_carousel_item=..., caption=..., collaborators=..., location_id=...)` | Removed, set the caption, collaborators and location on the carousel |
| `StoryContainer(reel_url=...)` | `StoryContainer(video_url=...)` |
| `MediaType.REEL` | `MediaType.REELS` |
| `MediaType.IMAGE` | Removed, images have no media type |

## Endpoints

- `media.delete(media_id)` now deletes the media. It used to raise `PystagramApiNotSupportedError`.
- `media.insights.get` requires `metrics`, and accepts `MediaMetrics`, `ReelMetrics` and `StoryMetrics`.
- `user.mentioned_media.get` and `user.mentioned_comment.get` lose their `after` argument, as they return a single object.
- `user.live_media.get` calls `/live_media` instead of `/live_videos`.
- The modules `mentionned_media` and `mentionned_comment` are renamed `mentioned_media` and `mentioned_comment`.
- `alternate_url` is removed from `pystagram.helpers.decorators`.

## Fields

| Enum | 1.x | 2.0 |
|---|---|---|
| `UserFields` | `BIO` | `BIOGRAPHY` |
| `UserFields` | `FOLLOWING_COUNT` | `FOLLOWS_COUNT` |
| `UserFields` | `BUSINESS_ACCOUNT`, `IS_PRIVATE`, `IS_VERIFIED` | Removed |
| `MediaFields` | `IG_ID` | Removed |

`media_url` can be missing from the response, for example when a video contains licensed audio.

## Metrics

| Enum | 1.x | 2.0 |
|---|---|---|
| `InsightMetrics` | `IMPRESSIONS` | `VIEWS` |
| `InsightMetrics` | `AUDIENCE_CITY`, `AUDIENCE_COUNTRY`, `AUDIENCE_GENDER_AGE` | `FOLLOWER_DEMOGRAPHICS` with a `breakdown` |
| `InsightMetrics` | `AUDIENCE_LOCALE` | Removed |
| `InsightMetrics` | `EMAIL_CONTACTS`, `GET_DIRECTIONS_CLICKS`, `PHONE_CALL_CLICKS`, `TEXT_MESSAGE_CLICKS` | `PROFILE_LINKS_TAPS` with `Breakdown.CONTACT_BUTTON_TYPE` |
| `AlbumMetrics` | Every metric | Removed, see `MediaMetrics` |
| `MediaMetrics` | `ENGAGEMENT` | `TOTAL_INTERACTIONS` |
| `MediaMetrics` | `VIDEO_VIEWS` | `VIEWS` |
| `ReelMetrics` | `PLAYS`, `CLIPS_REPLAYS_COUNT`, `IG_REELS_AGGREGATED_ALL_PLAYS_COUNT` | `VIEWS` |
| `StoryMetrics` | `IMPRESSIONS` | `VIEWS` |
| `StoryMetrics` | `EXITS`, `TAPS_FORWARD`, `TAPS_BACK` | `NAVIGATION` with `Breakdown.STORY_NAVIGATION_ACTION_TYPE` |

Most account metrics now require `metric_type=MetricType.TOTAL_VALUE` in `user.insights.get`.
