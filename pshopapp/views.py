from django.shortcuts import render
from .models import Herosection,HomePageTwo,HomePageThree,HomePageFour,AboutPage,PlantShopPage
# Create your views here.
def HomePage (request):
    hero = Herosection.objects.all()
    homepage2 = HomePageTwo.objects.all()
    homepage3 = HomePageThree.objects.all()
    homepage4 = HomePageFour.objects.all()
    return render (request,'index.html')

def AboutPage(request):
    about = AboutPage.objects.all()
    return render(request, 'about.html')

def PlantShopPage(request):
    plant = PlantShopPage.objects.all()
    return render(request, 'plant_shop.html')