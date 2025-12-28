"""
ASGI config for MEHEDI_AL_RAHMAN_REG_WADP_L4_001126_JobPortal project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MEHEDI_AL_RAHMAN_REG_WADP_L4_001126_JobPortal.settings')

application = get_asgi_application()
