from django.views.generic import ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import UpdateView
from UrlMain.models import Url
from UrlShortener.views import CreateShortUrlView
from django.shortcuts import redirect
from django.urls import reverse
from .forms import DashUrlForm, UrlUpdateForm
from UrlShortener.settings import URL

class MemberUrlListView(ListView, LoginRequiredMixin):
    template_name = "../templates/dash_list.html"
    model = Url
    paginate_by = 10

    def get_queryset(self):
        return Url.objects.filter(user=self.request.user)

class MemberUrlCreateView(CreateShortUrlView, LoginRequiredMixin):
    form_class = DashUrlForm
    def form_valid(self, form):
        self.object = form.save(user = self.request.user)
        return redirect(
            reverse('url-list')
        )

class MemberUrlUpdateView(UpdateView, LoginRequiredMixin):
    model = Url
    form_class = UrlUpdateForm
    success_url = '/dash/urllist/'
    template_name = '../templates/url_update.html'

    def form_valid(self, form):
        obj = form.save(commit=False)
        obj.full_cul_url = f"{URL}{obj.surlkey}"
        obj.save()
        return super().form_valid(form)
