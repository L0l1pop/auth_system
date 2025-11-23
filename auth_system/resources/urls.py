from django.urls import path
from resources.views import (
    DocumentListView, DocumentCreateView, DocumentDeleteView,
    ReportListView, ReportCreateView, AdminOnlyView
)

urlpatterns = [
    # Документы
    path('documents/', DocumentListView.as_view(), name='document-list'),
    path('documents/create/', DocumentCreateView.as_view(), name='document-create'),
    path('documents/<int:pk>/delete/', DocumentDeleteView.as_view(), name='document-delete'),
    
    # Отчеты
    path('reports/', ReportListView.as_view(), name='report-list'),
    path('reports/create/', ReportCreateView.as_view(), name='report-create'),
    
    # Только для админов
    path('admin-only/', AdminOnlyView.as_view(), name='admin-only'),
]
