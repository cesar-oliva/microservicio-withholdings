from datetime import date
from decimal import Decimal, InvalidOperation
import re

from django.db import transaction
from django.db.models import Max, Q

from adm.models.retention import Retention


class RetentionService:
    """Application operations for retentions, independent of HTTP concerns."""

    @classmethod
    def search(cls, params):
        queryset = Retention.objects.select_related('cuit').all()
        query = params.get('q', '').strip()
        status = params.get('status', 'active')

        if status == 'active':
            queryset = queryset.filter(status=True)
        elif status == 'inactive':
            queryset = queryset.filter(status=False)

        if query:
            identifier = re.fullmatch(r'(\d{4})-(\d+)', query)
            if identifier:
                queryset = queryset.filter(
                    date__year=int(identifier.group(1)),
                    number=int(identifier.group(2)),
                )
            else:
                filters = Q(cuit__cuit__icontains=query) | Q(cuit__name__icontains=query)
                if query.isdigit():
                    filters |= Q(number=int(query)) | Q(number_receipt=int(query))
                queryset = queryset.filter(filters)

        date_from = params.get('date_from', '').strip()
        date_to = params.get('date_to', '').strip()
        if date_from:
            queryset = queryset.filter(date__gte=date_from)
        if date_to:
            queryset = queryset.filter(date__lte=date_to)

        return queryset.order_by('-date', '-number')

    @staticmethod
    def parse_decimal(value):
        normalized = str(value or '').strip().replace(',', '')
        try:
            return Decimal(normalized)
        except (InvalidOperation, TypeError):
            raise ValueError('El importe no tiene un formato válido.')

    @classmethod
    @transaction.atomic
    def next_number(cls, retention_date=None):
        retention_date = retention_date or date.today()
        last_number = (
            Retention.objects.select_for_update()
            .filter(date__year=retention_date.year)
            .aggregate(max_number=Max('number'))['max_number']
        )
        return (last_number or 0) + 1

    @staticmethod
    def create(data=None, **fields):
        values = data or fields
        return Retention.objects.create(**values)

    @staticmethod
    def update(year, number, data):
        retention = Retention.objects.get(
            date__year=year, number=number, status=True
        )
        for field, value in data.items():
            setattr(retention, field, value)
        retention.save(update_fields=[*data.keys(), 'date_updated'])
        return retention

    @staticmethod
    def soft_delete(year, number):
        retention = Retention.objects.get(
            date__year=year, number=number, status=True
        )
        retention.status = False
        retention.save(update_fields=['status', 'date_updated'])
        return retention

    @staticmethod
    def restore(year, number):
        retention = Retention.objects.get(
            date__year=year, number=number, status=False
        )
        retention.status = True
        retention.save(update_fields=['status', 'date_updated'])
        return retention
