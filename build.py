import markdown, sys, pathlib
# usage: build.py <dir> <kind: gizlilik|sartlar> <out>
d = pathlib.Path(sys.argv[1]); kind = sys.argv[2]; out = pathlib.Path(sys.argv[3])
# optional 4th arg "pages": link to the GitHub Pages sites instead of sibling files
PAGES = len(sys.argv) > 4 and sys.argv[4] == "pages"
URL = {"gizlilik.html": "https://erenfrt.github.io/last-privacy/", "sartlar.html": "https://erenfrt.github.io/last-hizmet/"}
def link(f): return URL[f] if PAGES else f
LANGS = ["tr","en","de","es","fr","pt"]
TITLE = {"gizlilik":"Gizlilik Politikası / Privacy Policy","sartlar":"Hizmet Şartları / Terms of Service"}[kind]
OTHER = {"gizlilik":("sartlar.html",{"tr":"Hizmet Şartları","en":"Terms of Service","de":"Nutzungsbedingungen","es":"Términos del servicio","fr":"Conditions d'utilisation","pt":"Termos de Serviço"}),
         "sartlar":("gizlilik.html",{"tr":"Gizlilik Politikası","en":"Privacy Policy","de":"Datenschutzerklärung","es":"Política de privacidad","fr":"Politique de confidentialité","pt":"Política de Privacidade"})}[kind]
arts = []
for l in LANGS:
    h = markdown.markdown((d/f"{l}.md").read_text(), extensions=["tables"])
    for f in URL: h = h.replace(f'href="{f}"', f'href="{link(f)}#{l}"')
    arts.append(f'<article id="{l}" lang="{l}" hidden>\n{h}\n<p class="other"><a href="{link(OTHER[0])}#{l}">{OTHER[1][l]} →</a></p>\n</article>')
btns = " ".join(f'<button id="b-{l}" onclick="setLang(\'{l}\')">{l.upper()}</button>' for l in LANGS)
html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Last Airport: Survival — {TITLE}</title>
<meta name="description" content="Last Airport: Survival — {TITLE} — TuncerStudio Games">
<style>
:root {{ --bg:#0f1420; --card:#171e2e; --text:#e6e9ef; --muted:#9aa4b5; --accent:#f5a623; --line:#2a3347; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--text); font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }}
header {{ position:sticky; top:0; background:rgba(15,20,32,.96); border-bottom:1px solid var(--line); z-index:2; }}
.bar {{ max-width:900px; margin:0 auto; padding:10px 20px; display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; }}
.bar a {{ color:var(--text); text-decoration:none; font-weight:600; }}
.lang {{ display:flex; gap:6px; flex-wrap:wrap; }}
.lang button {{ background:none; border:1px solid var(--line); color:var(--muted); padding:5px 10px; border-radius:6px; cursor:pointer; font:inherit; font-size:.9rem; }}
.lang button.on {{ border-color:var(--accent); color:var(--accent); }}
main {{ max-width:900px; margin:0 auto; padding:24px 20px 60px; }}
article {{ scroll-margin-top:110px; background:var(--card); border:1px solid var(--line); border-radius:12px; padding:8px 28px 24px; }}
h1 {{ font-size:1.7rem; line-height:1.3; }}
h2 {{ font-size:1.2rem; margin-top:2rem; color:var(--accent); }}
a {{ color:var(--accent); }}
code {{ background:#0b0f18; padding:1px 6px; border-radius:4px; }}
table {{ width:100%; border-collapse:collapse; font-size:.95rem; display:block; overflow-x:auto; }}
th, td {{ border:1px solid var(--line); padding:8px 10px; text-align:left; vertical-align:top; }}
th {{ background:#0b0f18; }}
.other {{ margin-top:2rem; padding-top:1rem; border-top:1px solid var(--line); }}
@media (max-width:640px) {{
  article {{ padding:4px 16px 20px; }}
  table, tbody, tr, td {{ display:block; width:100%; }}
  thead {{ display:none; }}
  tr {{ border:1px solid var(--line); border-radius:8px; margin:0 0 12px; padding:6px 10px; }}
  td {{ border:none; padding:4px 0; }}
  td:first-child {{ font-weight:600; color:var(--accent); }}
  td[data-label]:not(:first-child)::before {{ content:attr(data-label); display:block; font-size:.8rem; color:var(--muted); }}
}}
footer {{ text-align:center; color:var(--muted); font-size:.9rem; padding:0 20px 30px; }}
[hidden] {{ display:none !important; }}
</style>
</head>
<body>
<header><div class="bar">
<a href="https://games.tuncerbilisim.net/">TuncerStudio Games</a>
<div class="lang">{btns}</div>
</div></header>
<main>
{chr(10).join(arts)}
</main>
<footer>© TuncerStudio Games</footer>
<script>
var LANGS = {LANGS!r};
function setLang(l) {{
  LANGS.forEach(function (x) {{
    document.getElementById(x).hidden = x !== l;
    document.getElementById('b-' + x).classList.toggle('on', x === l);
  }});
  document.documentElement.lang = l;
  if (location.hash !== '#' + l) history.replaceState(null, '', '#' + l);
  window.scrollTo(0, 0);
}}
document.querySelectorAll('table').forEach(function (t) {{
  var hs = Array.prototype.map.call(t.querySelectorAll('thead th'), function (th) {{ return th.textContent; }});
  t.querySelectorAll('tbody tr').forEach(function (tr) {{
    Array.prototype.forEach.call(tr.children, function (td, i) {{ if (hs[i]) td.setAttribute('data-label', hs[i]); }});
  }});
}});
var h = location.hash.slice(1);
var nav = (navigator.language || 'en').slice(0, 2).toLowerCase();
setLang(LANGS.indexOf(h) >= 0 ? h : (LANGS.indexOf(nav) >= 0 ? nav : 'en'));
</script>
</body>
</html>
"""
out.write_text(html)
