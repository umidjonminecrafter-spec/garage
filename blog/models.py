from django.db import models

# Create your models here.
class Product(models.Model):
    nomi = models.CharField(max_length=30)
    text = models.TextField()
    img = models.ImageField(upload_to='images/')
    price = models.DecimalField(max_digits=10,decimal_places=2)
    img2 = models.ImageField(upload_to='images/', null=True, blank=True)
    joylash = models.CharField(max_length=120,choices =(('caro',"Carouselga"), ('feat',"Feature"),( 'lat',"Latest"),('max','maxim')))

    def __str__(self):
        return self.nomi

class Email(models.Model):
    email = models.EmailField()

    def __str__(self):
        return self.email
class Contact(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    subject = models.CharField(max_length=30)
    text = models.TextField()
    def __str__(self):
        return self.name
