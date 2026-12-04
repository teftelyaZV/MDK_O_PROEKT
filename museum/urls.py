"""
URL configuration for museum project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .views import (
    HomeView,
    ExhibitListView,
    ExhibitDetailView,
    ExhibitionListView,
    TourCreateView,
)

app_name = 'gallery'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view(), name='index'),
    path('exhibits/', ExhibitListView.as_view(), name='exhibit_list'),
    path('exhibits/<int:pk>/', ExhibitDetailView.as_view(), name='exhibit_detail'),
    path('exhibitions/', ExhibitionListView.as_view(), name='exhibition_list'),
    path('tours/create/', TourCreateView.as_view(), name='tour_create'),
]
