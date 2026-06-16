from django.shortcuts import render
from django.http import HttpResponse, Http404
from .models import item 

def hello_view(request):
    return render(request,'hello.html')

def about_view(request):
    return render(request,'about.html')

def  item_detail_view(request, item_id):
     try:
         value = item.objects.get(id= item_id)
         return HttpResponse(f"name: {value.name}, description: {value.description}")
     except item.DoesNotExist:
         return HttpResponse("person not found", status = 404)
