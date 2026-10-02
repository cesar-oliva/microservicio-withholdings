from decimal import Decimal

from django.core.cache import cache


class CompanyRateFileService:
    """Reads company rates loaded from the exported alicuotas file."""

    CACHE_KEY = 'company_dict'

    @staticmethod
    def normalize_cuit(value):
        return ''.join(character for character in str(value or '') if character.isdigit())

    @classmethod
    def find(cls, cuit):
        normalized_cuit = cls.normalize_cuit(cuit)
        company_dict = cache.get(cls.CACHE_KEY) or {}

        for key, data in company_dict.items():
            if cls.normalize_cuit(key) != normalized_cuit:
                continue

            _, name, condition, raw_tax = data
            tax = Decimal('0.00') if raw_tax == '-----' else Decimal(str(raw_tax))
            final_tax = tax / 2 if condition == 'CM' else tax
            return {
                'cuit': normalized_cuit,
                'name': name,
                'condition': condition,
                'tax': tax,
                'final_tax': final_tax,
            }

        return None
