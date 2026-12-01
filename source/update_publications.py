#!/usr/bin/env python3
"""Update the static publication markup after editing publications.json."""
from pathlib import Path
from html import escape
import json

root = Path(__file__).resolve().parent.parent
source = Path(__file__).parent / 'publications.json'
index = root / 'docs' / 'index.html'
parts = []
for group in json.loads(source.read_text()):
    g = escape(group['id'])
    parts.append(f'<section class="publication-group" id="{g}" data-group="{g}" aria-labelledby="{g}-title">')
    parts.append(f'  <h3 class="group-title" id="{g}-title">{escape(group["title"])}</h3>')
    parts.append('  <div class="papers">')
    for paper in group['papers']:
        name = escape(paper['title'])
        links = paper.get('links', {})
        title = f'<a href="{escape(links["Paper"], quote=True)}" target="_blank" rel="noopener noreferrer">{name}</a>' if links.get('Paper') else name
        parts.append('    <article class="paper">')
        if paper.get('thumbnail'):
            thumb = escape(paper['thumbnail'], quote=True)
            alt = escape(paper.get('thumbnail_alt', paper['title']), quote=True)
            img = f'<img src="{thumb}" width="640" height="400" loading="lazy" decoding="async" alt="{alt}">'
            destination = links.get('Project') or links.get('Paper')
            if destination:
                parts.append(f'      <a class="paper-thumbnail" href="{escape(destination, quote=True)}" target="_blank" rel="noopener noreferrer" aria-label="Preview: {escape(paper["title"], quote=True)}">{img}</a>')
            else:
                parts.append(f'      <div class="paper-thumbnail">{img}</div>')
        parts.append(f'      <div class="paper-content"><h4>{title}</h4>')
        if paper.get('authors'):
            authors = escape(paper['authors']).replace('Yi Gu', '<strong>Yi Gu</strong>')
            parts.append(f'        <p class="paper-authors">{authors}</p>')
        if paper.get('meta') or links:
            parts.append('        <div class="paper-info">')
            if paper.get('meta'):
                parts.append(f'          <span class="paper-meta">{escape(paper["meta"])}</span>')
            if links:
                parts.append('          <div class="paper-links">')
                for label, url in links.items():
                    parts.append(f'            <a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer" aria-label="{escape(label+": "+paper["title"], quote=True)}">{escape(label)}</a>')
                parts.append('          </div>')
            parts.append('        </div>')
        parts.append('      </div>')
        parts.append('    </article>')
    parts.append('  </div></section>')
html = index.read_text()
start = '<!-- PUBLICATIONS_START -->'
end = '<!-- PUBLICATIONS_END -->'
left, remaining = html.split(start, 1)
_, right = remaining.split(end, 1)
index.write_text(left + start + '\n      ' + '\n      '.join(parts) + '\n      ' + end + right)
