import instaloader
from urllib.parse import urlparse

L = instaloader.Instaloader()

def get_instagram_profile(instagram_url):
    username = urlparse(instagram_url).path.strip("/")
    print("Username extracted:", username)

    profile = instaloader.Profile.from_username(
        L.context,
        username
    )

    return {
        "username": profile.username,
        "full_name": profile.full_name,
        "biography": profile.biography,
        "followers": profile.followers,
        "following": profile.followees,
        "posts": profile.mediacount,
        "private": profile.is_private,
        "external_url": profile.external_url,
        "profile_picture": str(profile.profile_pic_url)
    }