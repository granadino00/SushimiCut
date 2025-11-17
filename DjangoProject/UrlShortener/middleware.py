# myapp/middleware.py
from django.shortcuts import redirect
from django.urls import reverse

class RedirectAuthenticatedUserMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Si el usuario está logueado y pide "/"
        if request.user.is_authenticated and request.path == "/":
            return redirect(reverse("url-list"))

        return self.get_response(request)
