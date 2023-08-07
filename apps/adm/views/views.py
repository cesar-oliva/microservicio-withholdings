from django.http.response import JsonResponse
from django.shortcuts import render, redirect
from adm.models.retention import Retention
from adm.models.report import Report
from datetime import datetime, date

# Create your views here.
def home(request):
    return render(request, 'adm/index.html')

def list_retentions(_request):
    retentions = list(Retention.objects.values())
    data = {'retentions': retentions}
    return JsonResponse(data)

def retention_generate(request):
    next = Retention.objects.all().last()
    context = {
        'number': next.number+1,
        'date': date.today(),
    }
    print(str(date.today()))
    return render(request, 'retention/generate.html',context)

def retention_details(request):
    retention = Retention.objects.all()
    return render(request, 'retention/details.html',{"retention":retention})

def retention_register(request):
    date =  request.POST['txtDate']
    number = request.POST['txtNumber']
    company = request.POST['txtCompany']
    tax = request.POST['txtTax']
    receip = request.POST['txtReceip']
    amount = request.POST['txtAmount']
    total = request.POST['txtTotal']

    retention =  Retention.objects.create(
		date=date, number=number,company=company, tax=tax,receip=receip, amount=amount,total=total)
    return redirect('/')
