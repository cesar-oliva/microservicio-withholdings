from django.shortcuts import render, redirect # type: ignore
from django.utils import timezone # type: ignore
from django.contrib import messages # type: ignore
from django.http import JsonResponse # type: ignore
from django.contrib.auth.decorators import login_required # type: ignore
from adm.models.document import Document


# Create your views here.

# Create your views here.
@login_required
def list_documents(_request):
    documents = list(Document.objects.values())
    data = {'documents': documents}
    return JsonResponse(data)

@login_required
def document_details(request):
    try:
        documents = Document.objects.filter(status=True)
        context = {
            'documents': documents
        }
        return render(request, 'retention_details',context)
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')











# @login_required
# def home(request):
#     return render(request, 'adm/index.html')

# @login_required
# def document_add(request):
#     return add_document(request)
# @login_required
# def document_delete(request, number):
#     return delete_document(request, number)
# @login_required
# def document_update(request, number):
#     return update_document(request, number)
# @login_required
# def document_pdf(request, number):
#     print(number)
#     return render_to_pdf(request, number)
# @login_required
# def document_download(request):
#     return download_reports(request)

    
