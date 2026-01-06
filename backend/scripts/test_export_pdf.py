from app.routes.paper import export_pdf

def run_test():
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
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    run_test()
