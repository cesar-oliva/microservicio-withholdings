from django.http import JsonResponse # type: ignore
from django.core import serializers # type: ignore
from adm.controller.company_controller import *
from django.contrib.auth.decorators import login_required # type: ignore
from django_serverside_datatable.views import ServerSideDatatableView # type: ignore
from rest_framework.views import APIView # type: ignore
from rest_framework.permissions import AllowAny # type: ignore

# Create your views here.
@login_required
def list_companies(_request):
    companies = list(Company.objects.values())
    data = {'companies': companies}
    return JsonResponse(data)


@login_required
def company_details(request):
    try:
        companies = Company.objects.filter(status = True)
        towns = Town.objects.all();
        states = State.objects.all();
        cities = City.objects.all();
        if companies[0].date_updated.month == datetime.now().month:
            return render(request, 'company/company_details.html',context ={'companies':companies,'date': date.today(),'towns':towns,'cities':cities,'states':states}) 
        else:
            messages.error(request,'Debe actualizar las alicuotas para el mes: %s' % str(datetime.now().month))
            return render(request, 'company/company_details.html',context ={'companies':companies,'date': date.today(),'towns':towns,'cities':cities,'states':states})
    except Exception as e:
        messages.error(request,'Ha ocurrido un error en detalle %s' % e)
        return redirect('company_details')

@login_required               
def company_update(request, cuit):
    try:
        if request.method == "POST":    

            street = request.POST.get('street')
            number = request.POST.get('number')
            town = request.POST.get('town')

            company = Company.objects.get(cuit=cuit)
            company.street = street
            company.number = number
            company.town = town
            company.save()

            messages.success(request,'Se ha actualizado con exito el compania %s' % cuit)
            return redirect('company_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('company_details')

@login_required
def company_add(request):
    try:
        if request.method == "POST":    
            cuit =  request.POST.get('cuit')
            name =  request.POST.get('company')
            street = request.POST.get('street')
            number = request.POST.get('number')
            town = request.POST.get('town')
            
            value = file_find(request,cuit, name)

            company = Company.objects.create(
                cuit = cuit,
                name = value['name'],
                street = street,
                number = number,
                town = town,
                condition = value['condition'],
                tax = value['tax'],
                status = True,
                date_updated = timezone.now())
            company.save() 
        messages.success(request,'Se ha creado con exito el compania %s' % cuit)
        return redirect('company_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('company_details')

@login_required
def company_delete(request, cuit):
        try:
            company= Company.objects.get(cuit= cuit)
            company.status = False
            company.save()
            messages.error(request,'Se ha eliminado con exito la empresa %s' % cuit)
            return redirect('company_details')
        except Exception as e:
            messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('comapny_details') 


@login_required
def company_upload_file(request):
    return file_upload(request)

@login_required               
def company_find_file(request):
    return file_find(request)

                





