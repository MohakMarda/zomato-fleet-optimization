#!/usr/bin/env python3
"""
Hyperlocal Delivery Fleet Optimization — Exact PowerPoint & PDF Companion
Mirrors `index.html` 1-to-1 in aesthetic, palette, typography, and visuals:
  - World:      Nocturnal Bengaluru Dispatch Map (#0B1017) + Warm Drafting Stone (#F6F5F0)
                + Crisp Editorial Paper (#FFFFFF)
  - Palette:    Signal Vermilion (#D13B2E) + Calm Flow Teal (#1D6F63) + Deep Navy (#162B40)
  - Typography: Georgia (Editorial Serif display), Artifakt Element / Helvetica Neue (Sans),
                SFNSMono (tabular numeric telemetry). Zero eyebrows, zero bento cards, zero slop.
  - Hybrid Architecture:
      * 100% natively editable PowerPoint headlines, prose, tables, hairlines & footers
      * Exact 2x Retina visual widgets captured directly from the index.html simulator engine
        (live Bengaluru dispatch maps at 18:00 & 20:00, 17-hr deadhead river, surge curve,
         shadow-price bars, 7-day forecaster, 3-state partner phone mockup, 20-week roadmap,
         28-day switchback calendar, and CFO waterfall bridge).
"""
import io
import json
import os
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

from PIL import Image
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader

# Register verified macOS TTF fonts (all confirmed native ₹, →, ≥, ≤ support)
pdfmetrics.registerFont(TTFont("Serif", "/System/Library/Fonts/Supplemental/Georgia.ttf"))
pdfmetrics.registerFont(TTFont("SerifBold", "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"))
pdfmetrics.registerFont(TTFont("SerifItalic", "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"))
pdfmetrics.registerFont(TTFont("Sans", "/Library/Fonts/Artifakt Element Regular.ttf"))
pdfmetrics.registerFont(TTFont("SansBold", "/Library/Fonts/Artifakt Element Bold.ttf"))
pdfmetrics.registerFont(TTFont("SansItalic", "/Library/Fonts/Artifakt Element Italic.ttf"))
pdfmetrics.registerFont(TTFont("Mono", "/System/Library/Fonts/SFNSMono.ttf"))

W_IN, H_IN, PT, EMU = 13.333, 7.5, 72.0, 914400
M_L, M_R = 0.64, 0.64
CONTENT_W = W_IN - M_L - M_R

# Exact Palette from presentation.html
C_NIGHT = "#0B1017"
C_NIGHT_SURFACE = "#121923"
C_NIGHT_LINE = "#232F3E"
C_NIGHT_INK = "#F1F5F9"
C_NIGHT_MUTED = "#94A3B8"
C_CORAL_LIGHT = "#F08074"
C_TEAL_LIGHT = "#5EEAD4"

C_STONE = "#F6F5F0"
C_PAPER = "#FFFFFF"
C_INK = "#14171A"
C_MUTED = "#4B5563"
C_SUBTLE = "#6B7280"
C_RULE = "#D8D6CE"
C_SIGNAL = "#D13B2E"
C_SIGNAL_SOFT = "#FCECE9"
C_TEAL = "#1D6F63"
C_TEAL_SOFT = "#E8F4F1"
C_NAVY = "#162B40"

CHROME_BIN = "/Users/mohakmarda/Library/Caches/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-mac-arm64/chrome-headless-shell"
ASSET_CACHE = "/Users/mohakmarda/.gemini/antigravity/brain/9ee70651-e144-4a8a-8578-d07e7e1cba4f/scratch/ppt_assets"


def hex_raw(h):
    return h.lstrip("#").upper()


def to_emu(x):
    return int(round(x * EMU))


def wrap_lines(text, font_name, font_size, max_w_pt):
    out = []
    for para in text.split("\n"):
        if not para.strip():
            out.append("")
            continue
        cur = ""
        for w in para.split(" "):
            cand = w if not cur else f"{cur} {w}"
            if pdfmetrics.stringWidth(cand, font_name, font_size) <= max_w_pt:
                cur = cand
            else:
                if cur:
                    out.append(cur)
                cur = w
        if cur:
            out.append(cur)
    return out


class VisualStoryDeck:
    def __init__(self, pdf_path, pptx_path, total_slides=10):
        self.pdf_path = pdf_path
        self.pptx_path = pptx_path
        self.total_slides = total_slides
        self.pdf = rl_canvas.Canvas(pdf_path, pagesize=(W_IN * PT, H_IN * PT))
        self.pdf.setTitle("Why Bengaluru Delivery Fleets Stall at 7 PM — Fleet Optimization Deck")
        self.slides_xml, self.slides_rels, self.slide_bg = [], [], []
        self.media_files = {}
        self.cur_shapes = self.cur_rels = None
        self.shape_id, self.img_counter = 10, 0

    def new_slide(self, bg=C_PAPER):
        if self.cur_shapes is not None:
            self.pdf.showPage()
        self.cur_shapes, self.cur_rels = [], []
        self.slides_xml.append(self.cur_shapes)
        self.slides_rels.append(self.cur_rels)
        self.slide_bg.append(bg)
        self.pdf.setFillColor(HexColor(bg))
        self.pdf.rect(0, 0, W_IN * PT, H_IN * PT, fill=1, stroke=0)

    def _nid(self):
        self.shape_id += 1
        return self.shape_id

    def _py(self, y, h=0):
        return (H_IN - y - h) * PT

    def rect(self, x, y, w, h, fill=None, stroke=None, stroke_w=0.75, radius=0.0):
        self.pdf.saveState()
        if fill:
            self.pdf.setFillColor(HexColor(fill))
        if stroke:
            self.pdf.setStrokeColor(HexColor(stroke))
            self.pdf.setLineWidth(stroke_w)
        if radius > 0:
            self.pdf.roundRect(x * PT, self._py(y, h), w * PT, h * PT, radius * PT,
                               fill=1 if fill else 0, stroke=1 if stroke else 0)
        else:
            self.pdf.rect(x * PT, self._py(y, h), w * PT, h * PT,
                          fill=1 if fill else 0, stroke=1 if stroke else 0)
        self.pdf.restoreState()

        sid = self._nid()
        fxml = f'<a:solidFill><a:srgbClr val="{hex_raw(fill)}"/></a:solidFill>' if fill else "<a:noFill/>"
        lxml = f'<a:ln w="{int(round(stroke_w * 12700))}"><a:solidFill><a:srgbClr val="{hex_raw(stroke)}"/></a:solidFill></a:ln>' if stroke else "<a:ln><a:noFill/></a:ln>"
        prst = "roundRect" if radius > 0 else "rect"
        av = '<a:avLst><a:gd name="adj" fmla="val 6500"/></a:avLst>' if radius > 0 else "<a:avLst/>"
        self.cur_shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="Rect{sid}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{to_emu(x)}" y="{to_emu(y)}"/><a:ext cx="{to_emu(w)}" cy="{to_emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{prst}">{av}</a:prstGeom>{fxml}{lxml}</p:spPr></p:sp>'
        )

    def rule(self, x1, y1, x2, y2, color=C_RULE, width=0.8):
        self.pdf.saveState()
        self.pdf.setStrokeColor(HexColor(color))
        self.pdf.setLineWidth(width)
        self.pdf.line(x1 * PT, self._py(y1), x2 * PT, self._py(y2))
        self.pdf.restoreState()

        sid = self._nid()
        ox, oy = min(x1, x2), min(y1, y2)
        cx, cy = max(abs(x2 - x1), 0.001), max(abs(y2 - y1), 0.001)
        self.cur_shapes.append(
            f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{sid}" name="Rule{sid}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{to_emu(ox)}" y="{to_emu(oy)}"/><a:ext cx="{to_emu(cx)}" cy="{to_emu(cy)}"/></a:xfrm>'
            f'<a:prstGeom prst="line"><a:avLst/></a:prstGeom>'
            f'<a:ln w="{int(round(width * 12700))}"><a:solidFill><a:srgbClr val="{hex_raw(color)}"/></a:solidFill></a:ln></p:spPr></p:cxnSp>'
        )

    def text(self, x, y, w, h, txt, size=11, color=C_INK, font="sans", bold=False, italic=False,
             align="left", line_spacing=1.34, valign="top"):
        if font == "serif":
            rl_font = "SerifBold" if bold else ("SerifItalic" if italic else "Serif")
            ppt_font = "Georgia"
        elif font == "mono":
            rl_font = "Mono"
            ppt_font = "Menlo"
        else:
            rl_font = "SansBold" if bold else ("SansItalic" if italic else "Sans")
            ppt_font = "Helvetica Neue"

        lines = wrap_lines(txt, rl_font, size, w * PT)
        lh_pt = size * line_spacing
        total_h = len(lines) * lh_pt

        self.pdf.saveState()
        self.pdf.setFont(rl_font, size)
        self.pdf.setFillColor(HexColor(color))
        top_pt = self._py(y)
        if valign == "middle":
            start_y = top_pt - max(0, (h * PT - total_h) / 2.0) - size * 0.85
        else:
            start_y = top_pt - size * 0.85
        for idx, line in enumerate(lines):
            ly = start_y - idx * lh_pt
            if align == "center":
                self.pdf.drawCentredString((x + w / 2.0) * PT, ly, line)
            elif align == "right":
                self.pdf.drawRightString((x + w) * PT, ly, line)
            else:
                self.pdf.drawString(x * PT, ly, line)
        self.pdf.restoreState()

        sid = self._nid()
        algn = {"left": "l", "center": "ctr", "right": "r"}[align]
        anc = {"top": "t", "middle": "ctr", "bottom": "b"}[valign]
        b_attr = ' b="1"' if bold else ""
        i_attr = ' i="1"' if italic else ""
        paras = "".join(
            f'<a:p><a:pPr algn="{algn}"><a:lnSpc><a:spcPct val="{int(round(line_spacing * 100000))}"/></a:lnSpc></a:pPr>'
            f'<a:r><a:rPr lang="en-US" sz="{int(round(size * 100))}"{b_attr}{i_attr} dirty="0">'
            f'<a:solidFill><a:srgbClr val="{hex_raw(color)}"/></a:solidFill>'
            f'<a:latin typeface="{ppt_font}"/></a:rPr><a:t>{escape(p)}</a:t></a:r></a:p>'
            for p in txt.split("\n")
        )
        self.cur_shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="Txt{sid}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{to_emu(x)}" y="{to_emu(y)}"/><a:ext cx="{to_emu(w)}" cy="{to_emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anc}"/><a:lstStyle/>{paras}</p:txBody></p:sp>'
        )

    def image(self, png_path, x, y, max_w, max_h, align_x="left", align_y="top"):
        """Embed a crisp 2x Retina PNG preserving its exact aspect ratio inside (max_w, max_h)."""
        with Image.open(png_path) as im:
            iw, ih = im.size
        aspect = iw / float(ih)
        box_aspect = max_w / float(max_h)
        if aspect >= box_aspect:
            w = max_w
            h = max_w / aspect
        else:
            h = max_h
            w = max_h * aspect
        dx = x + (max_w - w) / 2.0 if align_x == "center" else (x + (max_w - w) if align_x == "right" else x)
        dy = y + (max_h - h) / 2.0 if align_y == "middle" else y

        with open(png_path, "rb") as f:
            png_bytes = f.read()

        self.pdf.drawImage(ImageReader(io.BytesIO(png_bytes)), dx * PT, self._py(dy, h),
                           width=w * PT, height=h * PT, mask="auto")

        self.img_counter += 1
        fname = f"media/image{self.img_counter}.png"
        self.media_files[fname] = png_bytes
        rid = f"rIdImg{self.img_counter}"
        self.cur_rels.append(
            f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../{fname}"/>'
        )
        sid = self._nid()
        self.cur_shapes.append(
            f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="Img{sid}"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>'
            f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
            f'<p:spPr><a:xfrm><a:off x="{to_emu(dx)}" y="{to_emu(dy)}"/><a:ext cx="{to_emu(w)}" cy="{to_emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'
        )

    def chap_header(self, title, subtitle="", dark=False, title_size=24.0):
        """Exact presentation.html editorial chapter header: Georgia display serif, zero eyebrow/kicker."""
        t_col = C_NIGHT_INK if dark else C_INK
        s_col = C_NIGHT_MUTED if dark else C_MUTED
        if subtitle:
            self.text(M_L, 0.44, 7.25, 1.05, title, size=title_size, color=t_col, font="serif", bold=False, line_spacing=1.12)
            self.text(M_L + 7.55, 0.50, CONTENT_W - 7.55, 0.96, subtitle, size=10.2, color=s_col, font="sans", line_spacing=1.42)
            self.rule(M_L, 1.54, W_IN - M_R, 1.54, color=C_NIGHT_LINE if dark else C_RULE, width=0.75)
        else:
            self.text(M_L, 0.44, CONTENT_W, 0.92, title, size=title_size, color=t_col, font="serif", bold=False, line_spacing=1.12)
            self.rule(M_L, 1.40, W_IN - M_R, 1.40, color=C_NIGHT_LINE if dark else C_RULE, width=0.75)

    def footer(self, source, slide_num, dark=False):
        rc = C_NIGHT_LINE if dark else C_RULE
        tc = C_NIGHT_MUTED if dark else C_SUBTLE
        self.rule(M_L, H_IN - 0.50, W_IN - M_R, H_IN - 0.50, color=rc, width=0.6)
        self.text(M_L, H_IN - 0.41, 10.6, 0.24, source, size=8.0, color=tc, font="sans")
        self.text(W_IN - M_R - 1.1, H_IN - 0.41, 1.1, 0.24, f"{slide_num} / {self.total_slides}",
                  size=8.2, color=tc, font="mono", align="right")

    def ed_table(self, x, y, w, col_ws, headers, rows, row_hs, row_fills=None, col_aligns=None,
                 col_fonts=None, fsz=9.4, dark=False):
        """Clean horizontal-rule editorial table matching presentation.html `table.ed-table`."""
        hh = 0.34
        self.rule(x, y + hh, x + w, y + hh, color=C_NIGHT_INK if dark else C_INK, width=1.2)
        cx = x
        for i, htxt in enumerate(headers):
            al = col_aligns[i] if col_aligns else "left"
            self.text(cx + 0.06, y + 0.06, col_ws[i] - 0.12, hh - 0.08, htxt,
                      size=8.6, color=C_NIGHT_MUTED if dark else C_SUBTLE, font="sans", bold=True, align=al, valign="middle")
            cx += col_ws[i]
        cy = y + hh
        for r_idx, r in enumerate(rows):
            rh = row_hs[r_idx]
            fill = row_fills[r_idx] if row_fills and row_fills[r_idx] else None
            if fill:
                self.rect(x, cy, w, rh, fill=fill)
            is_winner = (fill == C_TEAL_SOFT)
            is_delta = (fill == C_SIGNAL_SOFT)
            cx = x
            for c_idx, cell in enumerate(r):
                al = col_aligns[c_idx] if col_aligns else "left"
                ft = col_fonts[c_idx] if col_fonts else "sans"
                bold = (c_idx == 0) or is_winner or is_delta
                col = C_TEAL if is_winner else (C_SIGNAL if is_delta else (C_INK if c_idx == 0 else C_MUTED))
                if dark:
                    col = C_TEAL_LIGHT if is_winner else (C_CORAL_LIGHT if is_delta else (C_NIGHT_INK if c_idx == 0 else C_NIGHT_MUTED))
                self.text(cx + 0.06, cy + 0.06, col_ws[c_idx] - 0.12, rh - 0.10, str(cell),
                          size=fsz, color=col, font=ft, bold=bold, align=al, valign="middle", line_spacing=1.26)
                cx += col_ws[c_idx]
            cy += rh
            self.rule(x, cy, x + w, cy, color=C_NIGHT_LINE if dark else C_RULE, width=0.6)

    def save(self):
        self.pdf.save()
        n = len(self.slides_xml)
        with zipfile.ZipFile(self.pptx_path, "w", zipfile.ZIP_DEFLATED) as z:
            overrides = [
                '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
                '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
                '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
                '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
            ] + [f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>' for i in range(1, n + 1)]
            z.writestr("[Content_Types].xml",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                '<Default Extension="xml" ContentType="application/xml"/>'
                '<Default Extension="png" ContentType="image/png"/>' + "".join(overrides) + '</Types>')
            z.writestr("_rels/.rels",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
                '</Relationships>')
            sld_ids = "".join(f'<p:sldId id="{255 + i}" r:id="rIdS{i}"/>' for i in range(1, n + 1))
            z.writestr("ppt/presentation.xml",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
                'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
                '<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rIdM1"/></p:sldMasterIdLst>'
                f'<p:sldIdLst>{sld_ids}</p:sldIdLst>'
                f'<p:sldSz cx="{to_emu(W_IN)}" cy="{to_emu(H_IN)}"/>'
                '<p:notesSz cx="6858000" cy="9144000"/></p:presentation>')
            pres_rels = ['<Relationship Id="rIdM1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'] + [
                f'<Relationship Id="rIdS{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>' for i in range(1, n + 1)
            ]
            z.writestr("ppt/_rels/presentation.xml.rels",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(pres_rels) + '</Relationships>')
            z.writestr("ppt/slideMasters/slideMaster1.xml",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
                '<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/></p:spTree></p:cSld>'
                '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
                '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rIdL1"/></p:sldLayoutIdLst></p:sldMaster>')
            z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rIdL1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
                '<Relationship Id="rIdT1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>'
                '</Relationships>')
            z.writestr("ppt/slideLayouts/slideLayout1.xml",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank">'
                '<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/></p:spTree></p:cSld></p:sldLayout>')
            z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rIdM1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>'
                '</Relationships>')
            z.writestr("ppt/theme/theme1.xml",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="BengaluruDispatchEditorial">'
                '<a:themeElements><a:clrScheme name="BengaluruDispatch">'
                '<a:dk1><a:srgbClr val="14171A"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1>'
                '<a:dk2><a:srgbClr val="0B1017"/></a:dk2><a:lt2><a:srgbClr val="F6F5F0"/></a:lt2>'
                '<a:accent1><a:srgbClr val="D13B2E"/></a:accent1><a:accent2><a:srgbClr val="1D6F63"/></a:accent2>'
                '<a:accent3><a:srgbClr val="162B40"/></a:accent3><a:accent4><a:srgbClr val="4B5563"/></a:accent4>'
                '<a:accent5><a:srgbClr val="94A3B8"/></a:accent5><a:accent6><a:srgbClr val="F08074"/></a:accent6>'
                '<a:hlink><a:srgbClr val="1D6F63"/></a:hlink><a:folHlink><a:srgbClr val="162B40"/></a:folHlink>'
                '</a:clrScheme><a:fontScheme name="Editorial">'
                '<a:majorFont><a:latin typeface="Georgia"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont>'
                '<a:minorFont><a:latin typeface="Helvetica Neue"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont>'
                '</a:fontScheme><a:fmtScheme name="Clean"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>'
                '<a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>'
                '<a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>'
                '<a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>'
                '</a:fmtScheme></a:themeElements></a:theme>')

            for fname, b in self.media_files.items():
                z.writestr(f"ppt/{fname}", b)
            for idx, (shapes, rels, bg) in enumerate(zip(self.slides_xml, self.slides_rels, self.slide_bg), 1):
                z.writestr(f"ppt/slides/slide{idx}.xml",
                    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                    '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
                    'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
                    f'<p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="{hex_raw(bg)}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
                    '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/>'
                    + "".join(shapes) + '</p:spTree></p:cSld></p:sld>')
                all_rels = ['<Relationship Id="rIdL1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'] + rels
                z.writestr(f"ppt/slides/_rels/slide{idx}.xml.rels",
                    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(all_rels) + '</Relationships>')


def ensure_waterfall_polished():
    """Re-snap chart_waterfall.png with crisp single-line bottom rollup strip."""
    wf_html = """
    <div style="width:580px; height:405px; background:#F6F5F0; border:1px solid rgba(20,23,26,0.12); border-radius:12px; padding:24px 26px; display:flex; flex-direction:column; justify-content:space-between; font-family:-apple-system,BlinkMacSystemFont,'Helvetica Neue',sans-serif;">
      <div>
        <div style="font-size:15.5px; font-weight:700; color:#14171A;">Conservative CFO unit-economics waterfall (annualized ₹ Cr)</div>
        <div style="font-size:12px; color:#6B7280; margin-top:3px;">Top-8 Metros (180 zones) · 0.70× Base realization · +₹30.8 Cr incremental NOV</div>
        <div style="font-family:Georgia,serif; font-size:32px; font-weight:700; color:#1D6F63; margin-top:8px;">₹8.01 Cr/yr <span style="font-family:-apple-system,sans-serif; font-size:13px; font-weight:500; color:#6B7280;">net CM1 (Range: ₹5.72–₹10.30 Cr)</span></div>
      </div>
      <svg viewBox="0 0 528 212" width="528" height="212" style="display:block;">
        <line x1="20" y1="168" x2="508" y2="168" stroke="rgba(20,23,26,0.16)" stroke-width="1.2"/>
        <rect x="44" y="123" width="84" height="45" rx="4" fill="#162B40"/>
        <text x="86" y="115" text-anchor="middle" font-family="Menlo,monospace" font-size="12" font-weight="700" fill="#162B40">+₹2.93 Cr</text>
        <text x="86" y="186" text-anchor="middle" font-size="11.5" font-weight="600" fill="#14171A">Recovered</text>
        <text x="86" y="201" text-anchor="middle" font-size="11" fill="#6B7280">Orders</text>
        <line x1="128" y1="123" x2="164" y2="123" stroke="rgba(20,23,26,0.22)" stroke-dasharray="3,3"/>
        <rect x="164" y="33" width="84" height="90" rx="4" fill="#2C5278"/>
        <text x="206" y="25" text-anchor="middle" font-family="Menlo,monospace" font-size="12" font-weight="700" fill="#2C5278">+₹5.85 Cr</text>
        <text x="206" y="186" text-anchor="middle" font-size="11.5" font-weight="600" fill="#14171A">Saved</text>
        <text x="206" y="201" text-anchor="middle" font-size="11" fill="#6B7280">Deadhead</text>
        <line x1="248" y1="33" x2="284" y2="33" stroke="rgba(20,23,26,0.22)" stroke-dasharray="3,3"/>
        <rect x="284" y="33" width="84" height="12" rx="3" fill="#D13B2E"/>
        <text x="326" y="25" text-anchor="middle" font-family="Menlo,monospace" font-size="12" font-weight="700" fill="#D13B2E">-₹0.77 Cr</text>
        <text x="326" y="186" text-anchor="middle" font-size="11.5" font-weight="600" fill="#14171A">100% MILP</text>
        <text x="326" y="201" text-anchor="middle" font-size="11" fill="#6B7280">Bonuses (₹35)</text>
        <line x1="368" y1="45" x2="404" y2="45" stroke="rgba(20,23,26,0.22)" stroke-dasharray="3,3"/>
        <rect x="404" y="45" width="84" height="123" rx="4" fill="#1D6F63"/>
        <text x="446" y="36" text-anchor="middle" font-family="Menlo,monospace" font-size="12.5" font-weight="700" fill="#1D6F63">₹8.01 Cr</text>
        <text x="446" y="186" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1D6F63">Net Annual</text>
        <text x="446" y="201" text-anchor="middle" font-size="11" fill="#1D6F63">CM1 (Base)</text>
      </svg>
      <div style="display:flex; justify-content:space-between; align-items:center; padding-top:11px; border-top:1px solid rgba(20,23,26,0.12); font-size:11px; white-space:nowrap;">
        <div><span style="color:#6B7280;">Pilot (6z):</span> <strong style="font-family:Menlo,monospace; color:#14171A;">₹10,450/d</strong></div>
        <div><span style="color:#6B7280;">Bengaluru (30z):</span> <strong style="font-family:Menlo,monospace; color:#14171A;">₹1.33 Cr/yr</strong></div>
        <div><span style="color:#6B7280;">8 Metros (180z):</span> <strong style="font-family:Menlo,monospace; color:#1D6F63;">₹8.01 Cr/yr</strong></div>
      </div>
    </div>
    """
    html_p = os.path.join(ASSET_CACHE, "chart_waterfall.html")
    png_p = os.path.join(ASSET_CACHE, "chart_waterfall.png")
    with open(html_p, "w") as f:
        f.write(f"<!DOCTYPE html><html><head><meta charset='UTF-8'><style>*{{margin:0;padding:0;box-sizing:border-box;}}body{{width:580px;height:405px;background:#FFFFFF;overflow:hidden;}}</style></head><body>{wf_html}</body></html>")
    subprocess.run([
        CHROME_BIN, "--headless=new", "--no-sandbox", "--disable-gpu",
        "--window-size=580,405", "--force-device-scale-factor=2",
        "--virtual-time-budget=800", f"--screenshot={png_p}", f"file://{html_p}"
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    res = json.load(open(os.path.join(base, "outputs", "simulation_results.json")))
    os.makedirs(os.path.join(base, "deck"), exist_ok=True)
    pdf_path = os.path.join(base, "deck", "zomato-fleet-optimization-deck.pdf")
    pptx_path = os.path.join(base, "deck", "zomato-fleet-optimization-deck.pptx")

    ensure_waterfall_polished()
    asset = lambda name: os.path.join(ASSET_CACHE, f"{name}.png")

    d = VisualStoryDeck(pdf_path, pptx_path, total_slides=10)

    # =========================================================================
    # SLIDE 1 — NOCTURNAL HERO COVER (EXACT MIRROR OF ACT I)
    # =========================================================================
    d.new_slide(bg=C_NIGHT)
    # Top quiet brand dot & title matching presentation.html topbar
    d.rect(M_L, 0.44, 0.10, 0.10, fill=C_SIGNAL, radius=0.05)
    d.text(M_L + 0.18, 0.39, 4.4, 0.22, "Bengaluru Hyperlocal Fleet Optimization",
           size=10.5, color=C_NIGHT_INK, font="sans", bold=True)
    d.rule(0, 0.76, W_IN, 0.76, color=C_NIGHT_LINE, width=0.6)

    # Left Editorial Column
    d.text(M_L, 1.18, 4.35, 1.40, "Why Bengaluru\ndelivery fleets\nstall at",
           size=34.0, color=C_PAPER, font="serif", bold=False, line_spacing=1.08)
    d.text(M_L + 1.56, 2.26, 2.40, 0.56, "7 PM",
           size=35.0, color=C_CORAL_LIGHT, font="serif", italic=False)
    d.text(M_L, 3.06, 4.35, 1.48,
           "Hyperlocal platforms don't run out of riders at dinner—residential pools in Whitefield get traffic-locked out of Koramangala once 19:00 congestion hits 59 minutes. Moving surplus riders once at 18:00 off-peak protects dinner fulfillment and slashes wasted transit.",
           size=10.8, color=C_NIGHT_MUTED, font="sans", line_spacing=1.48)

    # Clean 3-stat telemetry strip (zero cards, hairline divider)
    d.rule(M_L, 4.80, M_L + 4.30, 4.80, color=C_NIGHT_LINE, width=0.8)
    kpis = [
        ("+14.1 pp", "1.35× dinner lift", C_TEAL_LIGHT),
        ("-88.7%", "Deadhead cut", C_TEAL_LIGHT),
        ("₹8.01 Cr", "Top-8 Metro CM1", C_CORAL_LIGHT),
    ]
    for i, (val, lbl, col) in enumerate(kpis):
        kx = M_L + i * 1.46
        d.text(kx, 4.98, 1.40, 0.38, val, size=18.5, color=col, font="mono", bold=True)
        d.text(kx, 5.40, 1.40, 0.24, lbl, size=8.8, color=C_NIGHT_MUTED, font="sans")

    d.text(M_L, 6.08, 4.35, 0.65,
           "Exact 17-Hour Coupled MILP · Seasonal Forecaster · Switchback A/B & CFO P&L\nMohak Narayan Marda  ·  Product Management Portfolio",
           size=8.8, color=C_NIGHT_MUTED, font="sans", line_spacing=1.45)

    # Right Live Bengaluru 18:00 Pre-Staging Dispatch Map (Exact 2x Retina capture)
    d.image(asset("map_1800_milp"), 5.26, 0.96, 7.45, 5.72, align_x="right", align_y="middle")
    d.footer("Driven by exact integer network-flow matrices (outputs/simulation_results.json, seed = 42, 0% MILP gap)  ·  Eternal Ltd. FY26 margin anchors", 1, dark=True)

    # =========================================================================
    # SLIDE 2 — 20:00 DINNER LOCK-OUT SHOWDOWN (GREEDY CHAOS vs. COUPLED MILP)
    # =========================================================================
    d.new_slide(bg=C_NIGHT)
    d.chap_header(
        "At 20:00, Whitefield locks out at 59.4 minutes — Greedy panics while Coupled MILP stays calm",
        "Under 1.35× rain/IPL dinner surge, reactive dispatch pings riders across gridlock every hour. Pre-staging once at 18:00 eliminates all 20:00 relocations.",
        dark=True, title_size=22.0
    )

    # Left: Greedy 20:00
    d.text(M_L, 1.72, 5.85, 0.28, "Greedy Reactive Dispatch @ 20:00 (1.35× Surge)",
           size=11.5, color=C_CORAL_LIGHT, font="sans", bold=True)
    d.text(M_L, 2.00, 5.85, 0.22, "78.9% dinner · 78 unmet @ 20:00 · 9,140 min/day deadhead",
           size=9.2, color=C_NIGHT_MUTED, font="mono")
    d.image(asset("map_2000_greedy"), M_L, 2.30, 5.88, 4.35, align_x="left", align_y="top")

    # Right: Coupled MILP 20:00
    rx = M_L + 6.18
    d.text(rx, 1.72, 5.85, 0.28, "Multi-Period Coupled MILP @ 20:00 (Pre-Staged at 18:00)",
           size=11.5, color=C_TEAL_LIGHT, font="sans", bold=True)
    d.text(rx, 2.00, 5.85, 0.22, "93.0% dinner (+14.1 pp) · 0 peak moves · 1,032 min/day (-88.7%)",
           size=9.2, color=C_NIGHT_MUTED, font="mono")
    d.image(asset("map_2000_milp"), rx, 2.30, 5.88, 4.35, align_x="left", align_y="top")

    d.footer("Source: Live 20:00 solver state snapshots from outputs/simulation_results.json (1.35× surge day, 3,157 total orders, 48-min max single-hop cap)", 2, dark=True)

    # =========================================================================
    # SLIDE 3 — ACT II-A: THE 17-HOUR DEADHEAD RIVER (WARM STONE)
    # =========================================================================
    d.new_slide(bg=C_STONE)
    d.chap_header(
        "Reactive dispatch burns 9× more deadhead because riders ping-pong after gridlock hits",
        "Platforms already ship rider heatmaps and peak surge—yet reactive hourly dispatch collapses on rain and IPL evenings. Pre-staging once at 18:00 eliminates hourly depot resets.",
        dark=False, title_size=22.5
    )

    d.image(asset("chart_river"), M_L, 1.74, CONTENT_W, 3.74, align_x="center", align_y="top")

    # Clean 3-column typographic takeaway strip below chart (zero cards!)
    d.rule(M_L, 5.66, W_IN - M_R, 5.66, color=C_RULE, width=0.8)
    river_notes = [
        ("1.0× Normal day (-83.1% travel)",
         "Coupled MILP achieves 100.0% fulfillment with 599 min deadhead vs. 3,553m (Greedy) and 4,947m (Single-Hour LP)."),
        ("1.35× Surge day (-88.7% travel)",
         "Eliminating hourly home-depot resets cuts deadhead from 9,140m (Greedy) and 9,859m (LP) down to 1,032m."),
        ("Zero 20:00 panic relocations",
         "Single-Hour LP fires 22 frantic cross-city trips at 20:00 peak traffic; Coupled MILP requires 0 dinner-peak moves."),
    ]
    cw3 = (CONTENT_W - 0.56) / 3.0
    for i, (h, b) in enumerate(river_notes):
        nx = M_L + i * (cw3 + 0.28)
        d.text(nx, 5.82, cw3, 0.26, h, size=10.5, color=C_TEAL if i == 1 else C_INK, font="sans", bold=True)
        d.text(nx, 6.10, cw3, 0.72, b, size=9.2, color=C_MUTED, font="sans", line_spacing=1.36)

    d.footer("Source: 17-hour intraday deadhead profiles (07:00–23:00), outputs/simulation_results.json (seed = 42, 1.35× peak congestion factor)", 3)

    # =========================================================================
    # SLIDE 4 — ACT II-B: SURGE STRESS-TEST & 4-WAY SOLVER BENCHMARK (WARM STONE)
    # =========================================================================
    d.new_slide(bg=C_STONE)
    d.chap_header(
        "Coupled MILP protects dinner fulfillment from 1.00× normal days through 1.75× extreme surges",
        "Static, Greedy, and Single-Hour LP all break once 1.35× congestion locks out Whitefield → Koramangala. Coupled MILP preserves fulfillment while slashing transit.",
        dark=False, title_size=22.5
    )

    # Left: Exact Surge Stress-Test Curve SVG
    d.image(asset("chart_surge"), M_L, 1.80, 6.62, 4.72, align_x="left", align_y="top")

    # Right: Native Editable 4-Way Solver Benchmark Table
    tx = M_L + 6.92
    tw = CONTENT_W - 6.92
    d.text(tx, 1.82, tw, 0.38, "Four-way solver benchmark", size=18.5, color=C_INK, font="serif")
    d.text(tx, 2.24, tw, 0.56,
           "Evaluated on identical 1.35× surge demand (3,157 orders) with identical 48-min max hop constraint.",
           size=9.5, color=C_MUTED, font="sans", line_spacing=1.38)

    d.ed_table(
        tx, 2.94, tw, [1.85, 1.12, 1.12, 1.04],
        ["Strategy", "1.35× Dinner", "Deadhead", "Unmet"],
        [
            ["Static (no realloc)", "62.2%", "0 m", "890"],
            ["Greedy nearest", "78.9%", "9,140 m", "310"],
            ["Single-hour LP", "80.6%", "9,859 m", "256"],
            ["Coupled MILP", "93.0%", "1,032 m", "124"],
            ["Lift vs. Greedy", "+14.1 pp", "-88.7%", "-186"],
        ],
        row_hs=[0.44, 0.44, 0.44, 0.48, 0.48],
        row_fills=[None, None, None, C_TEAL_SOFT, C_SIGNAL_SOFT],
        col_aligns=["left", "right", "right", "right"],
        col_fonts=["sans", "mono", "mono", "mono"],
        fsz=9.6
    )

    d.text(tx, 5.74, tw, 0.84,
           "Even at 1.75× extreme demand (4,093 orders), Coupled MILP holds 84.2% full-day fulfillment vs. 77.2% Greedy (+7.0 pp) and 62.0% Static (+22.2 pp).",
           size=9.2, color=C_MUTED, font="sans", line_spacing=1.42)

    d.footer("Source: 5-point surge sweep (1.00×–1.75×) & 4-way exact solver benchmark, outputs/simulation_results.json", 4)

    # =========================================================================
    # SLIDE 5 — ACT III: SHADOW-PRICE ROI & 7-DAY FORECASTER (CRISP PAPER)
    # =========================================================================
    d.new_slide(bg=C_PAPER)
    d.chap_header(
        "Koramangala yields 53% more marginal value per rider than Whitefield — enabled by 3.4% MAPE forecasting",
        "Exact finite-difference LP duals prove where every rupee of incentive budget belongs, while seasonal day-of-week OLS cuts forecast error by 71%.",
        dark=False, title_size=21.5
    )

    d.image(asset("chart_shadow"), M_L, 1.84, 5.88, 4.78, align_x="left", align_y="top")
    d.image(asset("chart_forecast"), M_L + 6.17, 1.84, 5.88, 4.78, align_x="right", align_y="top")

    d.text(M_L, 6.08, CONTENT_W, 0.56,
           "Operational takeaway: Target 18:00 bonus budgets strictly to top shadow-price corridors (Koramangala ₹228/d, HSR ₹217/d, BTM ₹215/d) triggered by the Seasonal OLS demand signal—eliminating flat city-wide spray incentives.",
           size=9.6, color=C_INK, font="sans", line_spacing=1.40)

    d.footer("Source: Finite-difference dual perturbation (+1 rider, 18:00–21:00) & 35-day walk-forward forecast holdout (Days 29–35), outputs/simulation_results.json", 5)

    # =========================================================================
    # SLIDE 6 — ACT IV-A: PARTNER APP PROTOTYPE (ALL 3 LIVE STATES · WARM STONE)
    # =========================================================================
    d.new_slide(bg=C_STONE)
    d.chap_header(
        "An optimization engine fails on day two if one slow evening breaks rider trust",
        "Three live partner-app states designed before launch: opt-in 18:00 missions with zero decline penalty, unconditional ₹35 forecast-miss payouts, and quiet anti-spoofing holds.",
        dark=False, title_size=22.5
    )

    d.image(asset("phone_3states"), M_L, 1.68, CONTENT_W, 4.32, align_x="center", align_y="top")

    # Crisp editable state labels directly beneath each of the 3 phones
    phone_caps = [
        ("1. Opt-In 18:00 Pre-Staging Offer", "Clear ₹35 arrival guarantee on an off-peak 44m route; declining carries zero acceptance-rate penalty."),
        ("2. Forecast Miss Protection (0 Orders)", "Auto-credits ₹35 unconditionally at minute 15 and elevates the partner to Tier-1 dispatch priority for 30 min."),
        ("3. Anti-Spoofing Telemetry Guardrail", "Flags impossible GPS jumps (>120 km/h) and enforces ≥4 km origin + ≥20-min geofence dwell automatically."),
    ]
    pw3 = (CONTENT_W - 0.84) / 3.0
    for i, (ph, pb) in enumerate(phone_caps):
        px = M_L + 0.42 + i * (pw3 + 0.14)
        d.text(px, 6.14, pw3 - 0.12, 0.22, ph, size=9.6, color=C_TEAL if i == 1 else (C_SIGNAL if i == 2 else C_INK), font="sans", bold=True)
        d.text(px, 6.38, pw3 - 0.12, 0.48, pb, size=8.5, color=C_MUTED, font="sans", line_spacing=1.30)

    d.footer("Source: Partner App Gherkin Acceptance Criteria & interactive prototype specs, docs/pm-case-study.md", 6)

    # =========================================================================
    # SLIDE 7 — ACT IV-B: EDGE-STATE ENGINEERING & 20-WEEK SEQUENCE (CRISP PAPER)
    # =========================================================================
    d.new_slide(bg=C_PAPER)
    d.chap_header(
        "Three fail-closed edge states and a disciplined 20-week engineering sequence precede metro rollout",
        "Every failure mode is resolved at the dispatch and payout layer before scaling from the 6-zone Bengaluru pilot to Top-8 Metros.",
        dark=False, title_size=22.0
    )

    d.text(M_L, 1.72, CONTENT_W, 0.28, "Three edge states engineered before launch (Gherkin fail-closed specs)",
           size=11.0, color=C_INK, font="sans", bold=True)

    d.ed_table(
        M_L, 2.06, CONTENT_W, [2.70, 5.95, 3.40],
        ["Failure / edge state", "Fail-closed product & engineering behavior", "Primary metric protected"],
        [
            ["Forecast miss\n(0 orders in 15 min)",
             "Auto-credit the promised ₹35 unconditionally at minute 15 and elevate the partner to Tier-1 dispatch priority for 30 minutes.",
             "Next-day mission opt-in rate & partner trust"],
            ["Sudden rain or\nrider log-offs",
             "Rolling 15-min MILP re-solve detects live supply drop and smoothly activates multi-order batching plus capped surge (≤₹55).",
             "Customer ETA & dinner fulfillment floor"],
            ["GPS spoofing /\nborder camping",
             "Require origin ≥4 km from hub, ≥20-min continuous geofence dwell (or ≥1 completed order), and flag velocity jumps >120 km/h.",
             "Incentive leakage & P&L budget cap"],
        ],
        row_hs=[0.66, 0.66, 0.66],
        row_fills=[None, C_STONE, None],
        col_aligns=["left", "left", "left"],
        col_fonts=["sans", "sans", "sans"],
        fsz=9.5
    )

    d.image(asset("chart_roadmap"), M_L, 4.56, CONTENT_W, 2.22, align_x="center", align_y="top")
    d.footer("Source: Engineering scope, milestone gates & Gherkin edge-state contracts, docs/pm-case-study.md", 7)

    # =========================================================================
    # SLIDE 8 — ACT V-A: 28-DAY SWITCHBACK & GUARDRAILS (WARM STONE)
    # =========================================================================
    d.new_slide(bg=C_STONE)
    d.chap_header(
        "Validate with a 28-day Time-Zone Switchback — user-level A/B breaks on shared rider pools",
        "Alternating city-wide 2-hour dinner blocks with 30-minute washouts isolates true marketplace lift without rider-pool spillover (SUTVA violation).",
        dark=False, title_size=22.0
    )

    # Left: Exact 28-Day Switchback Calendar
    d.image(asset("chart_switchback"), M_L, 1.84, 6.42, 4.58, align_x="left", align_y="top")

    # Right: Non-Negotiable Guardrails Table + Statistical Power
    gx = M_L + 6.74
    gw = CONTENT_W - 6.74
    d.text(gx, 1.86, gw, 0.36, "Non-negotiable guardrails", size=18.5, color=C_INK, font="serif")
    d.text(gx, 2.26, gw, 0.44,
           "Launch halts automatically if any partner-welfare or unit-economics floor breaches.",
           size=9.5, color=C_MUTED, font="sans", line_spacing=1.35)

    d.ed_table(
        gx, 2.80, gw, [3.05, 2.26],
        ["Guardrail metric", "Hard Floor"],
        [
            ["Partner net earnings / hr", "≥ -2.0% vs Ctrl"],
            ["Partner log-off rate", "< +1.0 pp vs Ctrl"],
            ["Customer cancel rate", "< +0.3 pp vs Ctrl"],
            ["Net CM1 / order", "≥ Control"],
        ],
        row_hs=[0.48, 0.48, 0.48, 0.48],
        row_fills=[C_SIGNAL_SOFT, None, None, C_TEAL_SOFT],
        col_aligns=["left", "right"],
        col_fonts=["sans", "mono"],
        fsz=9.6
    )

    d.rule(gx, 5.26, gx + gw, 5.26, color=C_RULE, width=0.8)
    d.text(gx, 5.42, gw, 1.12,
           "Statistical power & kill-switch:\nPowered for +4.0 pp MDE at 80% power (two-sided p < 0.05) across 168 peak/lunch cluster blocks (84 Treatment / 84 Control), stratified by rain and Fri–Sun surge. Automated kill-switch pauses bonuses immediately if daily spend exceeds cap by >25%.",
           size=9.3, color=C_MUTED, font="sans", line_spacing=1.42)

    d.footer("Source: Switchback experimental design & power calculation, docs/pm-case-study.md", 8)

    # =========================================================================
    # SLIDE 9 — ACT V-B: CFO WATERFALL & SIX-MONTH PRE-MORTEM (CRISP PAPER)
    # =========================================================================
    d.new_slide(bg=C_PAPER)
    d.chap_header(
        "Charging 100% of proactive bonuses to the P&L still clears ₹8.01 Cr/yr net CM1 across Top-8 Metros",
        "Conservative CFO bridge assigns ₹0 bonus credit to Greedy, charges 100% of ₹35 pre-staging bonuses to MILP, and applies a 0.70× real-world haircut.",
        dark=False, title_size=21.5
    )

    # Left: Exact CFO Waterfall SVG
    d.image(asset("chart_waterfall"), M_L, 1.80, 6.08, 4.78, align_x="left", align_y="top")

    # Right: Six-Month Pre-Mortem (all 3 risks openly expanded — clean hairlines, zero cards)
    pmx = M_L + 6.42
    pmw = CONTENT_W - 6.42
    d.text(pmx, 1.82, pmw, 0.36, "Six-month pre-mortem", size=18.5, color=C_INK, font="serif")
    d.text(pmx, 2.20, pmw, 0.34, "Three concrete ways this rollout fails in production—and the fail-closed controls built into the spec.",
           size=9.4, color=C_MUTED, font="sans")

    risks = [
        ("1. Forecast miss erodes rider trust and kills opt-in",
         "Failure: Two slow Koramangala evenings with ₹0 orders convince gig riders the mission card lies; opt-in falls below 15%.",
         "Control: Unconditional ₹35 payout at 15-min dwell + Tier-1 dispatch priority + Seasonal OLS (3.4% MAPE) cutting over-forecasts 71%."),
        ("2. GPS spoofing and zone-border camping inflate subsidy burn",
         "Failure: Riders fake GPS coordinates or camp 200m outside boundaries to harvest ₹35 bonuses without relieving deficits.",
         "Control: Origin ≥4 km from target hub, ≥20-min dwell (or ≥1 order), >120 km/h velocity hold, and daily cap kill-switch (+25%)."),
        ("3. Long cross-city deadhead triggers next-week rider churn",
         "Failure: Repeated 40+ min unpaid repositioning trips exhaust riders and depress Week+1 active supply.",
         "Control: Hard 48-min single-hop ceiling, per-rider weekly cap (≤3 missions/wk), and Partner Earnings/Hr ≥ -2.0% guardrail."),
    ]
    ry = 2.74
    for title_r, fail_r, mit_r in risks:
        d.rule(pmx, ry, pmx + pmw, ry, color=C_RULE, width=0.8)
        d.text(pmx, ry + 0.12, pmw, 0.24, title_r, size=10.2, color=C_INK, font="sans", bold=True)
        d.text(pmx, ry + 0.38, pmw, 0.42, fail_r, size=8.8, color=C_SIGNAL, font="sans", line_spacing=1.32)
        d.text(pmx, ry + 0.80, pmw, 0.46, mit_r, size=8.8, color=C_MUTED, font="sans", line_spacing=1.32)
        ry += 1.36

    d.footer("Source: Conservative CFO sizing (75/25 normal/surge week, ₹385 NAOV, 5.31% EBITDA margin) & Pre-Mortem, outputs/simulation_results.json", 9)

    # =========================================================================
    # SLIDE 10 — NOCTURNAL CLOSING BOOKEND & REPRODUCIBILITY MANIFEST
    # =========================================================================
    d.new_slide(bg=C_NIGHT)
    d.rect(M_L, 0.48, 0.10, 0.10, fill=C_SIGNAL, radius=0.05)
    d.text(M_L + 0.18, 0.43, 5.0, 0.22, "Decision & Rollout Summary", size=10.5, color=C_NIGHT_INK, font="sans", bold=True)
    d.rule(0, 0.80, W_IN, 0.80, color=C_NIGHT_LINE, width=0.6)

    d.text(M_L, 1.18, 10.6, 1.10,
           "Pre-stage once at 18:00, protect rider trust,\nand compound ₹8.01 Cr/yr across Top-8 Metros",
           size=30.0, color=C_PAPER, font="serif", line_spacing=1.14)

    # 3 Scaling Stages across the middle band (clean nocturnal hairline columns)
    stages = [
        ("Stage 1 · Bengaluru Pilot (6 Zones)", "₹10,450 / day", "₹38.1L annualized CM1 · Validate +4.0 pp MDE & ≥25% rider opt-in via 28-day switchback"),
        ("Stage 2 · Full Bengaluru (30 Zones)", "₹1.33 Cr / yr", "₹5.14 Cr incremental NOV · Rolling 15-min MILP re-solve & automated rain kill-switch"),
        ("Stage 3 · Top-8 Metros (180 Zones)", "₹8.01 Cr / yr", "₹30.81 Cr incremental NOV (0.70× Base; ₹5.72–₹10.30 Cr Low–High sensitivity band)"),
    ]
    sw3 = (CONTENT_W - 0.64) / 3.0
    for i, (st_h, st_v, st_b) in enumerate(stages):
        sx = M_L + i * (sw3 + 0.32)
        d.rule(sx, 2.74, sx + sw3, 2.74, color=C_TEAL_LIGHT if i == 2 else C_NIGHT_LINE, width=1.5 if i == 2 else 0.8)
        d.text(sx, 2.90, sw3, 0.24, st_h, size=10.0, color=C_NIGHT_MUTED, font="sans", bold=True)
        d.text(sx, 3.24, sw3, 0.50, st_v, size=24.0, color=C_TEAL_LIGHT if i == 2 else C_PAPER, font="mono", bold=True)
        d.text(sx, 3.84, sw3, 0.92, st_b, size=9.4, color=C_NIGHT_MUTED, font="sans", line_spacing=1.42)

    # Bottom Epistemic Provenance & Companion Artifacts strip
    d.rect(M_L, 5.10, CONTENT_W, 1.56, fill=C_NIGHT_SURFACE, stroke=C_NIGHT_LINE, stroke_w=0.8, radius=0.10)
    d.text(M_L + 0.26, 5.28, 5.80, 0.24, "Epistemic Provenance & Reproducibility",
           size=10.2, color=C_PAPER, font="sans", bold=True)
    d.text(M_L + 0.26, 5.56, 5.80, 0.94,
           "All dispatch matrices, dual shadow prices, surge curves, and forecast errors are deterministically computed by src/milp_fleet_solver.py (seed = 42) on a simulated 6-zone Bengaluru network. Financial margin anchors (₹37,993 Cr Food Delivery NOV, 5.31% Adjusted EBITDA margin, ₹385 FY25 NAOV) come from audited Eternal Ltd. FY25–FY26 disclosures.",
           size=8.8, color=C_NIGHT_MUTED, font="sans", line_spacing=1.38)

    d.text(M_L + 6.40, 5.28, 5.40, 0.24, "Companion Artifacts in This Repository",
           size=10.2, color=C_PAPER, font="sans", bold=True)
    d.text(M_L + 6.40, 5.56, 5.40, 0.94,
           "• Interactive Visual Story & Live Simulator: index.html (GitHub Pages)\n• Written PM Case Study & Gherkin AC: docs/pm-case-study.md\n• Epistemic Evidence Log & Audit Trail: docs/evidence-and-methodology.md\n• Reproducible Exact Solver & Outputs: src/milp_fleet_solver.py  ·  outputs/simulation_results.json",
           size=8.8, color=C_NIGHT_MUTED, font="sans", line_spacing=1.44)

    d.footer("Zomato Hyperlocal Delivery Fleet Optimization  ·  github.com/MohakMarda/zomato-fleet-optimization", 10, dark=True)

    d.save()

    # Validate PPTX OOXML integrity
    with zipfile.ZipFile(pptx_path, "r") as z:
        names = z.namelist()
        for nm in names:
            if nm.endswith(".xml") or nm.endswith(".rels"):
                ET.fromstring(z.read(nm))
    print(f"SUCCESS -> {pdf_path} ({os.path.getsize(pdf_path):,} bytes)")
    print(f"SUCCESS -> {pptx_path} ({os.path.getsize(pptx_path):,} bytes, {len(names)} valid OOXML parts, 10 slides)")


if __name__ == "__main__":
    main()
