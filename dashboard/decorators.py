from django.http import HttpResponse
from django.shortcuts import redirect


def auth_users(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('dashboard-index')
        else:
            return view_func(request, *args, **kwargs)
    return wrapper



def allowed_users(allowed_roles=[]):
    def decorators(view_func):
        def wrapper(request, *args, **kwargs):
            if request.user.groups.exists():
                groups = request.user.groups.values_list('name', flat=True)
                if any(group in allowed_roles for group in groups):
                    return view_func(request, *args, **kwargs)
            return HttpResponse('You are not authorized to view this page')
        return wrapper
    return decorators
