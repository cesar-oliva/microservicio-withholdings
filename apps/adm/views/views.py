from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'adm/index.html')

def retention_generate(request):
    return render(request, 'retention/generate.html')

def retention_details(request):
    return render(request, 'retention/details.html')