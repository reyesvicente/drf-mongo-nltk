from django.urls import path
from .views import ExtractedDataView

urlpatterns = [
    path('upload/', ExtractedDataView.as_view(), name='file-upload'),
]