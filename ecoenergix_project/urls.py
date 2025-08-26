from django.contrib import admin
from django.urls import path

# Personalización del admin
admin.site.site_header = "Ecoenergix"
admin.site.site_title = "Ecoenergix"
admin.site.index_title = "Panel de administración"

urlpatterns = [
    path('admin/', admin.site.urls),
]
