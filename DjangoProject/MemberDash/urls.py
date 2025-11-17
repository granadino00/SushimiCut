from django.contrib import admin
from django.urls import path
from .views import MemberUrlListView, MemberUrlCreateView, MemberUrlUpdateView

urlpatterns = [
    path('urllist/', MemberUrlListView.as_view(), name='url-list'),
    path('shortcutcreate/', MemberUrlCreateView.as_view(), name='url-shortcut-create'),
    path('shortcutupdate/<pk>/', MemberUrlUpdateView.as_view(), name='url-shortcut-update'),
]