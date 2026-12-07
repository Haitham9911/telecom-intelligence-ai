"""Validate explicit financial-statement reconciliations; absence never means matched."""
import math
from urllib.parse import urlsplit

def status(row):
 evidence=row.get('reconciliation')
 if not evidence:return 'pending'
 if evidence.get('status')=='conflict':return 'conflict'
 if evidence.get('status')!='matched':return 'pending'
 required=('statement_url','statement_page','statement_label','statement_value','statement_currency','statement_unit','period_end','period_type','scope_en','checked_at','tolerance','definition_note')
 if any(evidence.get(k) is None or evidence.get(k)=='' for k in required):raise ValueError('Incomplete reconciliation evidence')
 if urlsplit(evidence['statement_url']).scheme!='https':raise ValueError('Statement must have HTTPS provenance')
 for key,other in [('currency','statement_currency'),('unit','statement_unit'),('period_end','period_end'),('period_type','period_type'),('scope_en','scope_en')]:
  if row.get(key)!=evidence[other]:raise ValueError('Reconciliation scope/period/unit mismatch: '+key)
 for value in (row.get('value'),evidence['statement_value'],evidence['tolerance']):
  if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value):raise ValueError('Invalid reconciliation number')
 # Tolerance is limited to reported precision, never a materiality percentage.
 precision=row.get('rounding_increment',0)
 if precision<0 or evidence['tolerance']<0 or evidence['tolerance']>precision/2+1e-9:raise ValueError('Reconciliation tolerance exceeds rounding precision')
 if abs(row['value']-evidence['statement_value'])>evidence['tolerance']+1e-9:raise ValueError('Reconciliation value mismatch')
 return 'matched'

def summary(rows):
 result={}
 for row in rows:
  cid=row['company_id'];counts=result.setdefault(cid,{'matched':0,'pending':0,'conflict':0})
  counts[status(row)]+=1
 return result
