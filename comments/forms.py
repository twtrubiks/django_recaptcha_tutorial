from django_recaptcha.fields import ReCaptchaField
from django_recaptcha.widgets import ReCaptchaV2Checkbox, ReCaptchaV3
from django import forms
from turnstile.fields import TurnstileField

from .models import Comment


class CommentForm(forms.ModelForm):
    name = forms.CharField(required=True, max_length=20)
    text = forms.CharField(required=True, max_length=200)

    # captcha = ReCaptchaField()

    # captcha = ReCaptchaField(
    #     widget=ReCaptchaV2Checkbox(
    #         attrs={
    #             # 'data-theme': 'dark',
    #             "data-size": "compact",
    #         }
    #     )
    # )

    captcha = ReCaptchaField(
        widget=ReCaptchaV3(required_score=0.85)
    )

    class Meta:
        model = Comment
        fields = ("name", "text", "captcha")


class TurnstileCommentForm(CommentForm):
    # 欄位和 CommentForm 相同，只把 captcha 換成 Cloudflare Turnstile
    captcha = TurnstileField(label="")
