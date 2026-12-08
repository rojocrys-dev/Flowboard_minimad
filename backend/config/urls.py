from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from tasks.views import ColumnViewSet, TaskViewSet, csrf_token, current_user, login_view, logout_view, register_view

router = DefaultRouter()
router.register("columns", ColumnViewSet)
router.register("tasks", TaskViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/csrf/", csrf_token),
    path("api/auth/login/", login_view),
    path("api/auth/register/", register_view),
    path("api/auth/me/", current_user),
    path("api/auth/logout/", logout_view),
    path("api/", include(router.urls)),
]
