from django.http.response import JsonResponse
from django.shortcuts import render, redirect
from adm.models.retention import Retention
from adm.models.report import Report
from datetime import datetime, date

# Create your views here.
def home(request):
    return render(request, 'adm/index.html')

def reports_details(request):
    reports = Report.objects.all()
    next = Retention.objects.all().last()
    context = {
        'number': next.number+1,
        'date': date.today(),
        'reports':reports
    }
    return render(request, 'retention/details.html',context)

def retention_register(request):
    date =  request.POST['txtDate']
    number = request.POST['txtNumber']
    company = request.POST['txtCompany']
    tax = request.POST['txtTax']
    receip = request.POST['txtReceip']
    amount = request.POST['txtAmount']
    total = request.POST['txtTotal']

    retention =  Retention.objects.create(
		date=date, number=number, company=company, tax=tax, receip=receip, amount=amount, total=total)
    return redirect('retention/details.html')
