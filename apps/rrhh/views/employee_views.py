from django.contrib.auth.decorators import login_required
from rrhh.models.employee import Employee
from django.shortcuts import redirect, render

# Create your views here.
@login_required
def employee_details(request):
    employee = Employee.objects.filter(status = True)
    print(employee)
    return render(request, 'employee/employee_details.html',context ={'employees':employee})



""" @login_required
def company_upload_file(request):
    return file_upload(request)
@login_required
def company_add(request):
    return add_company(request)
@login_required               
def company_update(request, cuit):
    return update_company(request, cuit)
@login_required               
def company_find_file(request):
    return file_find(request)
@login_required
def company_delete(request, cuit):
    return delete_company(request, cuit)
 """

