from django.shortcuts import render, redirect

# Create your views here.
from django.views.generic import TemplateView, CreateView
from django.conf import settings
from .models import  Url
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy


class ShortcutView(TemplateView):
    template_name = "../templates/newurl.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['url'] = f"{settings.URL}{self.kwargs.get('skey')}"

        return context

def get_url(request, skey):
    try:
        url_obj = Url.objects.get(surlkey=skey)
        url_obj.count += 1
        url_obj.save()
        return redirect(url_obj.url)
    except Url.DoesNotExist:
        pass

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'






