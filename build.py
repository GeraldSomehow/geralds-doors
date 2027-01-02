#!/usr/bin/env python3
import html,json,pathlib,shutil
R=pathlib.Path(__file__).parent
D=R/"dist"
HOME="https://home.geraldsomehow.workers.dev/"
def e(v):return html.escape(str(v),quote=True)
def shell(title,body):
 current = 'page' if title == 'Home' else 'location'
 return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} · Gerald's Doors</title><link rel="stylesheet" href="/styles.css"></head><body><header><a class="brand" href="/">GERALD <span>/ DOORS</span></a><nav aria-label="Site navigation"><a href="{HOME}">Gerald Home</a><a href="/" aria-current="{current}">Gerald’s Doors</a><a href="{HOME}about/">About</a></nav></header>{body}<footer class="site-footer"><div class="footer-identity"><span class="footer-brand"><strong>GERALD.</strong> <span class="footer-lime">BECAUSE CAT.</span></span></div><a class="footer-contact" href="{HOME}about/">About Gerald <span aria-hidden="true">↗</span></a><a class="studio-credit" href="https://studiomidknight.netlify.app/" aria-label="Visit Studio MidKnight"><img src="https://webcomic.geraldsomehow.workers.dev/branding/studio-midknight-logo.png" alt="" width="80" height="80" loading="lazy" decoding="async"><span>A Studio MidKnight production.</span></a></footer></body></html>"""
data=json.loads((R/"chapters.json").read_text())
if D.exists():shutil.rmtree(D)
D.mkdir()
shutil.copy2(R/"styles.css",D/"styles.css")
(D/"assets").mkdir()
shutil.copy2(R/"assets/doors-header.webp",D/"assets/doors-header.webp")
shutil.copy2(R/"assets/doors-theme.mp3",D/"assets/doors-theme.mp3")
lyrics=html.escape((R/"assets/doors-theme-lyrics.txt").read_text())
shutil.copy2(R/"assets/episode-one-prototype.mp3",D/"assets/episode-one-prototype.mp3")
shutil.copy2(R/"assets/episode-one-reader.js",D/"assets/episode-one-reader.js")
episode_lyrics=html.escape((R/"assets/episode-one-lyrics.txt").read_text(encoding="utf-8"))
shutil.copy2(R/"assets/into-the-darkness.mp3",D/"assets/into-the-darkness.mp3")
shutil.copy2(R/"assets/into-the-darkness-reader.js",D/"assets/into-the-darkness-reader.js")
darkness_lyrics=html.escape((R/"assets/into-the-darkness-lyrics.txt").read_text(encoding="utf-8"))
shutil.copy2(R/"assets/black-cherry-incident.mp3",D/"assets/black-cherry-incident.mp3")
shutil.copy2(R/"assets/black-cherry-incident-reader.js",D/"assets/black-cherry-incident-reader.js")
cherry_lyrics=html.escape((R/"assets/black-cherry-incident-lyrics.txt").read_text(encoding="utf-8"))
shutil.copy2(R/"assets/the-impossible-address.mp3",D/"assets/the-impossible-address.mp3")
shutil.copy2(R/"assets/the-impossible-address-reader.js",D/"assets/the-impossible-address-reader.js")
impossible_lyrics=html.escape((R/"assets/the-impossible-address-lyrics.txt").read_text(encoding="utf-8"))
shutil.copy2(R/"assets/the-last-frontier.mp3",D/"assets/the-last-frontier.mp3")
shutil.copy2(R/"assets/the-last-frontier-reader.js",D/"assets/the-last-frontier-reader.js")
frontier_lyrics=html.escape((R/"assets/the-last-frontier-lyrics.txt").read_text(encoding="utf-8"))
cards=[]
for ch in data["chapters"]:
 slug=ch["slug"];pages=ch["pages"];title=ch["title"];cover=ch["cover"]
 if not slug or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in slug) or not pages:raise ValueError("Invalid chapter")
 if cover!=pages[0]:raise ValueError("First reader image must be the cover")
 for path in set([cover]+pages):
  src=R/path
  if pathlib.PurePosixPath(path).is_absolute() or ".." in pathlib.PurePosixPath(path).parts or not src.is_file():raise ValueError("Invalid image path "+path)
  dest=D/path;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
 cards.append(f'<article class="saga-card graphic-novel-card"><a href="/chapters/{e(slug)}/1/"><img src="/{e(cover)}" alt="{e(title)} cover" loading="lazy" decoding="async"><div><h3>{e(title)}</h3><p>{len(pages)-1}-page story</p></div></a></article>')
 for position,img in enumerate(pages,1):
  is_cover=position==1
  label="Cover" if is_cover else f"Page {position-1} of {len(pages)-1}"
  prev=f"/chapters/{slug}/{position-1}/" if position>1 else "/"
  nxt=f"/chapters/{slug}/{position+1}/" if position<len(pages) else "/"
  next_label="Next page →" if position<len(pages) else "Back to Gerald's Doors →"
  prev_control='<span aria-hidden="true"></span>' if is_cover else f'<a href="{prev}">← Previous</a>'
  alt=f"{title}, cover" if is_cover else f"{title}, page {position-1}"
  body=f'<main class="reader"><p><a href="/">← All chapters</a> · {e(title)} · {e(label)}</p><img src="/{e(img)}" alt="{e(alt)}"><div class="paging">{prev_control}<a href="{nxt}">{next_label}</a></div></main>'
  if slug=="episode-one":
   player='<section class="series-theme episode-theme" aria-labelledby="episode-theme-title"><div class="theme-label"><p class="theme-eyebrow">Episode soundtrack · Prototype</p><h2 id="episode-theme-title">Chapter One: The Origin</h2></div><audio controls preload="none" aria-label="Episode One prototype soundtrack" src="/assets/episode-one-prototype.mp3"></audio><details class="theme-lyrics"><summary>View lyrics</summary><pre>' + episode_lyrics + '</pre></details></section>'
   body=body.replace('<main class="reader">','<main class="reader" data-continuous-reader="episode-one">',1).replace('</p><img','</p>'+player+'<img',1)
   body=body.replace('</main>','</main><script src="/assets/episode-one-reader.js" defer></script>',1)
  if slug=="into-the-darkness":
   player='<section class="series-theme episode-theme" aria-labelledby="episode-theme-title"><div class="theme-label"><p class="theme-eyebrow">Episode soundtrack</p><h2 id="episode-theme-title">Into the Darkness</h2></div><audio controls preload="none" aria-label="Into the Darkness soundtrack" src="/assets/into-the-darkness.mp3"></audio><details class="theme-lyrics"><summary>View lyrics</summary><pre>' + darkness_lyrics + '</pre></details></section>'
   body=body.replace('<main class="reader">','<main class="reader" data-continuous-reader="into-the-darkness">',1).replace('</p><img','</p>'+player+'<img',1)
   body=body.replace('</main>','</main><script src="/assets/into-the-darkness-reader.js" defer></script>',1)
  if slug=="black-cherry-incident":
   player='<section class="series-theme episode-theme" aria-labelledby="episode-theme-title"><div class="theme-label"><p class="theme-eyebrow">Episode soundtrack</p><h2 id="episode-theme-title">The Black Cherry Incident</h2></div><audio controls preload="none" aria-label="The Black Cherry Incident soundtrack" src="/assets/black-cherry-incident.mp3"></audio><details class="theme-lyrics"><summary>View lyrics</summary><pre>' + cherry_lyrics + '</pre></details></section>'
   body=body.replace('<main class="reader">','<main class="reader" data-continuous-reader="black-cherry-incident">',1).replace('</p><img','</p>'+player+'<img',1)
   body=body.replace('</main>','</main><script src="/assets/black-cherry-incident-reader.js" defer></script>',1)
  if slug=="the-impossible-address":
   player='<section class="series-theme episode-theme" aria-labelledby="episode-theme-title"><div class="theme-label"><p class="theme-eyebrow">Episode soundtrack</p><h2 id="episode-theme-title">The Impossible Address</h2></div><audio controls preload="none" aria-label="The Impossible Address soundtrack" src="/assets/the-impossible-address.mp3"></audio><details class="theme-lyrics"><summary>View lyrics</summary><pre>' + impossible_lyrics + '</pre></details></section>'
   body=body.replace('<main class="reader">','<main class="reader" data-continuous-reader="the-impossible-address">',1).replace('</p><img','</p>'+player+'<img',1)
   body=body.replace('</main>','</main><script src="/assets/the-impossible-address-reader.js" defer></script>',1)
  if slug=="the-last-frontier":
   player='<section class="series-theme episode-theme" aria-labelledby="episode-theme-title"><div class="theme-label"><p class="theme-eyebrow">Episode soundtrack</p><h2 id="episode-theme-title">The Last Frontier</h2></div><audio controls preload="none" aria-label="The Last Frontier soundtrack" src="/assets/the-last-frontier.mp3"></audio><details class="theme-lyrics"><summary>View lyrics</summary><pre>' + frontier_lyrics + '</pre></details></section>'
   body=body.replace('<main class="reader">','<main class="reader" data-continuous-reader="the-last-frontier">',1).replace('</p><img','</p>'+player+'<img',1)
   body=body.replace('</main>','</main><script src="/assets/the-last-frontier-reader.js" defer></script>',1)
  body=body.replace('</p>','</p>'+"<div class=\"reader-view\" role=\"group\" aria-label=\"Comic viewing mode\" hidden><button type=\"button\" data-fit=\"width\" aria-pressed=\"true\">Fit to Width</button><button type=\"button\" data-fit=\"page\" aria-pressed=\"false\">Fit to Page</button></div>",1).replace('</main>','</main>'+"<script>(()=>{const reader=document.querySelector('main.reader');const group=reader.querySelector('.reader-view');const buttons=group.querySelectorAll('button');let mode='width';try{if(localStorage.getItem('doors-reader-fit')==='page')mode='page'}catch{}function apply(){reader.dataset.fit=mode;buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.fit===mode)))}group.addEventListener('click',e=>{const b=e.target.closest('button[data-fit]');if(!b)return;mode=b.dataset.fit;apply();try{localStorage.setItem('doors-reader-fit',mode)}catch{}});apply();group.hidden=false})();</script>",1)
  target=D/"chapters"/slug/str(position);target.mkdir(parents=True,exist_ok=True);(target/"index.html").write_text(shell(title,body))
gallery="".join(cards) or '<p class="empty">Chapter previews will appear here when the first installment is ready.</p>'
body=f'<main><section class="hero"><img src="/assets/doors-header.webp" alt="Gerald’s Doors illustrated header"><div class="intro"><p class="eyebrow">A Gerald miniseries</p><h1>Gerald’s Doors</h1><p>Every door leads somewhere. Gerald has a habit of finding the wrong one.</p></div></section><section class="series-theme" aria-labelledby="series-theme-title"><div class="theme-label"><p class="theme-eyebrow">Official series theme</p><h2 id="series-theme-title">Gerald’s Doors</h2></div><audio controls preload="none" aria-label="Gerald’s Doors official series theme" src="/assets/doors-theme.mp3"></audio><details class="theme-lyrics"><summary>View lyrics</summary><pre>{lyrics}</pre></details></section><section class="collection archive-collection"><p class="eyebrow">Choose a door</p><h2>Chapters</h2><p>Select a title page to begin reading.</p><div class="saga-grid graphic-novel-grid">{gallery}</div></section></main>'
(D/"index.html").write_text(shell("Home",body))
print("Built",len(data["chapters"]),"chapters")
