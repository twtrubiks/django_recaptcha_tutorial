# django-recaptcha-turnstile-tutorial 📝

今天要教大家使用 [Django](https://github.com/django/django) 結合驗證碼，這邊有兩種範例 :smile:

| 範例 | 使用者會看到 | key | 頁面 |
| --- | --- | --- | --- |
| [Google reCAPTCHA v3](#google-recaptcha) | 只有右下角標章 | 要先申請 | `/comments/` |
| [Cloudflare Turnstile](#cloudflare-turnstile) | 一個小方塊，有時要勾選 | 有測試 key，可直接執行 | `/comments/turnstile/` |

* [Youtube Tutorial](https://youtu.be/nxPY0F59sjM) ( 影片只有介紹 Google reCAPTCHA )

建議對 [Django](https://github.com/django/django) 不熟悉的朋友，可以先觀看我之前寫的文章（ 進入 [Django](https://github.com/django/django)  的世界）

* [Django 基本教學 - 從無到有 Django-Beginners-Guide](https://github.com/twtrubiks/django-tutorial)

* [使用 Django 實現一個可以使用社交平台登入並且註冊的網站](https://github.com/twtrubiks/django_social_login_tutorial)

* [使用 Django 建立一個簡易版購物網站](https://github.com/twtrubiks/django-shop-tutorial)

## 前言

相信大家一定有常常輸入驗證碼的經驗，為什麼要用驗證碼呢 :question: 這樣做不是對使用者而言非常麻煩，

使用者登入一次就要輸入一次驗證碼，回覆一篇文章也要驗證碼，使用者一定覺得麻煩死了 :angry:

不過，我們換個角度思考，其實這是在保護網站避免表單被惡意攻擊，或是被爬蟲機器人瘋狂撈資料等等......

目前最常用的，就是 google 的驗證碼，所以，今天我要教大家如何透過 [Django](https://github.com/django/django) 使用 Google's reCAPTCHA :grinning:

另外也會介紹 Cloudflare Turnstile，大家可以選擇適合自己的。

## 執行專案

兩種範例共用同一個留言板，先安裝套件、建立存留言的資料表，再啟動 server

```cmd
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

* Google reCAPTCHA：[http://127.0.0.1:8000/comments/](http://127.0.0.1:8000/comments/) ( 要先設定 key )
* Cloudflare Turnstile：[http://127.0.0.1:8000/comments/turnstile/](http://127.0.0.1:8000/comments/turnstile/)

## Google reCAPTCHA

透過 [django-recaptcha](https://github.com/django-recaptcha/django-recaptcha) 完成 [Google's reCAPTCHA](https://developers.google.com/recaptcha/)，

安裝，請在 cmd ( 命令提示字元 ) 輸入以下指令，

```python
pip install django-recaptcha
```

接著請將 django_recaptcha 加入 [settings.py](https://github.com/twtrubiks/django_recaptcha_tutorial/blob/master/django_recaptcha_tutorial/settings.py) 裡的 INSTALLED_APPS

```python
INSTALLED_APPS = [
    ......
    'django_recaptcha',
]
```

到這邊我們先停下來，先去 reCAPTCHA admin [https://www.google.com/recaptcha/admin](https://www.google.com/recaptcha/admin) 註冊

Google 已將 reCAPTCHA Classic [遷移到 Google Cloud](https://docs.cloud.google.com/recaptcha/docs/migration-overview)，申請 key 的畫面可能和下圖不同, 這邊建議選 v3

![](https://cdn.imgpile.com/f/k0sys1k_wm.webp)

本地測試，Domains 打 127.0.0.1 即可，

接下來，請將你的 key 設定到 [settings.py](https://github.com/twtrubiks/django_recaptcha_tutorial/blob/master/django_recaptcha_tutorial/settings.py)

```python
RECAPTCHA_PUBLIC_KEY = 'Your Captcha_Public_Key'
RECAPTCHA_PRIVATE_KEY = 'Your Captcha_Private_Key'
```

使用的方法也很簡單，直接在 [forms.py](https://github.com/twtrubiks/django_recaptcha_tutorial/blob/master/comments/forms.py) 裡面加上 `ReCaptchaField` field  即可

```python
......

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

......
```

(這邊我把各種 reCAPTCHA 類型 的都註解起來, 大家可以自行嘗試, 要注意版本)

前端 render 的部份也很簡單，底下有加上 bootstrap ( 使用 [django-bootstrap5](https://github.com/zostera/django-bootstrap5) )

```python
<form method="post">
        {% csrf_token %}
        {% bootstrap_form form %}
        {% if form.captcha.is_hidden %}
            {% for error in form.captcha.errors %}
                <div class="alert alert-danger" role="alert">{{ error }}</div>
            {% endfor %}
        {% endif %}
        <button type="submit" class="btn btn-success">
            <i class="fa fa-check" aria-hidden="true"></i>POST
        </button>
</form>
```

### 執行畫面

直接瀏覽 [http://127.0.0.1:8000/comments/](http://127.0.0.1:8000/comments/)

### reCAPTCHA v3 是隱藏的

本範例預設使用 v3，畫面上**不會**出現勾選框或圖片題，只有右下角會有一個 reCAPTCHA 標章，

所以看不到驗證碼是正常的，不是沒有生效 :smile:

v3 會在背景幫使用者打分數 ( 0.0 ~ 1.0，越高越像真人 )，分數低於 `required_score` 就會被擋下來。

對使用者來說，也不用點擊額外的按鈕(操作)，是不是超級貼心 :laughing:

想確認有沒有生效，可以把 [forms.py](https://github.com/twtrubiks/django_recaptcha_tutorial/blob/master/comments/forms.py) 裡的 `required_score` 暫時改成 `1.1` ( 超過滿分，一定不會過 )，

送出後畫面會顯示 `Error verifying reCAPTCHA, please try again.`，

終端機也會印出實際的分數 ( 測試完記得改回來 )

```text
ReCAPTCHA validation failed due to its score of 0.9 being lower than the required amount.
```

![](https://cdn.imgpile.com/f/z0TJrgc_wm.webp)

如果想要看得到的勾選框，請改用 `ReCaptchaV2Checkbox`，並且另外申請 v2 的 key ( v2 和 v3 的 key 不能共用 )，

## Cloudflare Turnstile

除了 Google reCAPTCHA，也可以使用 [Cloudflare Turnstile](https://developers.cloudflare.com/turnstile/)，

免費版不限制驗證次數，而且不會出現圖片題，頂多請使用者勾選一下 :thumbsup:

這邊使用 [django-turnstile](https://github.com/zmh-program/django-turnstile)

```cmd
pip install django-turnstile
```

將 turnstile 加入 [settings.py](https://github.com/twtrubiks/django_recaptcha_tutorial/blob/master/django_recaptcha_tutorial/settings.py) 裡的 INSTALLED_APPS，並設定 key

```python
INSTALLED_APPS = [
    ......
    'turnstile',
]

TURNSTILE_SITEKEY = '1x00000000000000000000AA'
TURNSTILE_SECRET = '1x0000000000000000000000000000000AA'
```

上面是 Cloudflare 官方提供的[測試 key](https://developers.cloudflare.com/turnstile/troubleshooting/testing/)，不用註冊就可以直接執行，

畫面上會有一行紅字 `For testing only` ( 中文是 `僅用於測試` )，這是正常的，換成自己的 key 就會消失。

![](https://cdn.imgpile.com/f/ODJOk7k_wm.webp)

注意 :exclamation: 測試 key **一定會通過**，沒有任何防護效果，正式環境請到 [Cloudflare Dashboard](https://dash.cloudflare.com/?to=/:account/turnstile) 申請自己的 key，

如果沒有設定這兩個 key，django-turnstile 也會直接使用測試 key，不會有錯誤訊息。

接著在 [forms.py](https://github.com/twtrubiks/django_recaptcha_tutorial/blob/master/comments/forms.py) 裡面使用 `TurnstileField` 即可

```python
from turnstile.fields import TurnstileField

class TurnstileCommentForm(CommentForm):
    captcha = TurnstileField(label="")
```

直接瀏覽 [http://127.0.0.1:8000/comments/turnstile/](http://127.0.0.1:8000/comments/turnstile/)

想看驗證失敗的樣子，可以把 `TURNSTILE_SECRET` 暫時改成 `2x0000000000000000000000000000000AA` ( 一定會失敗 )，

送出後畫面會顯示 `Turnstile could not be verified.`

## 後記

整體操作完，相信大家應該覺得不難，蠻好上手的，透過 Google's reCAPTCHA 或 Cloudflare Turnstile，

我們可以解決像是前面所說的各種攻擊，也可以用來減輕表單頁面上的暴力攻擊 :stuck_out_tongue_closed_eyes:

## 執行環境

* Python 3.13
* Django 5.2 LTS

## Reference

* [Django](https://www.djangoproject.com/)
* [django-recaptcha](https://github.com/django-recaptcha/django-recaptcha)
* [google-recaptcha](https://www.google.com/recaptcha/intro/android.html)
* [Cloudflare Turnstile](https://developers.cloudflare.com/turnstile/)
* [django-turnstile](https://github.com/zmh-program/django-turnstile)

## License

MIT licens
