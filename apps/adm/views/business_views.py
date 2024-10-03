from datetime import date
from django.shortcuts import redirect, render # type: ignore
from django.contrib import messages # type: ignore
from django.http import JsonResponse # type: ignore
from django.core import serializers # type: ignore
from django.contrib.auth.decorators import login_required # type: ignore
from main.models.zipCode import ZipCode
from adm.models.business import Business
from rest_framework.views import APIView # type: ignore
from rest_framework.permissions import AllowAny # type: ignore

# Create your views here.
@login_required
def list_business(_request):
    business = list(Business.objects.values())
    data = {'business': business}
    return JsonResponse(data)


@login_required
def business_details(request):
    try:
        companies = Business.objects.filter(status = True)
        # if companies[0].date_updated.month == datetime.now().month:
        #     return render(request, 'business/business_details.html',context ={'companies':companies,'date': date.today()}) 
        # else:
        #     messages.error(request,'Debe actualizar las alicuotas para el mes: %s' % str(datetime.now().month))
        return render(request, 'business/business_details.html',context ={'companies':companies,'date': date.today()})
    except Exception as e:
        messages.error(request,'Ha ocurrido un error en detalle %s' % e)
        return redirect('business_details')

# @login_required               
# def business_update(request, cuit):
#     try:
#         if request.method == "POST":    

#             street = request.POST.get('street')
#             number = request.POST.get('number')
#             town = request.POST.get('town')

#             business = business.objects.get(cuit=cuit)
#             business.street = street
#             business.number = number
#             business.town = town
#             business.save()

#             messages.success(request,'Se ha actualizado con exito el compania %s' % cuit)
#             return redirect('business_details')
#     except Exception as e:
#         messages.error(request,'Ha ocurrido un error %s' % e)
#         return redirect('business_details')

# @login_required
# def business_add(request):
#     try:
#         if request.method == "POST":    
#             cuit =  request.POST.get('cuit')
#             name =  request.POST.get('business')
#             street = request.POST.get('street')
#             number = request.POST.get('number')
#             town = request.POST.get('town')
            
#             value = file_find(request,cuit, name)

#             business = Business.objects.create(
#                 cuit = cuit,
#                 name = value['name'],
#                 street = street,
#                 number = number,
#                 town = town,
#                 condition = value['condition'],
#                 tax = value['tax'],
#                 status = True,
#                 date_updated = timezone.now())
#             business.save() 
#         messages.success(request,'Se ha creado con exito el compania %s' % cuit)
#         return redirect('business_details')
#     except Exception as e:
#         messages.error(request,'Ha ocurrido un error %s' % e)
#         return redirect('business_details')

# @login_required
# def business_delete(request, cuit):
#         try:
#             business= business.objects.get(cuit= cuit)
#             business.status = False
#             business.save()
#             messages.error(request,'Se ha eliminado con exito la empresa %s' % cuit)
#             return redirect('business_details')
#         except Exception as e:
#             messages.error(request,'Ha ocurrido un error %s' % e)
#         return redirect('comapny_details') 


# @login_required
# def business_upload_file(request):
#     return file_upload(request)

# @login_required               
# def business_find_file(request):
#     return file_find(request)

                





