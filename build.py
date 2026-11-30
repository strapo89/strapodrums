#!/usr/bin/env python3
"""Build the complete static page from the editable portfolio content file."""
from pathlib import Path
from html import escape
import json
import argparse

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path, default=ROOT / 'dist', help='Output folder for index.html (default: dist)')
DIST = parser.parse_args().output.resolve()
content = json.loads((ROOT / 'content.json').read_text(encoding='utf-8'))
profile = content['profile']
bands = content['bands']
def h(value): return escape(str(value), quote=True)
play = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l10-6.5z"/></svg>'
plus = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 5v14M5 12h14" stroke="currentColor" stroke-width="1.5"/></svg>'
pin = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M19 10c0 5-7 11-7 11S5 15 5 10a7 7 0 1 1 14 0Z" stroke="currentColor" stroke-width="1.5"/><circle cx="12" cy="10" r="2.5" stroke="currentColor" stroke-width="1.5"/></svg>'
sticks = '<svg viewBox="0 0 48 48" fill="none" aria-hidden="true"><path d="m10 38 25-27m-22 0 25 27" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path d="m32 12 5-5m-26 0 5 5" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>'
insta = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" stroke="currentColor" stroke-width="1.7"/><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.7"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
facebook = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 22v-9h3l.5-4H14V7c0-1.2.5-2 2-2h2V1.3A23 23 0 0 0 15 1c-3 0-5 1.8-5 5v3H7v4h3v9z"/></svg>'

def video_attrs(item, band):
    if not item['videoId']: return ''
    return f' data-video-id="{h(item["videoId"])}" data-video-title="{h(band["name"] + " — " + item["title"])}" data-video-mute="{str(item["mute"]).lower()}"'

def media_row(item, band):
    label = item['format'] + (f' · {item["year"]}' if item['year'] else '')
    action = 'Watch' if item['type'] == 'video' else 'Listen'
    # The two blurred source assets remain available in the content archive;
    # use a simple play mark instead of enlarging a blurred thumbnail.
    blurred = item['id'] in ('437689690', '437577938')
    art = f'<span class="media-symbol">{play}</span>' if blurred else f'<img src="{h(item["image"])}" width="48" height="48" alt="" loading="lazy" decoding="async">'
    return f'''<li><a class="media-row" href="{h(item['url'])}" target="_blank" rel="noopener noreferrer"{video_attrs(item,band)} data-content-id="{h(item['id'])}">
      {art}<span class="media-copy"><strong>{h(item['title'])}</strong><span>{h(label)}</span></span><span class="media-action">{action}</span>
    </a></li>'''

band_panels = []
for i, band in enumerate(bands[1:]):
    rows = ''.join(media_row(item, band) for item in band['media'])
    band_panels.append(f'''<details class="band-panel" id="{h(band['id'])}" {'open' if i == 0 else ''}>
      <summary><span class="band-identity"><img src="{h(band['image'])}" alt="" width="72" height="52" loading="lazy" decoding="async"><span>{h(band['name'])}</span></span><span class="band-location">{h(band['city'])}<small>{h(band['country'])}</small></span><span class="expand-icon">{plus}</span></summary>
      <div class="band-content"><div class="band-context"><img class="band-photo" src="{h(band['image'])}" width="900" height="506" alt="{h(band['name'])} band artwork" loading="lazy" decoding="async"><p>{h(band['description'])}</p><a class="text-link" href="{h(band['url'])}" target="_blank" rel="noopener noreferrer">Visit {h(band['name'])}</a></div><ul class="media-list">{rows}</ul></div>
    </details>''')

video_cards = []
for band in bands:
    for item in band['media']:
        if item['type'] != 'video': continue
        parts = item['title'].split(', ')
        title = parts[0]
        location = ', '.join(parts[1:])
        subtitle = location or (item['format'] + (f' · {item["year"]}' if item['year'] else ''))
        video_cards.append(f'''<article class="video-card" data-video-band="{h(band['id'])}"><a href="{h(item['url'])}" target="_blank" rel="noopener noreferrer"{video_attrs(item,band)}>
          <img src="{h(band['image'])}" alt="" width="900" height="506" loading="lazy" decoding="async" class="video-backdrop">
          <span class="video-band">{h(band['name'])}</span><h3>{h(title)}</h3><span class="video-bottom"><span>{h(subtitle)}</span><span class="play-disc">{play}<span class="sr-only">Play video</span></span></span>
        </a></article>''')

first_video = next(item for item in bands[1]['media'] if item['id'] == '437689690')
medea = bands[0]
html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#171916">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <title>strapodrums — Drummer portfolio | Prague, Montreal, Limassol</title>
  <meta name="description" content="Heavy-hitting drums, across borders. Explore MEDEA in Limassol, Dying of Thirst in Montreal, and the Prague years. Releases, music videos and live performances.">
  <meta property="og:type" content="website">
  <meta property="og:title" content="strapodrums — Heavy hits. Across borders.">
  <meta property="og:description" content="A drummer's journey from Prague to Montreal to Limassol. Bands, releases and live performances.">
  <meta name="twitter:card" content="summary">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/display.woff" as="font" type="font/woff" crossorigin>
  <link rel="preload" href="assets/fonts/sans-regular.woff" as="font" type="font/woff" crossorigin>
  <link rel="stylesheet" href="styles.css">
  <script src="app.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header id="site-header" class="site-header">
    <div class="container header-inner"><a class="wordmark" href="#top" aria-label="strapodrums home">{sticks}<span>strapo<span class="wordmark-light">drums</span></span></a>
      <button id="menu-toggle" class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu" hidden><span></span><span></span></button>
      <nav id="site-nav" aria-label="Main navigation"><a href="#bands">Bands</a><a href="#videos">Videos</a><a href="#contact">Contact</a><a class="nav-cta" href="{h(profile['instagram'])}" target="_blank" rel="noopener noreferrer">Let's talk</a></nav>
    </div>
  </header>
  <main id="main">
    <section class="hero" id="top" aria-labelledby="hero-title">
      <div class="container hero-grid"><div class="hero-copy"><p class="eyebrow">Drummer. Currently in Limassol, Cyprus.</p><h1 id="hero-title" aria-label="strapodrums">strapo<span>drums</span></h1><p class="hero-tagline">Heavy hits. Across borders.</p><p class="hero-description">From Prague to Montreal to Limassol.<br>A journey behind the kit, on stage and on record.</p><div class="hero-actions"><a class="button button-accent" href="{h(first_video['url'])}" target="_blank" rel="noopener noreferrer"{video_attrs(first_video,bands[1])}>{play}Watch me play</a><a class="button button-outline" href="#bands">Explore the bands</a></div><div class="hero-socials"><a href="{h(profile['instagram'])}" target="_blank" rel="noopener noreferrer">{insta}Instagram</a><a href="{h(profile['facebook'])}" target="_blank" rel="noopener noreferrer">{facebook}Facebook</a></div></div>
      <figure class="hero-photo"><img src="{h(profile['hero'])}" width="800" height="800" alt="The drummer behind strapodrums playing a live set" fetchpriority="high" decoding="async"><figcaption><span>Live. Loud. In the moment.</span>{sticks}</figcaption><span class="photo-edge" aria-hidden="true">Behind the kit</span></figure></div>
    </section>
    <div class="city-strip"><div class="container"><span>Prague <small>Czechia</small></span><span class="city-separator" aria-hidden="true">/</span><span>Montreal <small>Canada</small></span><span class="city-separator" aria-hidden="true">/</span><span>Limassol <small>Cyprus</small></span></div></div>
    <section class="current-section section-pad" aria-labelledby="current-title">
      <div class="container"><div class="section-heading"><div><p class="eyebrow">On drums, right now</p><h2 id="current-title">The next chapter.</h2></div><span class="section-aside">Same drive. New sound.</span></div>
      <div class="current-grid"><a class="medea-art" href="{h(medea['url'])}" target="_blank" rel="noopener noreferrer" aria-label="Listen to Sergio by MEDEA on Bandcamp"><img src="{h(medea['image'])}" width="1024" height="1024" alt="MEDEA artwork with classical figures, cypress trees and a golden flame" loading="lazy" decoding="async"></a><div class="current-copy"><span class="label-tag">Current band</span><h3>MEDEA</h3><p class="place">{pin}Limassol, Cyprus</p><p class="current-genre">Psychedelic stoner.<br>Desert rock.</p><div class="release-highlight"><span class="eyebrow">Featured track</span><h4>Sergio</h4><span class="muted">MEDEA · Bandcamp</span></div><a class="button button-accent" href="{h(medea['url'])}" target="_blank" rel="noopener noreferrer" data-content-id="medea-sergio">{play}Listen to Sergio</a></div></div></div>
    </section>
    <section class="bands-section section-pad" id="bands" aria-labelledby="bands-title"><div class="container"><div class="section-heading"><div><p class="eyebrow">The records. The rooms. The people.</p><h2 id="bands-title">The bands.</h2></div><p class="section-description">A collection of releases and performances.<br>Open a band to explore its music.</p></div><div class="band-collection">{''.join(band_panels)}</div></div></section>
    <section class="videos-section section-pad" id="videos" aria-labelledby="videos-title"><div class="container"><div class="section-heading"><div><p class="eyebrow">Press play</p><h2 id="videos-title">See it. Hear it.</h2></div><p class="section-description">Music videos and live sets.<br>From the stage to your speakers.</p></div><div class="video-toolbar"><div class="video-filters" role="group" aria-label="Filter videos by band"><button type="button" data-video-filter="all" aria-pressed="true">All videos</button><button type="button" data-video-filter="dying-of-thirst" aria-pressed="false">Dying of Thirst</button><button type="button" data-video-filter="st-mincer" aria-pressed="false">St. Mincer</button><button type="button" data-video-filter="straposfera" aria-pressed="false">Straposféra</button></div><p id="video-filter-status" class="video-count" role="status" aria-live="polite">8 videos</p></div><div class="video-grid">{''.join(video_cards)}</div></div></section>
    <section class="contact-section section-pad" id="contact" aria-labelledby="contact-title"><div class="container contact-grid"><div><p class="eyebrow">Bands. Sessions. Collaborations.</p><h2 id="contact-title">Let's make<br>some noise.</h2></div><div class="contact-copy"><p>Looking for a heavy-hitting drummer?<br>Got a band or a project in mind?<br>Drop me a DM. Let's talk.</p><div class="contact-links"><a class="button button-dark" href="{h(profile['instagram'])}" target="_blank" rel="noopener noreferrer">{insta}Message on Instagram</a><a class="text-link" href="{h(profile['facebook'])}" target="_blank" rel="noopener noreferrer">Find me on Facebook</a></div></div></div></section>
  </main>
  <footer class="site-footer"><div class="container"><a class="wordmark" href="#top">{sticks}<span>strapodrums</span></a><p>Prague. Montreal. Limassol.</p><span>© <span id="year">2026</span> strapodrums</span></div></footer>
  <dialog id="video-dialog" aria-labelledby="video-title"><div class="video-dialog-header"><div><p class="eyebrow">strapodrums / film room</p><h2 id="video-title">Live performance</h2></div><button id="video-close" type="button" aria-label="Close video"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18" stroke="currentColor" stroke-width="1.5"/></svg></button></div><div id="video-frame"></div><div class="video-dialog-footer"><span>Turn it up.</span><a id="video-external" href="{h(first_video['url'])}" target="_blank" rel="noopener noreferrer">Watch on YouTube</a></div></dialog>
</body>
</html>'''
DIST.mkdir(parents=True, exist_ok=True)
(DIST / 'index.html').write_text(html, encoding='utf-8')
(DIST / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#d7f36b"/><path d="m15 49 34-34M15 15l34 34" stroke="#171916" stroke-width="6" stroke-linecap="round"/></svg>')
(DIST / '.nojekyll').write_text('')
print('Built strapodrums with', len(bands), 'bands,', sum(len(b['media']) for b in bands), 'media entries and',len(video_cards),'videos.')
