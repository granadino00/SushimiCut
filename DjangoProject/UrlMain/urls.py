from django.contrib import admin
from django.urls import path
from .views import ShortcutView, get_url, SignUpView

urlpatterns = [
    path('newurlpage/<path:skey>/', ShortcutView.as_view(), name='shortcut-detail'),
    path('accounts/signup/', SignUpView.as_view(), name='signup'),
    path('<path:skey>', get_url),
]
