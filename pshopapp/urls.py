from django.urls import path
from .views import HomePage,AboutPage,PlantShopPage
urlpatterns = [
   path('', HomePage, name="HomePage"),
   path('about/', AboutPage, name="AboutPage"),
   path('plant/', PlantShopPage, name="PlantShopPage"),
]