import copy,unittest
from reconciliation import status
class ReconciliationTests(unittest.TestCase):
 def row(self):
  return dict(value=15905,currency='AED',unit='million_currency',period_end='2025-12-31',period_type='annual',scope_en='Consolidated company',rounding_increment=1,reconciliation=dict(status='matched',statement_url='https://investors.du.ae/static-files/a036639f-edfc-4f02-8dc4-d0fb832115a7',statement_page='8',statement_label='Total revenue',statement_value=15905.421,statement_currency='AED',statement_unit='million_currency',period_end='2025-12-31',period_type='annual',scope_en='Consolidated company',checked_at='2026-12-07',tolerance=.5,definition_note='AED thousands divided by 1000'))
 def test_missing_is_pending(self):self.assertEqual(status({}),'pending')
 def test_rounding(self):self.assertEqual(status(self.row()),'matched')
 def test_rejects_wrong_period_scope_currency_value(self):
  for k,v in [('period_type','interim'),('scope_en','Domestic'),('currency','USD'),('value',15906)]:
   r=self.row();r[k]=v
   with self.assertRaises(ValueError):status(r)
 def test_rejects_unjustified_tolerance(self):
  r=self.row();r['reconciliation']['tolerance']=100
  with self.assertRaises(ValueError):status(r)
 def test_requires_page(self):
  r=self.row();del r['reconciliation']['statement_page']
  with self.assertRaises(ValueError):status(r)
