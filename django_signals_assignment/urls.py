from django.contrib import admin
from django.urls import path

from signals_app.views import test_signal

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test-signal/', test_signal),
]