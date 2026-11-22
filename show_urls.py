
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "studybud.settings")
django.setup()

from django.urls import get_resolver

def show_urls(patterns, prefix=""):
    for pattern in patterns:
        route = prefix + str(pattern.pattern)

        if hasattr(pattern, "url_patterns"):
            show_urls(pattern.url_patterns, route)
        else:
            callback = pattern.callback

            if hasattr(callback, "actions"):
                methods = list(callback.actions.keys())
            elif hasattr(callback, "cls"):
                methods = getattr(callback.cls, "http_method_names", [])
            else:
                methods = []

            print(f"{route} --> {methods}")

show_urls(get_resolver().url_patterns)
