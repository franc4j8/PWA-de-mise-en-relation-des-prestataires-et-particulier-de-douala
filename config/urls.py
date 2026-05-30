from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from annuaire.views import manifest_view, service_worker_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('annuaire.urls')),
    path('reseau/', include('reseausocial.urls')),
    path('messagerie/', include('messagerie.urls')),
    
    # URL spécifiques pour la Progressive Web App (PWA)
    path('manifest.json', manifest_view, name='manifest'),
    path('service-worker.js', service_worker_view, name='service_worker'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
