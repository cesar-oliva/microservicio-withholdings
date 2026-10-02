from django.db.models import Q

from adm.models.company import Company


class CompanyService:
    """Application operations for companies, independent of HTTP concerns."""

    @staticmethod
    def active_queryset():
        return Company.objects.filter(status=True)

    @classmethod
    def search(cls, params):
        queryset = Company.objects.all()
        query = params.get('q', '').strip()
        status = params.get('status', 'active')

        if status == 'active':
            queryset = queryset.filter(status=True)
        elif status == 'inactive':
            queryset = queryset.filter(status=False)

        if query:
            queryset = queryset.filter(
                Q(cuit__icontains=query)
                | Q(name__icontains=query)
                | Q(street__icontains=query)
                | Q(town__icontains=query)
                | Q(state__icontains=query)
                | Q(condition__icontains=query)
            )

        return queryset.order_by('cuit')

    @staticmethod
    def create(data=None, **fields):
        values = data or fields
        return Company.objects.create(**values)

    @staticmethod
    def update(cuit, data):
        company = Company.objects.get(cuit=cuit)
        for field, value in data.items():
            setattr(company, field, value)
        company.save(update_fields=[*data.keys(), 'date_updated'])
        return company

    @staticmethod
    def soft_delete(cuit):
        company = Company.objects.get(cuit=cuit)
        company.status = False
        company.save(update_fields=['status', 'date_updated'])
        return company

    @staticmethod
    def restore(cuit):
        company = Company.objects.get(cuit=cuit)
        company.status = True
        company.save(update_fields=['status', 'date_updated'])
        return company
