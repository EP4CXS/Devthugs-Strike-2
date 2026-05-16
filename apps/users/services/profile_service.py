from django.contrib.auth import get_user_model

from apps.users.models import PlayerProfile


def upsert_profile(display_name: str) -> PlayerProfile:
    User = get_user_model()
    username = display_name.lower().replace(" ", "_")
    user, _ = User.objects.get_or_create(username=username, defaults={"first_name": display_name})
    profile, _ = PlayerProfile.objects.update_or_create(user=user, defaults={"display_name": display_name})
    return profile
