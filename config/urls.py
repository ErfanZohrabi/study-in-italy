from django.contrib import admin
from django.urls import path, include
from django.conf.urls.i18n import i18n_patterns

from app import views as app_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('i18n/', include('django.conf.urls.i18n')),
]

urlpatterns += i18n_patterns(
    path('', include('app.urls')),
    prefix_default_language=False,
)

handler404 = app_views.custom_404
