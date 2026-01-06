import sys
from pathlib import Path
p = Path(__file__).resolve().parents[1]
if str(p) not in sys.path:
    sys.path.insert(0, str(p))

from app.routes.paper import export_txt
import traceback

try:
    resp = export_txt({'data': {'abstract': 'Test abstract', 'key_contributions': ['c1','c2'], 'limitations': ['l1']}})
    print('Returned:', type(resp))
    try:
        # FileResponse sets .path attribute
        path = getattr(resp, 'path', None)
        print('FileResponse.path:', path)
        if path and Path(path).exists():
            print('Temp file size:', Path(path).stat().st_size)
    except Exception as e:
        print('Could not inspect response file:', e)
except Exception:
    traceback.print_exc()
