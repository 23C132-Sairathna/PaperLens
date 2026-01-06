import sys
from pathlib import Path
p = Path(__file__).resolve().parents[1]
if str(p) not in sys.path:
    sys.path.insert(0, str(p))

from app.routes.paper import export_pdf
import traceback

try:
    resp = export_pdf({'data': {'abstract': 'Test abstract', 'problem_statement': 'p', 'methodology': 'm'}})
    print('Export returned type:', type(resp))
    try:
        if hasattr(resp, 'body'):
            body = resp.body
            print('Response body length:', len(body))
        else:
            print('Response has no .body attribute')
    except Exception as ex:
        print('Could not read body:', ex)
except Exception:
    traceback.print_exc()
