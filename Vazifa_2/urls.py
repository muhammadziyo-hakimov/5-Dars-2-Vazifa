from django.contrib import admin
from django.urls import path
from vazifa_2_app.views import vazifa2

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", vazifa2)
]
