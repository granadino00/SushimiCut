from django.shortcuts import redirect
from django.views.generic import CreateView
from django.urls import reverse
from UrlMain.models import Url
from UrlMain.forms import UrlForm

class CreateShortUrlView(CreateView):
    template_name = "../templates/index.html"
    model = Url
    form_class = UrlForm

    def form_valid(self, form):
        self.object = form.save()
        key = self.object.surlkey
        return redirect(
            reverse('shortcut-detail', kwargs={'skey': key})
        )

        # response = super().form_valid(form)
        # self.object = form.save()
        # if self.object:
        #     url = self.object.url
        #
        #     url_bytes = url.encode('ascii')
        #     base64_bytes = base64.b64encode(url_bytes)
        #     skey = base64_bytes.decode('ascii')
        #
        #     Url.objects.create(url=url, surlkey=skey, user=None)
        # return response
