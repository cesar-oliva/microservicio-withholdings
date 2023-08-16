from django.http.response import JsonResponse
from django.shortcuts import render, redirect
from adm.models.retention import Retention
from adm.models.company import Company
from adm.models.report import Report
from datetime import datetime, date

# Create your views here.
def home(request):
    return render(request, 'adm/index.html')

def retention_generate(request):
    reports = Report.objects.all()
    company= Company.objects.all()
    next = Retention.objects.all().last()
    context = {
        'number': next.number+1,
        'date': date.today(),
        'reports':reports,
        'company':company
    }
    return render(request, 'retention/generate.html',context)

def retention_details(request):
    retentions = Retention.objects.all()
    context = {
        'retentions': retentions
    }
    return render(request, 'retention/details.html',context)

def retention_add(request):
    if request.method == "POST":
        date =  request.POST.get('date')
        number = request.POST.get('number')
        cuit = Company.objects.get(cuit = request.POST.get('cuit'))
        tax = request.POST.get('tax')
        number_receipt = request.POST.get('receipt')
        amount = request.POST.get('amount')
        base_calculation = request.POST.get('base')
        total_tax = request.POST.get('total')

        retention =  Retention.objects.create(
           date=date, number=number, id_company=cuit, tax=tax, number_receipt=number_receipt, amount=amount,base_calculation=base_calculation , total_tax=total_tax)
        retention.save()
        return redirect('details')
    
    return redirect('home')


    