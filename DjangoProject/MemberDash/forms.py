from UrlMain.forms import UrlForm
import shortuuid
from UrlShortener.settings import URL
from django import forms
from UrlMain.models import Url

class DashUrlForm(UrlForm):
        def save(self, commit=True, user=None):
            instance = super().save(commit=False)

            if commit:
                url_val = self.cleaned_data['url']
                skey = shortuuid.ShortUUID().random(length=6)

                instance.url = url_val
                instance.surlkey = skey
                instance.user = user
                instance.full_cul_url = URL + skey

                instance.save()

            return instance


class UrlUpdateForm(forms.ModelForm):
    class Meta:
        model = Url
        fields = ['url', 'surlkey']
        labels = {
            'url': '',
        }
        widgets = {
            'url': forms.URLInput(attrs={
                'class': 'form-control input',
            }),
            'surlkey': forms.TextInput(attrs={
                'class': 'form-control input',
            }),
        }