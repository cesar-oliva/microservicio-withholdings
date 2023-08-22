from import_export import resources
from adm.models import report

class ReportResources(resources.ModelResource):
    class meta:
        model = report
