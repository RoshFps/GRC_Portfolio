# Shared look for the two dashboard pages, so they match and the scripts stay short.

from html import escape

STYLE = """
:root { --ink: #1d2430; --dim: #5a6474; --line: #d8dee6; --bg: #f5f7f9; --card: #ffffff; --link: #0b5cad; }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 15px/1.5 system-ui, Arial, sans-serif; }
main { max-width: 1040px; margin: 0 auto; padding: 24px 18px 48px; }
h1 { font-size: 25px; margin: 0; } h2 { font-size: 18px; margin: 30px 0 10px; }
.dim { color: var(--dim); } a { color: var(--link); }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 10px; margin-top: 16px; }
.tile, .card { background: var(--card); border: 1px solid var(--line); border-radius: 8px; padding: 12px 14px; }
.tile b { display: block; font-size: 25px; font-variant-numeric: tabular-nums; }
.scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; background: var(--card); }
th, td { border-bottom: 1px solid var(--line); padding: 7px 10px; text-align: left; vertical-align: top; }
th { background: #eef1f5; font-size: 13px; }
.tag { display: inline-block; min-width: 72px; padding: 1px 8px; border-radius: 4px; text-align: center; font-size: 13px; white-space: nowrap; }
.filters { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; margin-bottom: 10px; }
input[type=search], select { font: inherit; padding: 6px 9px; border: 1px solid #8d98a7; border-radius: 6px; background: #fff; color: inherit; }
input[type=search] { min-width: 230px; }
img { width: 100%; height: auto; display: block; }
"""


def tag(text, background, colour="#1d2430"):
    return f'<span class="tag" style="background:{background};color:{colour}">{escape(str(text))}</span>'


def page(title, intro, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<style>{STYLE}</style>
</head>
<body><main>
<h1>{escape(title)}</h1>
<p class="dim">{escape(intro)}</p>
{body}
</main></body>
</html>
"""
