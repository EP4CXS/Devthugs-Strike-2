from django.contrib import admin
from django.urls import include, path, re_path

from .views import frontend_asset_redirect, frontend_view


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/game/", include("apps.game.urls")),
    path("api/users/", include("apps.users.urls")),
    re_path(r"^(?P<asset_path>.+\.(?:png|jpg|jpeg|webp|svg|gif|ico))$", frontend_asset_redirect),
    re_path(r"^(?!api/|admin/|static/).*$", frontend_view),
]
