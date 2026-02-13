from django.shortcuts import redirect
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from functools import wraps

def seller_required(view_func):
    @wraps(view_func)
    @login_required
    def _wrapped_view(request, *args, **kwargs):

        if request.user.role != "SELLER":
            return HttpResponseForbidden("You are not allowed to access this page")

        return view_func(request, *args, **kwargs)

    return _wrapped_view
