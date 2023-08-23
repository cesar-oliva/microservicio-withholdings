from django.shortcuts import render, redirect
from django.contrib import messages
from apps.adm.services.services_retentions import add_new_retention, file_upload, generate_retention, get_all_retention, render_to_pdf


# Create your views here.
def home(request):
    return render(request, 'adm/index.html')

def retention_generate(request):
    context = generate_retention()
    return render(request, 'retention/retention_generate.html',context)

def retention_details(request):
    context = get_all_retention()
    return render(request, 'retention/retention_details.html',context)

def retention_add(request):
    if request.method == "POST":
        msj = add_new_retention(request)
        if(msj):
            messages.success(request,'Se ha generado con exito la retencion %s' % request.POST.get('number'))
            return redirect('details')
        messages.error(request,'Ha ocurrido un error')
        return redirect('details')
    return redirect('details')

def retention_pdf(request, number):
    return render_to_pdf(number)

def retention_upload_file(request):
    if request.method == "POST":
        msj = file_upload(request)
        if(msj):
            messages.success(request,'Data upload was successful')
            return redirect('generate')
        else:
            messages.error(request,'wrong format')
            return redirect('generate')
                

    