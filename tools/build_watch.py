"""Build the "videos coming soon" pages that the QR codes in the books open.
Writes watch/index.html plus watch/<book>/index.html for each book slug."""
import os, re, html
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(HERE, "index.html")).read()
icon = re.search(r'<link rel="icon"[^>]*>', src).group(0)
fonts = re.search(r'<link href="https://fonts.googleapis.com/css2[^>]*>', src).group(0)
form = re.search(r'<form id="mc-form".*?</form>', src, re.S).group(0)
script = re.search(r"<script>.*?</script>", src, re.S).group(0).replace("document.getElementById('yr').textContent = new Date().getFullYear();\n", "")

BOOKS = {
    "fast": ("The 14-Day Fast", "gathering",
             "Your leader can open each gathering by reading that week&rsquo;s Scripture aloud, then go straight to the discussion questions on the gathering page."),
    "men": ("The Narrow Road for Men", "session",
            "Your leader can read the Teach points on each session page aloud, then go straight to the discussion questions."),
    "couples": ("The Narrow Road for Couples", "session",
                "Your leader can read the Teach points on each session page aloud, then go straight to the discussion questions."),
    "teens": ("The Narrow Road for Teens", "session",
              "Your leader can read the Teach points on each session page aloud, then go straight to the discussion questions."),
    "families": ("The Narrow Road for Families", "session",
                 "Read the Teach points on each session page aloud as a family, then go straight to the questions."),
}

CSS = """
:root{--olive:#3D4429;--ink:#1A1D15;--paper:#F6F3E9;--red:#A8291C;--red-bright:#E0604F;--brass:#D9B45A;--muted:#4B4F40}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Public Sans",system-ui,-apple-system,"Segoe UI",sans-serif;font-size:17px;line-height:1.6;color:var(--ink);background:var(--paper)}
a{color:inherit}
.wrap{max-width:760px;margin:0 auto;padding:0 24px}
.hero{background:var(--olive);color:var(--paper);padding:64px 0 72px}
.eyebrow{font-family:"Big Shoulders Display",sans-serif;font-weight:700;font-size:15px;letter-spacing:.22em;text-transform:uppercase;color:var(--brass)}
h1{font-family:"Big Shoulders Stencil Display","Big Shoulders Display",sans-serif;font-weight:800;font-size:clamp(48px,9vw,88px);line-height:.9;margin:14px 0 20px}
.hero p{font-size:19px;max-width:36em}
.thread{font-family:"Libre Caslon Text",serif;font-style:italic;color:var(--brass);margin-top:18px}
section.body{padding:48px 0}
h2{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:30px;line-height:1.05;text-transform:uppercase;letter-spacing:.02em;margin-bottom:10px}
.card{background:#fff;border:1px solid #CFC9B6;border-left:4px solid var(--red);padding:20px 22px;margin:18px 0 32px}
.card b{display:block;font-family:"Big Shoulders Display",sans-serif;letter-spacing:.14em;text-transform:uppercase;font-size:14px;color:var(--red);margin-bottom:4px}
form{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
form div{flex:1 1 200px}
input{width:100%;padding:13px 14px;border:1px solid #CFC9B6;font:inherit;background:#fff}
button{padding:13px 22px;border:0;background:var(--red);color:#fff;font:700 16px "Public Sans",sans-serif;cursor:pointer}
.hp{position:absolute;left:-5000px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.fine{font-size:14px;color:var(--muted);margin-top:10px}
footer{border-top:1px solid #CFC9B6;padding:24px 0 40px;font-size:14px;color:var(--muted)}
"""

def page(title, kind, fallback, slug):
    t = html.escape(title) if title else "War on Comfort"
    lead = (f"The {kind} videos for <b>{t}</b> are still being filmed. When they&rsquo;re ready, this page is where you&rsquo;ll watch them "
            "and enter the access code from your book.") if title else \
           "The session videos for our books are still being filmed. When they&rsquo;re ready, this page is where you&rsquo;ll watch them and enter the access code from your book."
    fb = f'<div class="card"><b>Meeting before the videos are ready?</b>{fallback}</div>' if fallback else ""
    canon = f"https://waroncomfort.org/watch/{slug + '/' if slug else ''}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Videos coming soon | {t}</title>
<meta name="description" content="Session videos for {t} are coming soon.">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#3D4429">
{icon}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}
<style>{CSS}</style>
</head>
<body>
<main>
  <section class="hero"><div class="wrap">
    <p class="eyebrow">{t if title else "War on Comfort"} &middot; Videos</p>
    <h1>Videos coming soon</h1>
    <p>{lead}</p>
    <p class="thread">Every hard thing is one more step toward depending on Jesus for everything.</p>
  </div></section>
  <section class="body"><div class="wrap">
    <h2>You can start without them</h2>
    <p>Everything you need for this week is already in your book.</p>
    {fb}
    <h2>Get a note when they&rsquo;re ready</h2>
    <p>Leave your email and we&rsquo;ll let you know the day the videos go live.</p>
    {form}
    <p class="notice" id="mc-notice" role="status" aria-live="polite"></p>
    <p class="fine">Occasional updates only when something launches. No spam. Unsubscribe anytime.</p>
  </div></section>
</main>
<footer><div class="wrap"><a href="/">waroncomfort.org</a> &middot; <a href="mailto:hello@waroncomfort.org">hello@waroncomfort.org</a></div></footer>
{script}
</body>
</html>
"""

os.makedirs(os.path.join(HERE, "watch"), exist_ok=True)
open(os.path.join(HERE, "watch", "index.html"), "w").write(page("", "session", "", ""))
for slug, (title, kind, fb) in BOOKS.items():
    d = os.path.join(HERE, "watch", slug); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(title, kind, fb, slug))
print("wrote watch pages:", ["watch/"] + [f"watch/{s}/" for s in BOOKS])
