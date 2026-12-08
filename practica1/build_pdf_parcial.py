#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el PDF del resumen del primer parcial a partir de resumen.md.

Uso:  PYTHONPATH=/home/user/.cache/pdfreader python3 build_pdf.py
"""
import os
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Frame,
                                KeepTogether, PageBreak, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'PARCIAL_SIMULACRO.md')
OUT = os.path.join(HERE, 'Parcial_Simulacro.pdf')

FDIR = '/usr/share/fonts/truetype/dejavu'
pdfmetrics.registerFont(TTFont('DJV', f'{FDIR}/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DJV-B', f'{FDIR}/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('DJM', f'{FDIR}/DejaVuSansMono.ttf'))
pdfmetrics.registerFont(TTFont('DJM-B', f'{FDIR}/DejaVuSansMono-Bold.ttf'))
pdfmetrics.registerFontFamily('DJV', normal='DJV', bold='DJV-B',
                              italic='DJV', boldItalic='DJV-B')

TEAL = colors.HexColor('#0d4f5c')
TEAL_D = colors.HexColor('#08323a')
TEAL_L = colors.HexColor('#e8f2f3')
GOLD = colors.HexColor('#d99a2b')
INK = colors.HexColor('#1b2430')
GREY = colors.HexColor('#6b7785')
LINE = colors.HexColor('#dfe6ea')
ZEBRA = colors.HexColor('#f4f8f9')
CODEBG = colors.HexColor('#f2f5f7')

W = A4[0] - 34 * mm

S = {
    'body': ParagraphStyle('body', fontName='DJV', fontSize=9.5, leading=14.2,
                           textColor=INK, spaceAfter=5, alignment=TA_LEFT),
    'li': ParagraphStyle('li', fontName='DJV', fontSize=9.5, leading=14,
                         textColor=INK, spaceAfter=2.5, leftIndent=11,
                         bulletIndent=3),
    'li2': ParagraphStyle('li2', fontName='DJV', fontSize=9.1, leading=13.2,
                          textColor=INK, spaceAfter=2, leftIndent=26,
                          bulletIndent=18),
    'h1': ParagraphStyle('h1', fontName='DJV-B', fontSize=17, leading=21,
                         textColor=TEAL_D, spaceBefore=13, spaceAfter=7),
    'h2': ParagraphStyle('h2', fontName='DJV-B', fontSize=12.4, leading=16,
                         textColor=TEAL_D, spaceBefore=10, spaceAfter=5),
    'h3': ParagraphStyle('h3', fontName='DJV-B', fontSize=10.3, leading=14,
                         textColor=TEAL, spaceBefore=8, spaceAfter=3),
    'quote': ParagraphStyle('quote', fontName='DJV', fontSize=9.5, leading=14.2,
                            textColor=colors.HexColor('#14383b')),
    'cell': ParagraphStyle('cell', fontName='DJV', fontSize=8.2, leading=11,
                           textColor=INK),
    'cellh': ParagraphStyle('cellh', fontName='DJV-B', fontSize=8.2,
                            leading=11, textColor=TEAL_D),
    'code': ParagraphStyle('code', fontName='DJM', fontSize=8.3, leading=11.6,
                           textColor=colors.HexColor('#10224a')),
    'title': ParagraphStyle('title', fontName='DJV-B', fontSize=21, leading=26,
                            textColor=colors.white),
    'subtitle': ParagraphStyle('subtitle', fontName='DJV', fontSize=10,
                               leading=14.6,
                               textColor=colors.HexColor('#d9edef')),
    'tag': ParagraphStyle('tag', fontName='DJV-B', fontSize=8.2, leading=11,
                          textColor=colors.HexColor('#d9edef')),
}


def inline(txt):
    """Markdown inline -> mini-HTML de ReportLab."""
    t = txt
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    # código
    t = re.sub(r'`([^`]+)`', r'<font name="DJM" color="#8a4b08">\1</font>', t)
    # negrita
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    # itálica simple
    t = re.sub(r'(?<![\*\w])\*([^\*\n]+?)\*(?![\*\w])', r'<i>\1</i>', t)
    # código inline con backticks ya tratado
    return t


def split_row(line):
    """Separa celdas respetando el escape \\|."""
    parts, buf, i = [], '', 0
    while i < len(line):
        ch = line[i]
        if ch == '\\' and i + 1 < len(line) and line[i + 1] == '|':
            buf += '|'
            i += 2
            continue
        if ch == '|':
            parts.append(buf)
            buf = ''
            i += 1
            continue
        buf += ch
        i += 1
    parts.append(buf)
    return [p.strip() for p in parts]


def is_table_sep(line):
    return bool(re.match(r'^\s*\|?[\s:\-|]+\|[\s:\-|]*$', line)) and '-' in line


def build_table(rows):
    header, body = rows[0], rows[1:]
    ncol = len(header)
    data = [[Paragraph(inline(c), S['cellh']) for c in header]]
    for r in body:
        r = (r + [''] * ncol)[:ncol]
        data.append([Paragraph(inline(c), S['cell']) for c in r])

    if ncol == 2:
        cw = [W * 0.38, W * 0.62]
    elif ncol == 3:
        cw = [W * 0.26, W * 0.46, W * 0.28]
    elif ncol == 4:
        cw = [W * 0.18, W * 0.28, W * 0.18, W * 0.36]
    else:
        cw = [W / ncol] * ncol

    t = Table(data, colWidths=cw, repeatRows=1, hAlign='LEFT')
    st = [
        ('BACKGROUND', (0, 0), (-1, 0), TEAL_L),
        ('TEXTCOLOR', (0, 0), (-1, 0), TEAL_D),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.4, LINE),
        ('LINEBELOW', (0, 0), (-1, 0), 0.9, TEAL),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            st.append(('BACKGROUND', (0, i), (-1, i), ZEBRA))
    t.setStyle(TableStyle(st))
    return t


def h1_block(txt):
    t = Table([[Paragraph(inline(txt), S['h1'])]], colWidths=[W], hAlign='LEFT')
    t.setStyle(TableStyle([
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LINEBELOW', (0, 0), (-1, -1), 1.6, TEAL),
    ]))
    return t


def quote_block(paras):
    t = Table([[Paragraph(inline(p), S['quote']) for p in paras[:1]]],
              colWidths=[W], hAlign='LEFT')
    inner = [Paragraph(inline(p), S['quote']) for p in paras]
    t = Table([[inner]], colWidths=[W], hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f2f8f9')),
        ('LINEBEFORE', (0, 0), (0, -1), 3, GOLD),
        ('LEFTPADDING', (0, 0), (-1, -1), 9),
        ('RIGHTPADDING', (0, 0), (-1, -1), 9),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))
    return t


def code_block(lines):
    t = Table([[[Paragraph(inline(l).replace(' ', '&nbsp;'), S['code'])
                 for l in lines]]], colWidths=[W], hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), CODEBG),
        ('BOX', (0, 0), (-1, -1), 0.4, LINE),
        ('LEFTPADDING', (0, 0), (-1, -1), 9),
        ('RIGHTPADDING', (0, 0), (-1, -1), 9),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))
    return t


def build():
    lines = open(SRC, encoding='utf-8').read().split('\n')
    story = []

    # ---------------- portada ----------------
    cover = Table([
        [Paragraph('SIMULACRO DE PARCIAL', S['tag'])],
        [Paragraph('Elementos de Análisis Matemático', S['title'])],
        [Paragraph('Elementos de Análisis Matemático — Primer parcial', S['subtitle'])],
        [Paragraph('Dos temas completos, con la estructura real del parcial. Reconstruido de la '
                   'clase de repaso del 18/09 y de la corrección del examen del 02/10.',
                   S['subtitle'])],
        [Paragraph('90 minutos por tema · Hoja de respuestas al final · Planilla de corrección',
                   S['subtitle'])],
    ], colWidths=[W])
    cover.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), TEAL_D),
        ('LEFTPADDING', (0, 0), (-1, -1), 16),
        ('RIGHTPADDING', (0, 0), (-1, -1), 16),
        ('TOPPADDING', (0, 0), (0, 0), 16),
        ('BOTTOMPADDING', (0, 0), (0, 0), 2),
        ('TOPPADDING', (0, 1), (0, 1), 0),
        ('BOTTOMPADDING', (0, 1), (0, 1), 6),
        ('TOPPADDING', (0, 2), (0, 2), 0),
        ('BOTTOMPADDING', (0, 2), (0, 2), 4),
        ('TOPPADDING', (0, 3), (0, 3), 0),
        ('BOTTOMPADDING', (0, 3), (0, 3), 4),
        ('TOPPADDING', (0, 4), (0, 4), 0),
        ('BOTTOMPADDING', (0, 4), (0, 4), 16),
    ]))
    story.append(cover)
    story.append(Spacer(1, 8 * mm))

    # ---------------- cuerpo ----------------
    i = 0
    n = len(lines)
    while i < n:
        raw = lines[i]
        s = raw.strip()

        if not s:
            i += 1
            continue

        # salto de pagina forzado
        if s == '@@PAGEBREAK@@':
            story.append(PageBreak())
            i += 1
            continue

        # regla horizontal
        if re.match(r'^-{3,}$', s):
            story.append(Spacer(1, 3 * mm))
            rule = Table([['']], colWidths=[W])
            rule.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, 0), 0.7, LINE),
                                      ('TOPPADDING', (0, 0), (-1, -1), 0),
                                      ('BOTTOMPADDING', (0, 0), (-1, -1), 0)]))
            story.append(rule)
            story.append(Spacer(1, 3 * mm))
            i += 1
            continue

        # código
        if s.startswith('```'):
            i += 1
            block = []
            while i < n and not lines[i].strip().startswith('```'):
                block.append(lines[i])
                i += 1
            i += 1
            story.append(code_block(block))
            story.append(Spacer(1, 3 * mm))
            continue

        # títulos
        m = re.match(r'^(#{1,3})\s+(.*)$', s)
        if m:
            lvl, txt = len(m.group(1)), m.group(2)
            if lvl == 1:
                story.append(CondPageBreak(48 * mm))
                story.append(h1_block(txt))
                story.append(Spacer(1, 3 * mm))
            elif lvl == 2:
                story.append(CondPageBreak(32 * mm))
                story.append(Paragraph(inline(txt), S['h2']))
            else:
                story.append(CondPageBreak(22 * mm))
                story.append(Paragraph(inline(txt), S['h3']))
            i += 1
            continue

        # tabla
        if s.startswith('|'):
            rows = []
            while i < n and lines[i].strip().startswith('|'):
                ln = lines[i].strip()
                if not is_table_sep(ln):
                    rows.append(split_row(ln[1:-1] if ln.endswith('|') else ln[1:]))
                i += 1
            if rows:
                story.append(Spacer(1, 1.5 * mm))
                story.append(build_table(rows))
                story.append(Spacer(1, 3 * mm))
            continue

        # cita
        if s.startswith('>'):
            paras = []
            while i < n and lines[i].strip().startswith('>'):
                q = re.sub(r'^\s*>\s?', '', lines[i])
                if q.strip():
                    paras.append(q)
                elif paras:
                    paras.append('')
                i += 1
            # convertir viñetas markdown dentro de la cita
            paras = [re.sub(r'^\s*[-*]\s+', '• ', p) for p in paras]
            paras = [p for p in paras if p]
            if paras:
                story.append(Spacer(1, 1.5 * mm))
                story.append(quote_block(paras))
                story.append(Spacer(1, 3 * mm))
            continue

        # listas
        if re.match(r'^\s*[-*]\s+', raw):
            items = []
            while i < n and re.match(r'^\s*[-*]\s+', lines[i]):
                deep = len(lines[i]) - len(lines[i].lstrip())
                txt = re.sub(r'^\s*[-*]\s+', '', lines[i])
                style = S['li2'] if deep >= 2 else S['li']
                bul = '–' if deep >= 2 else '•'
                items.append(Paragraph(inline(txt), style, bulletText=bul))
                i += 1
            story.extend(items)
            story.append(Spacer(1, 2 * mm))
            continue

        # listas numeradas
        if re.match(r'^\s*\d+\.\s+', raw):
            items = []
            while i < n and re.match(r'^\s*\d+\.\s+', lines[i]):
                num = re.match(r'^\s*(\d+)\.\s+', lines[i]).group(1)
                txt = re.sub(r'^\s*\d+\.\s+', '', lines[i])
                items.append(Paragraph(inline(txt), S['li'], bulletText=num + '.'))
                i += 1
            story.extend(items)
            story.append(Spacer(1, 2 * mm))
            continue

        # párrafo
        buf = [s]
        i += 1
        while i < n:
            nxt = lines[i]
            ns = nxt.strip()
            if (not ns or ns.startswith('#') or ns.startswith('|')
                    or ns.startswith('>') or ns.startswith('@@')
                    or re.match(r'^\s*[-*]\s+', nxt)
                    or re.match(r'^\s*\d+\.\s+', nxt)
                    or re.match(r'^-{3,}$', ns) or ns.startswith('```')):
                break
            buf.append(ns)
            i += 1
        story.append(Paragraph(inline(' '.join(buf)), S['body']))
        story.append(Spacer(1, 1.5 * mm))

    # ---------------- documento ----------------
    def on_page(canv, doc):
        canv.saveState()
        canv.setFont('DJV', 7.6)
        canv.setFillColor(GREY)
        canv.drawString(17 * mm, A4[1] - 12 * mm,
                        'Elementos de Análisis Matemático — Simulacro de parcial')
        canv.drawRightString(A4[0] - 17 * mm, A4[1] - 12 * mm,
                             'IFTS N.º 11 · Docente: Karina Arceri')
        canv.setStrokeColor(LINE)
        canv.setLineWidth(0.5)
        canv.line(17 * mm, A4[1] - 14 * mm, A4[0] - 17 * mm, A4[1] - 14 * mm)
        canv.line(17 * mm, 14 * mm, A4[0] - 17 * mm, 14 * mm)
        canv.drawString(17 * mm, 10 * mm, 'Simulacro · Dos temas · Hoja de respuestas')
        canv.drawRightString(A4[0] - 17 * mm, 10 * mm, str(doc.page))
        canv.restoreState()

    doc = BaseDocTemplate(
        OUT, pagesize=A4,
        leftMargin=17 * mm, rightMargin=17 * mm,
        topMargin=19 * mm, bottomMargin=18 * mm,
        title='Simulacro de parcial — Elementos de Análisis Matemático',
        author='Simulacro reconstruido de las clases del 18/09 y 02/10',
        subject='Simulacro del primer parcial — dos temas con respuestas')
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height,
                  id='normal', leftPadding=0, rightPadding=0,
                  topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id='p', frames=[frame], onPage=on_page)])
    doc.build(story)
    print(f'PDF generado en {OUT}')


if __name__ == '__main__':
    build()
