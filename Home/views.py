from django.shortcuts import render,HttpResponse
from Home.models import IceCream
from django.contrib import messages

# Create your views here.
def index(request):
    #context = {
    #    'variable': 'Home Page',}
    return render(request, 'index.html')
    #return HttpResponse("This is home page.")

def about(request):
    return render(request, 'about.html')
    #return HttpResponse("This is About page.")

def services(request):
    return render(request, 'services.html')
    #return HttpResponse("This is Services page.")

def contact(request):
    return render(request, 'contact.html')
    #return HttpResponse("This is contact page.")

def icecream(request):
    if request.method == 'POST':
        # Process form data if needed
        flavor = request.POST.get('flavor') 
        quantity = request.POST.get('quantity')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        if flavor and quantity:  # Only save if essential fields are present
            icecream = IceCream(
                flavor=flavor,
                quantity=quantity,
                email=email,
                phone=phone,
                address=address
            )
            icecream.save()
            messages.success(request, "Your Order has been placed.")
        else:
            messages.info(request, "To place your order!! Please enter flavor and quantity :)")
    return render(request, 'icecream.html')
    #return HttpResponse("This is IceCream page.")
