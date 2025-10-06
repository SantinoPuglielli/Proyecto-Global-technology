from django.urls import path
from django.shortcuts import render
from django.db.utils import ProgrammingError, OperationalError

def home(request):
    featured = []
    try:
        from catalog.models import Product
        featured = Product.objects.filter(is_active=True).prefetch_related('images','category').order_by('-id')[:6]
    except (ProgrammingError, OperationalError, Exception):
        pass
    return render(request, 'core/home.html', {'featured': featured})

urlpatterns = [ path('', home, name='home') ]
