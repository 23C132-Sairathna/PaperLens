import tempfile, os

td = tempfile.gettempdir()
print('tempdir=', td)
for f in os.listdir(td):
    if 'analysis_report' in f or 'paper_export' in f or f.endswith('.txt') or f.endswith('.pdf'):
        p = os.path.join(td, f)
        try:
            print(f, os.path.getsize(p))
        except Exception as e:
            print('err', f, e)
