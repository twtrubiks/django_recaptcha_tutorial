from django.shortcuts import redirect, render

from .forms import CommentForm, TurnstileCommentForm
from .models import Comment


# Create your views here.


def comments(request):
    return comment_page(request, CommentForm, "comments")


def turnstile_comments(request):
    return comment_page(request, TurnstileCommentForm, "turnstile_comments")


def comment_page(request, form_class, url_name):
    comments_list = Comment.objects.order_by("-created")

    if request.method == "POST":
        form = form_class(request.POST)
        if form.is_valid():
            form.save()
            return redirect(url_name)
    else:
        form = form_class()

    return render(
        request, "Comments/comment.html", {"comments": comments_list, "form": form}
    )
