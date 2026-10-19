"""Regression against an independently generated actual F17 source profile."""
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('endpoint_audit',HERE/'audit_endpoint.py')
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
result=module.audit(HERE.parents[1]/'research_sprint2/audit/F17_coupled_profile.json')
base={k:v for k,v in result['checks'].items() if not k.startswith('face_')}
assert sum(v['failed'] for v in base.values())==0
assert result['checks']['face_original']['failed']>0
assert not result['exact_feasible']
print('PASS actual F17 source profile satisfies base constraints at 8/5; endpoint tests correctly reject it.')
