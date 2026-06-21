from django.db import models
import uuid
from ckeditor.fields import RichTextField
# Create your models here.
class Herosection(models.Model):
    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title = RichTextField()
    para = RichTextField()
    btn = RichTextField()

    def __str__(self):
      return self.title

class HomePageTwo(models.Model):
   id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
   title1 = RichTextField()
   para1 = RichTextField()
   title2 = RichTextField()
   para2 = RichTextField()
   img = models.ImageField(upload_to='homepagetwo/', null=True, blank=True )
   title3 = RichTextField()
   para3 = RichTextField()
   title4 = RichTextField()
   para4 = RichTextField()
   def __str__(self):
      return  self.homepage2
   
class HomePageThree(models.Model):
   id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
   img1 = models.ImageField(upload_to='homepagethree/', null=True,blank=True)
   title = RichTextField()
   para = RichTextField()
   img2 = models.ImageField(upload_to='homepagethree/', null=True,blank=True)
   img3 = models.ImageField(upload_to='homepagethree/', null=True,blank=True)
   img4 = models.ImageField(upload_to='homepagethree/', null=True,blank=True)
   img5 = models.ImageField(upload_to='homepagethree/', null=True,blank=True)
   def __str__(self):
      return self.homepage3
   
class HomePageFour(models.Model):
   id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
   img = models.ImageField(upload_to='homepagethree/', null=True,blank=True)
   title1 = RichTextField()
   para_one1 = RichTextField()
   para_one2 = RichTextField()
   para_one3 = RichTextField()
   para_one4 = RichTextField()
   title1 = RichTextField()
   para_two1 = RichTextField()
   para_two2 = RichTextField()
   para_two3 = RichTextField()
   para_two4 = RichTextField()
   title1 = RichTextField()
   para_three1 = RichTextField()
   para_three2 = RichTextField()
   para_three3 = RichTextField()
   para_three4 = RichTextField()
   btn = RichTextField()
   def __str__(self):
      return self.homepage4
   
class AboutPage(models.Model):
   id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
   para1 = RichTextField()
   btn1 = RichTextField()
   para2 = RichTextField()
   btn2 = RichTextField()
   para3 = RichTextField()
   btn3 = RichTextField()
   img = models.ImageField(upload_to='Aboutpage/', null=True,blank=True)
   def __str__(self):
      return self.aboutpage
   
class PlantShopPage(models.Model):
   id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
   title = RichTextField()
   img1 = models.ImageField(upload_to='Plantshoppage/', null=True,blank=True)
   img2 = models.ImageField(upload_to='Plantshoppage/', null=True,blank=True)
   img3 = models.ImageField(upload_to='Plantshoppage/', null=True,blank=True)
   img4 = models.ImageField(upload_to='Plantshoppage/', null=True,blank=True)
   img5 = models.ImageField(upload_to='Plantshoppage/', null=True,blank=True)
   img6 = models.ImageField(upload_to='Plantshoppage/', null=True,blank=True)
   img7 = models.ImageField(upload_to='Plantshoppage/', null=True,blank=True)
   def __str__(self):
      return self.plantshoppage
   