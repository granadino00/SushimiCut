from django import forms
from .models import Url
import shortuuid

class UrlForm(forms.ModelForm):
        class Meta:
            model = Url
            fields = ['url']
            labels = {
                'url': '',
            }
            widgets = {
                'url': forms.URLInput(attrs={
                    'placeholder': 'https://  URL',
                    'class': 'form-control input',
                }),
            }

        def save(self, commit=True):
            instance = super().save(commit=False)

            if commit:
                url_val = self.cleaned_data['url']
                skey = shortuuid.ShortUUID().random(length=6)

                instance.url = url_val
                instance.surlkey = skey
                instance.user = None

                instance.save()

            return instance