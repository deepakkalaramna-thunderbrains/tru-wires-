"""
ASGI config for wireform project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

import utils.transport
import utils.session
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wireform.settings')

application = get_asgi_application()
