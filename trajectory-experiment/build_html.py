import re, sys, markdown

src, out = sys.argv[1], sys.argv[2]
md = open(src).read()
lines = md.split('\n')
# drop title (line 0) and subtitle (line 2); the hero renders them
body_md = '\n'.join(lines[3:])

# replace the ASCII ring diagram with an HTML step row
steps_html = '''<div class="steps" role="img" aria-label="The object being engineered moved outward from the model: prompt 2023, pipeline 2023 to 2024, context 2025, harness 2026, factory late 2026, organization 2027 onward">
<span class="st core">Model</span><span class="arr">→</span><span class="st"><b>Prompt</b><i>2023</i></span><span class="arr">→</span><span class="st"><b>Pipeline</b><i>2023–24</i></span><span class="arr">→</span><span class="st"><b>Context</b><i>2025</i></span><span class="arr">→</span><span class="st"><b>Harness</b><i>2026</i></span><span class="arr">→</span><span class="st"><b>Factory</b><i>late 2026</i></span><span class="arr">→</span><span class="st next"><b>Organization?</b><i>2027–</i></span>
</div>'''
body_md = re.sub(r'```\n MODEL.*?```', 'STEPS_PLACEHOLDER', body_md, flags=re.S)

# dedent the table nested in the list so it parses
body_md = re.sub(r'\n  (\|[^\n]*)', r'\n\1', body_md)

html = markdown.markdown(body_md, extensions=['tables', 'toc', 'sane_lists'])
html = html.replace('<p>STEPS_PLACEHOLDER</p>', steps_html)
html = html.replace('<table>', '<div class="tw"><table class="stack">').replace('</table>', '</table></div>')
html = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" rel="noopener">', html)

# section links from h2s
h2s = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', html)
nav = ''.join(f'<a href="#{i}">{re.sub(r"^\d+\. ", "", re.sub("<[^>]+>", "", t))}</a>' for i, t in h2s)

rings = [
    ('Organization?', '2027–', 'next'),
    ('Factory', 'late 2026', ''),
    ('Harness', '2026', ''),
    ('Context', '2025', ''),
    ('Pipeline', '2023–24', ''),
    ('Prompt', '2023', ''),
]
fig = ''
for name, yr, cls in rings:
    fig += f'<div class="ring {cls}"><span class="rl"><b>{name}</b> {yr}</span>'
fig += '<div class="core">Model</div>' + '</div>' * len(rings)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Named, then absorbed</title>
<meta name="claude:search" content="A long-form essay for the modelanalysis.ai blog on how work around language models was renamed from prompt engineering to context, agentic and factory engineering between 2023 and 2026, and what that pattern predicts. It opens on a green band with a nested-rings diagram of the object being engineered moving outward from the model, then reads as an article with tables, predictions and practical advice. Similar to a magazine feature or think piece on AI careers.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#07130d);--ink:light-dark(#0b0b10,#e8f2ec);--soft:light-dark(#4a4f57,#a9b8b0);--g:#00a862;--mist:light-dark(#eafaf2,#0e2419);--rule:light-dark(#dfe5e1,#1f3a2c);--link:light-dark(#00703f,#4fd69a)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Inter,system-ui,sans-serif;overflow-x:clip}}
pre,.scroll,.tw{{overflow-x:auto}}.scroll a{{flex:none}}code{{overflow-wrap:anywhere}}html{{scroll-padding-top:72px}}
h1,h2,h3{{font-family:"Space Grotesk",system-ui,sans-serif;font-weight:500;line-height:1.1}}
a{{color:var(--link);text-underline-offset:2px}}
a:focus-visible{{outline:3px solid var(--g);outline-offset:2px}}
.hero{{background:var(--g);color:#0b0b10}}
.hin{{max-width:1240px;margin:0 auto;padding:48px 20px 40px;display:grid;gap:36px;grid-template-columns:minmax(0,1fr)}}
@media(min-width:900px){{.hin{{grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);align-items:center;padding:72px 32px 64px}}}}
.kick{{font-size:15px;margin:0 0 18px;font-weight:600}}
h1{{font-size:clamp(40px,7vw,68px);line-height:1.02;margin:0 0 20px;font-weight:700;letter-spacing:-.02em}}
.sub{{font-size:clamp(18px,2.2vw,22px);line-height:1.45;margin:0 0 24px;max-width:34em}}
.made{{font-size:15px;line-height:1.5;margin:0;max-width:36em;border-top:2px solid #0b0b10;padding-top:14px}}
.made a{{color:#0b0b10;font-weight:600}}
.fig{{display:flex;flex-direction:column;gap:10px}}
.ring{{border:2px solid #0b0b10;border-radius:26px;padding:34px 12px 12px;position:relative;background:rgba(255,255,255,.14)}}
.ring.next{{border-style:dashed;background:transparent}}
.rl{{position:absolute;top:8px;left:16px;font-size:14px;white-space:nowrap}}
.rl b{{font-family:"Space Grotesk",sans-serif;font-weight:700}}
.core{{background:#0b0b10;color:#fff;border-radius:16px;text-align:center;padding:14px;font:700 18px "Space Grotesk",sans-serif}}
.cap{{font-size:14px;margin:0}}
nav.scroll{{display:flex;gap:6px;border-bottom:1px solid var(--rule);background:var(--bg);padding:10px max(16px,calc((100vw - 760px)/2));white-space:nowrap}}
@media(min-width:900px){{nav.scroll{{position:sticky;top:0;z-index:2}}}}
nav.scroll a{{text-decoration:none;color:var(--ink);font-size:15px;padding:10px 12px;border-radius:8px;min-height:44px;display:inline-flex;align-items:center}}
nav.scroll a:hover{{background:var(--mist)}}
article{{max-width:760px;margin:0 auto;padding:24px 20px 80px}}
article>p:first-child{{font-size:19px}}
h2{{font-size:clamp(28px,4vw,38px);margin:64px 0 18px;padding-top:20px;border-top:4px solid var(--g)}}
h3{{font-size:23px;margin:40px 0 12px}}
p,li{{max-width:68ch}}
li{{margin:6px 0}}
.tw{{margin:24px 0}}
@media(min-width:1000px){{.tw{{margin-inline:-120px}}}}
table{{border-collapse:collapse;width:100%;font-size:15px;line-height:1.45}}
th{{text-align:left;font-weight:600;background:var(--mist);padding:10px 12px;border-bottom:2px solid var(--g)}}
td{{padding:10px 12px;border-bottom:1px solid var(--rule);vertical-align:top}}
.steps{{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:24px 0;padding:18px;background:var(--mist);border-radius:14px}}
.st{{display:inline-flex;flex-direction:column;padding:8px 12px;border:2px solid var(--ink);border-radius:12px;background:var(--bg);line-height:1.2}}
.st b{{font:700 16px "Space Grotesk",sans-serif}}.st i{{font-style:normal;font-size:13px;color:var(--soft)}}
.st.core{{background:var(--ink);color:var(--bg);font:700 16px "Space Grotesk",sans-serif;padding:14px 14px}}
.st.next{{border-style:dashed}}
.arr{{color:var(--g);font-weight:700}}
strong{{font-weight:600}}
footer{{background:var(--mist);border-top:4px solid var(--g)}}
footer div{{max-width:760px;margin:0 auto;padding:28px 20px;font-size:15px;color:var(--soft)}}
@media(max-width:600px){{table{{font-size:14px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px;border-bottom:1px solid var(--rule)}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}}.stack td::before{{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;font-weight:600}}.stack td:empty{{display:none}}.rl{{font-size:13px;left:12px}}.ring{{padding:30px 8px 8px;border-radius:20px}}}}
</style><script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script></head>
<body>
<header class="hero"><div class="hin">
<div>
<p class="kick">modelanalysis.ai · 12 December 2026</p>
<h1>Named, then absorbed</h1>
<p class="sub">Every rename of AI work since GPT-4 has followed the same pattern. Here is what it predicts for 2027–2029, and what engineers, managers and companies can do about it.</p>
<p class="made">Written by a model with a June 2026 training cutoff, after it read a 54,000-word dated record of the field from March 2023 to December 2026. <a href="#{h2s[-1][0]}">How this was made</a></p>
</div>
<figure class="fig" style="margin:0">
{fig}
<figcaption class="cap">What engineers engineer has moved outward from the model, one ring at a time. Each ring is the work the model can't yet do for itself.</figcaption>
</figure>
</div></header>
<nav class="scroll" aria-label="Sections">{nav}</nav>
<article>
{html}
</article>
<footer><div>Every source link in this essay comes from the research dossier behind it. Claims the dossier could only find in secondary coverage are marked as reported in the text.</div></footer>
</body>
</html>
'''
open(out, 'w').write(page)
print(len(page), [t for _, t in h2s])
