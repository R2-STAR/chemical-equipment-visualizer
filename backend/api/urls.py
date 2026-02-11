
from django.urls import path
from .views import UploadCSV, LatestSummary, History, GeneratePDF

urlpatterns = [
    path('upload/', UploadCSV.as_view(), name='upload'),
    path('latest/', LatestSummary.as_view(), name='latest'),
    path('history/', History.as_view(), name='history'),
    
    path('report/<int:pk>/', GeneratePDF.as_view(), name='generate_pdf'),
]