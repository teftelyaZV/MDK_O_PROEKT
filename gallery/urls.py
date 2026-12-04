from django.contrib import admin
from django.urls import path, include
from .views import (
    HomeView,
    ExhibitListView,
    ExhibitDetailView,
    ExhibitCreateView,
    ExhibitUpdateView,
    ExhibitDeleteView,
    ExhibitionListView,
    TourCreateView,
)

gallery_patterns = ([
    path('', HomeView.as_view(), name='index'),
    path('exhibits/', ExhibitListView.as_view(), name='exhibit_list'),
    path('exhibits/create/', ExhibitCreateView.as_view(), name='exhibit_create'),
    path('exhibits/<int:pk>/', ExhibitDetailView.as_view(), name='exhibit_detail'),
    path('exhibits/<int:pk>/edit/', ExhibitUpdateView.as_view(), name='exhibit_update'),
    path('exhibits/<int:pk>/delete/', ExhibitDeleteView.as_view(), name='exhibit_delete'),
    path('exhibitions/', ExhibitionListView.as_view(), name='exhibition_list'),
    path('tours/create/', TourCreateView.as_view(), name='tour_create'),
], 'gallery')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(gallery_patterns)),
]
