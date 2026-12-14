from django.conf import settings


def app_commit(request):
    return {'app_commit': settings.APP_COMMIT}
