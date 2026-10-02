from datetime import date
from unittest.mock import patch

from django.test import RequestFactory, TestCase

from adm.controller.global_controller import (
	get_record_string_before,
	get_record_value,
)
from adm.controller.retention_controller import delete_retention, restore_retention
from adm.models.company import Company
from adm.models.retention import Retention
from adm.services.company_service import CompanyService
from adm.services.company_rate_service import CompanyRateFileService
from adm.services.retention_service import RetentionService

class ReportFormattingTests(TestCase):
	def test_long_values_are_truncated_to_requested_width(self):
		self.assertEqual(get_record_value('123456', 4), '1234')
		self.assertEqual(get_record_string_before('123456', 4), '1234')


class RetentionBehaviorTests(TestCase):
	def setUp(self):
		self.company = Company.objects.create(
			cuit='30710051859', name='Test', street='Street'
		)
		self.retention = Retention.objects.create(
			number=1, date=date.today(), cuit=self.company
		)

	def test_delete_requires_post(self):
		request = RequestFactory().get('/retention/delete/1')

		delete_retention(request, self.retention.date.year, self.retention.number)

		self.retention.refresh_from_db()
		self.assertTrue(self.retention.status)

	def test_delete_is_soft_delete_on_post(self):
		request = RequestFactory().post('/retention/delete/1')

		with patch('adm.controller.retention_controller.messages.error'):
			delete_retention(request, self.retention.date.year, self.retention.number)

		self.retention.refresh_from_db()
		self.assertFalse(self.retention.status)

	def test_restore_requires_post_and_reactivates_retention(self):
		self.retention.status = False
		self.retention.save(update_fields=['status'])
		request = RequestFactory().post('/retention/restore/2026/1')

		with patch('adm.controller.retention_controller.messages.success'):
			restore_retention(request, self.retention.date.year, self.retention.number)

		self.retention.refresh_from_db()
		self.assertTrue(self.retention.status)


class AbmServiceTests(TestCase):
	def setUp(self):
		self.company = Company.objects.create(
			cuit='30700000001', name='Alfa Servicios', street='Belgrano',
			town='Tucuman', state='Tucuman', status=True,
		)
		self.other_company = Company.objects.create(
			cuit='30700000002', name='Beta Industrial', street='Junin',
			town='Salta', state='Salta', status=False,
		)
		self.retention = Retention.objects.create(
			number=22, date=date(2026, 9, 15), cuit=self.company,
			number_receipt=12345678,
		)

	def test_company_search_filters_text_and_status(self):
		results = CompanyService.search({'q': 'Alfa', 'status': 'active'})

		self.assertEqual(list(results), [self.company])

	def test_company_create_accepts_form_fields(self):
		company = CompanyService.create(
			cuit='30700000003',
			name='Gamma Comercio',
			street='Laprida',
			status=True,
		)

		self.assertEqual(company.name, 'Gamma Comercio')
		self.assertTrue(Company.objects.filter(cuit='30700000003').exists())

	def test_retention_search_filters_date_and_company(self):
		results = RetentionService.search({
			'q': 'Alfa', 'date_from': '2026-09-01', 'date_to': '2026-09-30',
		})

		self.assertEqual(list(results), [self.retention])

	def test_retention_create_accepts_form_fields(self):
		retention = RetentionService.create(
			date=date(2026, 10, 1),
			number=30,
			cuit=self.company,
			base_calculation='1000.00',
			tax='2.500',
			total_tax='25.00',
		)

		self.assertEqual(retention.number, 30)
		self.assertEqual(str(retention.total_tax), '25.00')

	def test_retention_search_uses_year_and_number_identifier(self):
		other_year = Retention.objects.create(
			number=22, date=date(2027, 9, 15), cuit=self.company,
		)

		results = RetentionService.search({'q': '2026-0022'})

		self.assertEqual(list(results), [self.retention])
		self.assertNotIn(other_year, results)

	def test_company_update_and_soft_delete(self):
		CompanyService.update(self.company.cuit, {'town': 'Yerba Buena'})
		CompanyService.soft_delete(self.company.cuit)
		CompanyService.restore(self.company.cuit)

		self.company.refresh_from_db()
		self.assertEqual(self.company.town, 'Yerba Buena')
		self.assertTrue(self.company.status)

	def test_retention_update_and_soft_delete(self):
		RetentionService.update(self.retention.date.year, self.retention.number, {'amount': '125.50'})
		RetentionService.soft_delete(self.retention.date.year, self.retention.number)
		RetentionService.restore(self.retention.date.year, self.retention.number)

		self.retention.refresh_from_db()
		self.assertEqual(str(self.retention.amount), '125.50')
		self.assertTrue(self.retention.status)

	@patch('adm.services.company_rate_service.cache.get')
	def test_rate_search_uses_exported_file_cache(self, cache_get):
		cache_get.return_value = {
			'30-70000000-1': ('30700000001', 'Alfa Archivo', 'CM', '5.00')
		}

		result = CompanyRateFileService.find('30700000001')

		self.assertEqual(result['name'], 'Alfa Archivo')
		self.assertEqual(str(result['final_tax']), '2.50')
