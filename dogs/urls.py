from django.urls import path
from . import views

urlpatterns = [

    path('', views.get_dogs, name='get_dogs'),

    path('<int:id>/',
         views.get_dog_by_id,
         name='get_dog_by_id'),

    path('breed/<str:breed>/',
         views.get_dogs_by_breed,
         name='get_dogs_by_breed'),

    path('search/<str:name>/',
         views.search_dogs,
         name='search_dogs'),

    path('high-energy/',
         views.high_energy_dogs,
         name='high_energy_dogs'),
]