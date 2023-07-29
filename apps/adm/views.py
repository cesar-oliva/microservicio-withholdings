from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
	return render(request,'adm/index.html')

def generate_retention(request):
	return render(request,'retention/generate.html')

def details_retention(request):
	return render(request,'retention/details.html')
