import markdown,pathlib,re
nav='<nav><a href="index.html">Home</a><a href="eula.html">EULA</a><a href="terms.html">Terms</a><a href="privacy.html">Privacy</a><a href="refund.html">Refunds</a><a href="content.html">Content</a><a href="credits.html">Credits</a></nav>'
for p in sorted(pathlib.Path('src').glob('*.md')):
    md=p.read_text(); title=md.split('\n')[0].lstrip('# ').strip()
    md=re.sub(r'(?<![(<"`])(https?://[^\s)<>`|]+[^\s)<>`|.,;:])',r'<\1>',md)
    body=markdown.markdown(md,extensions=['tables','md_in_html'])
    pathlib.Path(p.stem+'.html').write_text(f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="stylesheet" href="style.css"></head><body>{nav}\n{body}\n</body></html>\n')
    print('wrote',p.stem+'.html')
