from django.shortcuts import render
from .models import Listing

def home(request):
    listings = Listing.objects.all()
    return render(request, 'listings/home.html', {'listings': listings})
