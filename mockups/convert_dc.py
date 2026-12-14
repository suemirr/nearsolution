import re, sys, pathlib, json
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
report = []
for f in sorted(src.glob('*.dc.html')):
    t = f.read_text(encoding='utf-8')
    title = re.search(r'<title>(.*?)</title>', t, re.S).group(1)
    helmet = re.search(r'<helmet>(.*?)</helmet>', t, re.S).group(1).strip()
    body = re.search(r'</helmet>(.*?)</x-dc>', t, re.S).group(1).strip()
    logic = re.search(r'data-dc-script[^>]*>(.*?)</script>', t, re.S).group(1)
    props = json.loads(re.search(r"data-props='(.*?)'", t).group(1))
    empty = re.sub(r'\s+', '', logic) == 'classComponentextendsDCLogic{renderVals(){return{};}}'
    body = body.replace('.dc.html', '.html')
    name = f.name.replace('.dc.html', '.html')
    html = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{helmet}
</head>
<body>
{body}
</body>
</html>
'''
    (out / name).write_text(html, encoding='utf-8')
    report.append((name, title, props.get('$preview'), empty))
for r in report: print(*r)
