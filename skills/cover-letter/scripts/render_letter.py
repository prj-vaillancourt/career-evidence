#!/usr/bin/env python3
"""Render a cover-letter Markdown file (cover-letter-md/1) to a one-page PDF
that matches the resume-format layout. The header (name, credentials, headline,
contact line) is taken from the matching resume Markdown file.

Usage: render_letter.py LETTER.md RESUME.md OUT.pdf
"""
import re, sys, datetime
from xml.sax.saxutils import escape
import yaml
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

FONT_DIR = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('Carlito', FONT_DIR + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Carlito-Bold', FONT_DIR + 'Carlito-Bold.ttf'))
addMapping('Carlito', 0, 0, 'Carlito')
addMapping('Carlito', 1, 0, 'Carlito-Bold')

NAVY = HexColor('#1F3A68')
GREY = HexColor('#666666')


def split_front_matter(path):
    text = open(path, encoding='utf-8').read()
    if not text.startswith('---'):
        sys.exit(f'{path}: missing front matter')
    _, fm, body = text.split('---', 2)
    return yaml.safe_load(fm) or {}, body


def typographic(s):
    return s.replace("'", "’")


def strip_url(u):
    return re.sub(r'^https?://(www\.)?', '', str(u)).rstrip('/')


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    letter_md, resume_md, out = sys.argv[1:]
    fm, body = split_front_matter(letter_md)
    rfm, _ = split_front_matter(resume_md)

    text = open(letter_md, encoding='utf-8').read() + open(resume_md, encoding='utf-8').read()
    leftovers = re.findall(r'\[[^\]\n]{1,40}\]', text)
    if leftovers:
        sys.exit('Placeholders left: ' + ', '.join(sorted(set(leftovers))))

    for key in ('date', 'recipient', 'subject'):
        if key not in fm:
            sys.exit(f'{letter_md}: front matter needs "{key}"')

    date = fm['date']
    if isinstance(date, str):
        date = datetime.date.fromisoformat(date)
    date_text = f'{date:%B} {date.day}, {date.year}'

    h_name = ParagraphStyle('name', fontName='Carlito-Bold', fontSize=24, leading=28, textColor=NAVY)
    h_line = ParagraphStyle('headline', fontName='Carlito', fontSize=12, leading=15)
    contact = ParagraphStyle('contact', fontName='Carlito', fontSize=9, leading=12, textColor=GREY)
    body_s = ParagraphStyle('body', fontName='Carlito', fontSize=11, leading=15, spaceAfter=9)

    c = rfm.get('contact', {})
    parts = []
    for key in ('location', 'email', 'phone', 'linkedin', 'github'):
        if key not in c:
            continue
        v = str(c[key])
        if key in ('linkedin', 'github'):
            href = v if v.startswith('http') else 'https://' + v
            parts.append(f'<link href="{escape(href)}">{escape(strip_url(v))}</link>')
        else:
            parts.append(escape(v))

    name = rfm['name'] + (f", {rfm['credentials']}" if rfm.get('credentials') else '')
    story = [
        Paragraph(escape(name), h_name),
        Paragraph(escape(rfm.get('headline', '')).replace('|', '&nbsp;|&nbsp;'), h_line),
        Paragraph(' · '.join(parts), contact),
        Spacer(1, 4), HRFlowable(width='100%', thickness=0.6, color=NAVY), Spacer(1, 14),
        Paragraph(date_text, body_s),
        Paragraph(escape(typographic(fm['recipient'])), body_s),
        Paragraph('<b>Re: ' + escape(typographic(fm['subject'])) + '</b>', body_s),
    ]
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    for para in [p.strip() for p in body.strip().split('\n\n') if p.strip()]:
        story.append(Paragraph(escape(typographic(para)).replace('\n', '<br/>'), body_s))

    SimpleDocTemplate(out, pagesize=letter, leftMargin=.85 * inch, rightMargin=.85 * inch,
                      topMargin=.7 * inch, bottomMargin=.75 * inch,
                      title=f"Cover letter, {rfm['name']}").build(story)
    print('Wrote', out)


if __name__ == '__main__':
    main()
