import os
from .settings import *

DEBUG = False

SECRET_KEY = os.environ['DJANGO_SECRET_KEY']

ALLOWED_HOSTS = ['camidevs.ivantech.dev']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'camidevs',
    }
}

CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379',
    }
}

SESSION_ENGINE = 'django.contrib.sessions.backends.cached_db'

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.smtp.EmailBackend',
        'OPTIONS': {
            'host': os.environ['DJANGO_SMTP_HOST'],
            'use_tls': True,
            'username': os.environ['DJANGO_SMTP_USER'],
            'password': os.environ['DJANGO_SMTP_PASSWORD'],
            'timeout': 10,
        },
    },
}

STATIC_ROOT = '/var/www/camidevs/static'
MEDIA_ROOT = '/var/www/camidevs/media'

SIMPLE_JWT = {
    'SIGNING_KEY': os.environ['DJANGO_JWT_SIGNING_KEY'],
}

REST_FRAMEWORK = {
    **REST_FRAMEWORK,
    'DEFAULT_RENDERER_CLASSES': ['rest_framework.renderers.JSONRenderer'],
}

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'WARNING',
    },
}