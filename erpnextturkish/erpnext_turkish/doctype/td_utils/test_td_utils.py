# Copyright (c) 2024, Logedosoft Business Solutions and Contributors
# See license.txt

from types import SimpleNamespace

from frappe.tests.utils import FrappeTestCase

from erpnextturkish.td_utils import get_item_wise_tax_map


class TestTDUtils(FrappeTestCase):
	def test_persisted_item_wise_tax_details_without_private_attribute(self):
		"""A loaded invoice may not have the transient private tax-details attribute."""
		tax_row = SimpleNamespace(
			name="TAX-ROW-1",
			account_head="391 - KDV",
			charge_type="On Net Total",
			is_tax_withholding_account=0,
		)
		detail_row = SimpleNamespace(
			item_row="ITEM-ROW-1",
			tax_row="TAX-ROW-1",
			rate=1.0,
			amount=326.32,
			taxable_amount=32632.12,
		)
		doc = SimpleNamespace(
			taxes=[tax_row],
			item_wise_tax_details=[detail_row],
			conversion_rate=1.0,
		)

		# Deliberately do not define _item_wise_tax_details on this document.
		result = get_item_wise_tax_map(doc)

		self.assertIn("ITEM-ROW-1", result)
		self.assertEqual(len(result["ITEM-ROW-1"]), 1)
		self.assertEqual(result["ITEM-ROW-1"][0]["rate"], 1.0)
		self.assertEqual(result["ITEM-ROW-1"][0]["amount"], 326.32)
		self.assertEqual(result["ITEM-ROW-1"][0]["taxable_amount"], 32632.12)
