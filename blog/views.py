from django.http import HttpResponse
from django.shortcuts import render

from .forms import EmailForm,ContactForm
from .models import Product


# Create your views here.
def index(request):
    products = Product.objects.all()
    caro = products.filter(joylash = "caro")
    feat = products.filter(joylash = "feat")
    lat = products.filter(joylash = "lat")




    if request.method == "POST":
        form = EmailForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("email qabul qilindi")
        else:
            return HttpResponse("email qabul qilinmadi")




    context = {
        'caro': caro,
        'feat': feat,
        'lat': lat,

    }
    return render(request, 'index.html', context=context)

# method -- POST,GET,PUT,DELETE
# Post -- Yaratish
# Get -- olish
# Put -- tahrirlash
# delete  -- ochirish


def garaj(request,id):
    product=Product.objects.get(id=id)
    return render(request,'garaj.html',context={'object':product})
def level(request,id):
    product=Product.objects.get(id=id)
    return render(request,'level.html',context={'lats':product})
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("contact qabul qilindi")
        else :
            return HttpResponse("contact qabul qilinmadi")

    return render(request,'contact.html',context={})