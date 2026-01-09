from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from measurement.views import SensorAPIView, MeasurementAPIView, SensorDetailAPIView


urlpatterns = [
    path('sensors/', SensorAPIView.as_view()),
    path('measurements/', MeasurementAPIView.as_view()),
    path('sensors/<int:pk>/', SensorDetailAPIView.as_view()),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)