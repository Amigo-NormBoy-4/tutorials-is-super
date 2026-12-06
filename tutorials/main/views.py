from django.shortcuts import render
from .models import Tutorial

def base(request):
    return render(request, 'base.html')

def index(request):
    items = Tutorial.objects.all()
    return render(request, 'index.html', {"items": items})
def item_detail(request, pk):
    item = Tutorial.objects.get(id=pk)
    return render(request, 'item_detail.html', {'item': item})