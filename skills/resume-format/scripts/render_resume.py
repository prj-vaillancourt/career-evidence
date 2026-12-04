#!/usr/bin/env python3
"""Render a resume-md/1 Markdown resume into the user's approved two-page PDF layout.

Usage: python3 render_resume.py INPUT.md OUTPUT.pdf [--include-familiar]

Content comes only from INPUT.md. Layout is fixed (see SKILL.md). The script refuses
to render if any square-bracket placeholder such as [email] is left in the file.
"""
import re
import sys
from xml.sax.saxutils import escape

import yaml
from reportlab.lib.colors import HexColor
from reportlab.lib.fonts import addMapping
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, KeepTogether, NextPageTemplate,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)
from reportlab.platypus.flowables import HRFlowable

# ---------- fonts ----------
FONT_DIRS = ["/usr/share/fonts/truetype/crosextra/", "/usr/share/fonts/truetype/carlito/",
             "/usr/share/fonts/carlito/"]


def register_fonts():
    import os
    files = {"Carlito": "Carlito-Regular.ttf", "Carlito-Bold": "Carlito-Bold.ttf",
             "Carlito-Italic": "Carlito-Italic.ttf", "Carlito-BoldItalic": "Carlito-BoldItalic.ttf"}
    for d in FONT_DIRS:
        if all(os.path.exists(d + f) for f in files.values()):
            for name, f in files.items():
                pdfmetrics.registerFont(TTFont(name, d + f))
            addMapping("Carlito", 0, 0, "Carlito")
            addMapping("Carlito", 1, 0, "Carlito-Bold")
            addMapping("Carlito", 0, 1, "Carlito-Italic")
            addMapping("Carlito", 1, 1, "Carlito-BoldItalic")
            return
    sys.exit("Carlito font not found. Install fonts-crosextra-carlito (metric-compatible with Calibri).")


# ---------- layout constants (the approved design) ----------
NAVY = HexColor("#1F3A68")
GREY = HexColor("#666666")
INK = HexColor("#111111")
W, H = letter
LM = RM = 0.85 * inch
TOP, BOTTOM = 0.7 * inch, 0.75 * inch
CW = W - LM - RM

ST = {}


def styles():
    ST["name"] = ParagraphStyle("name", fontName="Carlito-Bold", fontSize=24, leading=28, textColor=NAVY)
    ST["head"] = ParagraphStyle("head", fontName="Carlito", fontSize=12, leading=15, textColor=INK)
    ST["contact"] = ParagraphStyle("contact", fontName="Carlito", fontSize=9, leading=12, textColor=GREY)
    ST["sec"] = ParagraphStyle("sec", fontName="Carlito-Bold", fontSize=11.5, leading=14, textColor=NAVY,
                               spaceBefore=10, spaceAfter=1, keepWithNext=1)
    ST["body"] = ParagraphStyle("body", fontName="Carlito", fontSize=10, leading=13.4, textColor=INK)
    ST["skill"] = ParagraphStyle("skill", parent=ST["body"], leftIndent=12)
    ST["job"] = ParagraphStyle("job", fontName="Carlito-Bold", fontSize=10, leading=13.4, textColor=INK)
    ST["date"] = ParagraphStyle("date", fontName="Carlito", fontSize=10, leading=14, textColor=GREY,
                                alignment=2)
    ST["sub"] = ParagraphStyle("sub", fontName="Carlito-Italic", fontSize=10, leading=13.5,
                               textColor=GREY, leftIndent=6, keepWithNext=1)
    ST["bul"] = ParagraphStyle("bul", parent=ST["body"], leftIndent=19, bulletIndent=8, bulletFontSize=8)


# ---------- text helpers ----------
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def typo(s):
    """Plain text -> escaped markup with typographic apostrophes and dashes."""
    s = escape(s.strip())
    s = re.sub(r"(\w)'(\w)", "\\1\u2019\\2", s)
    s = re.sub(r"(\w)'(\s|$)", "\\1\u2019\\2", s)
    return s


def fmt_point(p):
    p = p.strip()
    if p.lower() == "present":
        return "Present"
    m = re.fullmatch(r"(\d{4})-(\d{2})", p)
    if m:
        return f"{MONTHS[int(m.group(2)) - 1]} {m.group(1)}"
    return p


def fmt_range(r, compact=False):
    """'2016-04 to 2026-11' -> 'Apr 2016 – Nov 2026'. compact=True shortens same-year ranges."""
    parts = [x.strip() for x in r.split(" to ")]
    if len(parts) != 2:
        return fmt_point(r)
    a, b = parts
    if compact and a[:4] == b[:4]:
        if not re.fullmatch(r"\d{4}-\d{2}", a):
            return a[:4]
        return f"{fmt_point(a).split()[0]} \u2013 {fmt_point(b)}"
    return f"{fmt_point(a)} \u2013 {fmt_point(b)}"


def display_url(u):
    return re.sub(r"^https?://(www\.)?", "", u.strip()).rstrip("/")


def lower_first(s):
    if len(s) > 1 and s[0].isupper() and not s[1].isupper():
        return s[0].lower() + s[1:]
    return s


# ---------- parsing ----------
def parse(md):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", md, re.S)
    if not m:
        sys.exit("No front matter found: expected a resume-md/1 file.")
    front = yaml.safe_load(m.group(1))
    body = m.group(2)
    sections = {}
    current = None
    for line in body.splitlines():
        h = re.match(r"^## (.+)$", line)
        if h:
            current = h.group(1).strip()
            sections[current] = []
        elif current:
            sections[current].append(line)
    return front, sections


def bullets(lines):
    return [l[2:].strip() for l in lines if l.startswith("- ")]


def parse_experience(lines):
    jobs, job, sub = [], None, None
    for line in lines:
        if line.startswith("### "):
            job = {"employer": line[4:].strip(), "meta": {}, "roles": [], "groups": []}
            jobs.append(job)
            sub = None
            in_roles = False
            continue
        if job is None:
            continue
        if line.startswith("#### "):
            sub = {"title": line[5:].strip(), "bullets": []}
            job["groups"].append(sub)
            in_roles = False
            continue
        rm = re.match(r"^  - (.+)$", line)
        if rm and in_roles:
            job["roles"].append(rm.group(1).strip())
            continue
        km = re.match(r"^- (title|dates|location|note|roles):\s*(.*)$", line)
        if km and not job["groups"] and sub is None and not any(g["bullets"] for g in job["groups"]):
            key, val = km.group(1), km.group(2).strip()
            if key == "roles":
                in_roles = True
            else:
                job["meta"][key] = val
                in_roles = False
            continue
        if line.startswith("- "):
            in_roles = False
            if sub is None:
                sub = {"title": None, "bullets": []}
                job["groups"].append(sub)
            sub["bullets"].append(line[2:].strip())
    return jobs


# ---------- building ----------
def section(title):
    # heading and rule carry keepWithNext, so a section heading never sits alone at a page bottom
    rule = HRFlowable(width="100%", thickness=0.8, color=NAVY, spaceBefore=1, spaceAfter=5)
    rule.keepWithNext = 1
    return [Paragraph(escape(title.upper()), ST["sec"]), rule]


def blist(items):
    return [Paragraph(i, ST["bul"], bulletText="\u2022") for i in items]


def job_line(left, right):
    t = Table([[Paragraph(left, ST["job"]), Paragraph(right, ST["date"])]],
              colWidths=[CW * 0.7, CW * 0.3])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("VALIGN", (0, 0), (-1, -1), "BOTTOM")]))
    return t


def build(front, sec, include_familiar):
    story = []
    name = front.get("name", "")
    cred = front.get("credentials")
    story.append(Paragraph(typo(name + (f", {cred}" if cred else "")), ST["name"]))
    if front.get("headline"):
        hl = " &nbsp;|&nbsp; ".join(typo(p) for p in front["headline"].split("|"))
        story.append(Paragraph(hl, ST["head"]))
    contact = front.get("contact") or {}
    bits = []
    for key, val in contact.items():
        if not val:
            continue
        if key in ("linkedin", "github", "website"):
            url = val if val.startswith("http") else "https://" + val
            bits.append(f'<link href="{escape(url)}">{escape(display_url(val))}</link>')
        else:
            bits.append(escape(str(val)))
    if bits:
        story.append(Paragraph(" &nbsp;\u00b7&nbsp; ".join(bits), ST["contact"]))
    story.append(Spacer(1, 4))

    if "Summary" in sec:
        text = " ".join(l.strip() for l in sec["Summary"] if l.strip())
        story += section("Summary") + [Paragraph(typo(text), ST["body"])]

    if "Core Skills" in sec:
        story += section("Core Skills")
        for item in bullets(sec["Core Skills"]):
            label, _, rest = item.partition(":")
            if label.strip().lower() == "familiar with" and not include_familiar:
                continue
            story.append(Paragraph(f"<b>{typo(label)}:</b> {typo(rest)}", ST["skill"]))

    if "Experience" in sec:
        story += section("Experience")
        for job in parse_experience(sec["Experience"]):
            meta = job["meta"]
            emp = typo(job["employer"])
            if meta.get("note"):
                emp += f' <font name="Carlito" color="#444444">({typo(meta["note"])})</font>'
            left = emp + (f" &nbsp;\u2014&nbsp; {typo(meta['title'])}" if meta.get("title") else "")
            right = fmt_range(meta.get("dates", ""))
            if meta.get("location"):
                right = escape(meta["location"]) + " &nbsp;\u00b7&nbsp; " + right
            head = [job_line(left, right)]
            if job["roles"]:
                roles = []
                for r in job["roles"]:
                    t, _, d = r.partition("|")
                    roles.append(f"{typo(t)}, {fmt_range(d)}")
                head.append(Paragraph(" &nbsp;\u00b7&nbsp; ".join(roles), ST["sub"]))
            flow = []
            for g in job["groups"]:
                if g["title"]:
                    flow.append(Paragraph(typo(g["title"]), ST["sub"]))
                flow += blist([typo(b) for b in g["bullets"]])
            total = sum(len(g["bullets"]) for g in job["groups"])
            if total <= 3:
                story.append(KeepTogether(head + flow))
            else:
                # keep the heading with its first lines so it never sits alone at a page bottom
                story.append(KeepTogether(head + flow[:2]))
                story += flow[2:]

    if "Earlier Experience" in sec:
        story += section("Earlier Experience")
        items = []
        for b in bullets(sec["Earlier Experience"]):
            p = [x.strip() for x in b.split("|")]
            if len(p) >= 4:
                items.append(f"<b>{typo(p[0])}</b>, {typo(p[1])} ({fmt_range(p[2], compact=True)}): "
                             f"{typo(lower_first(p[3]))}")
            else:
                items.append(typo(b))
        story += blist(items)

    edu = []
    for name_ in ("Education", "Credentials"):
        for b in bullets(sec.get(name_, [])):
            p = [x.strip() for x in b.split("|")]
            if len(p) == 2 and "," in p[1]:
                edu.append(f"{typo(p[0])}: {typo(p[1])}")
            else:
                edu.append(", ".join(typo(x) for x in p))
    for b in bullets(sec.get("Languages", [])):
        edu.append(f"Languages: {typo(b)}")
    if edu:
        title = "Education and Credentials" if "Credentials" in sec else "Education"
        story += section(title) + blist(edu)

    if "Projects" in sec:
        items = []
        for b in bullets(sec["Projects"]):
            n, _, d = b.partition("|")
            n = n.strip().replace(" - ", " \u2013 ")
            items.append(f"<b>{typo(n)}:</b> {typo(d.strip())}" if d else typo(b))
        story += section("Projects") + blist(items)

    if "Volunteer Experience" in sec:
        items = []
        for b in bullets(sec["Volunteer Experience"]):
            p = [x.strip() for x in b.split("|")]
            if len(p) >= 4:
                items.append(f"<b>{typo(p[0])}</b>, {typo(p[1])} ({fmt_range(p[2], compact=True)}): "
                             f"{typo(lower_first(p[3]))}")
            else:
                items.append(typo(b))
        story += section("Volunteer Experience") + blist(items)
    return story


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    src, out = args
    include_familiar = "--include-familiar" in sys.argv
    md = open(src, encoding="utf-8").read()
    holes = sorted(set(re.findall(r"\[[^\]\n]{1,40}\]", md)))
    if holes:
        sys.exit("Placeholders still in the resume, fill them first: " + ", ".join(holes))
    front, sec = parse(md)
    register_fonts()
    styles()
    story = build(front, sec, include_familiar)
    name = front.get("name", "")

    def footer(c, d):
        c.saveState()
        c.setFont("Carlito", 9)
        c.setFillColor(GREY)
        c.drawRightString(W - RM, 0.5 * inch, f"{name} \u2014 page {d.page}")
        c.restoreState()

    doc = BaseDocTemplate(out, pagesize=letter, leftMargin=LM, rightMargin=RM, topMargin=TOP,
                          bottomMargin=BOTTOM, title=f"{name} - Resume", author=name)
    fr = Frame(LM, BOTTOM, CW, H - TOP - BOTTOM, leftPadding=0, rightPadding=0, topPadding=0,
               bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="first", frames=[fr]),
                          PageTemplate(id="later", frames=[fr], onPage=footer)])
    doc.build([NextPageTemplate("later")] + story)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
