"""Minimal OOXML writer for the internship report (no external deps)."""
import struct
import zipfile
from xml.sax.saxutils import escape

EMU = 914400  # per inch


def esc(s):
    return escape(s, {'"': '&quot;'})


# ---------- runs ----------
def run(text, b=False, i=False, u=False, sz=None, caps=False, font=None):
    rpr = ''
    if font:
        rpr += f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>'
    if b:
        rpr += '<w:b/><w:bCs/>'
    if i:
        rpr += '<w:i/><w:iCs/>'
    if caps:
        rpr += '<w:caps/>'
    if u:
        rpr += '<w:u w:val="single"/>'
    if sz:
        rpr += f'<w:sz w:val="{int(sz*2)}"/><w:szCs w:val="{int(sz*2)}"/>'
    rpr = f'<w:rPr>{rpr}</w:rPr>' if rpr else ''
    parts = text.split('\n')
    out = ''
    for k, p in enumerate(parts):
        if k:
            out += f'<w:r>{rpr}<w:br/></w:r>'
        segs = p.split('\t')
        for j, s in enumerate(segs):
            if j:
                out += f'<w:r>{rpr}<w:tab/></w:r>'
            if s:
                out += f'<w:r>{rpr}<w:t xml:space="preserve">{esc(s)}</w:t></w:r>'
    return out


def rich(text, **kw):
    """**bold** and *italic* markup -> runs."""
    out, buf, bold, ital, k = '', '', False, False, 0
    while k < len(text):
        if text.startswith('**', k):
            out += run(buf, b=bold or kw.get('b', False), i=ital, sz=kw.get('sz'))
            buf, bold, k = '', not bold, k + 2
        elif text[k] == '*' and not text.startswith('**', k):
            out += run(buf, b=bold or kw.get('b', False), i=ital, sz=kw.get('sz'))
            buf, ital, k = '', not ital, k + 1
        else:
            buf += text[k]
            k += 1
    return out + run(buf, b=bold or kw.get('b', False), i=ital, sz=kw.get('sz'))


def field(instr, placeholder='1', rpr=''):
    return (f'<w:r>{rpr}<w:fldChar w:fldCharType="begin"/></w:r>'
            f'<w:r>{rpr}<w:instrText xml:space="preserve"> {esc(instr)} </w:instrText></w:r>'
            f'<w:r>{rpr}<w:fldChar w:fldCharType="separate"/></w:r>'
            f'<w:r>{rpr}<w:t>{esc(placeholder)}</w:t></w:r>'
            f'<w:r>{rpr}<w:fldChar w:fldCharType="end"/></w:r>')


# ---------- paragraphs ----------
def para(content, style=None, align=None, before=None, after=None, keep=False,
         ind_left=None, hanging=None, first=None, line=None, numid=None, ilvl=0,
         tabs=None, page_break_before=False, keep_lines=False):
    ppr = ''
    if style:
        ppr += f'<w:pStyle w:val="{style}"/>'
    if keep:
        ppr += '<w:keepNext/>'
    if keep_lines:
        ppr += '<w:keepLines/>'
    if page_break_before:
        ppr += '<w:pageBreakBefore/>'
    if numid:
        ppr += f'<w:numPr><w:ilvl w:val="{ilvl}"/><w:numId w:val="{numid}"/></w:numPr>'
    if tabs:
        ppr += '<w:tabs>' + ''.join(f'<w:tab w:val="{v}" w:pos="{p}"/>' for v, p in tabs) + '</w:tabs>'
    if before is not None or after is not None or line is not None:
        a = ''
        if before is not None:
            a += f' w:before="{int(before*20)}"'
        if after is not None:
            a += f' w:after="{int(after*20)}"'
        if line is not None:
            a += f' w:line="{int(line*240)}" w:lineRule="auto"'
        ppr += f'<w:spacing{a}/>'
    if ind_left is not None or hanging is not None or first is not None:
        a = ''
        if ind_left is not None:
            a += f' w:left="{ind_left}"'
        if hanging is not None:
            a += f' w:hanging="{hanging}"'
        if first is not None:
            a += f' w:firstLine="{first}"'
        ppr += f'<w:ind{a}/>'
    if align:
        ppr += f'<w:jc w:val="{align}"/>'
    return f'<w:p><w:pPr>{ppr}</w:pPr>{content}</w:p>'


def page_break():
    return '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'


# ---------- tables ----------
def table(rows, widths, header=True, sz=11, align=None, bold_first_col=False,
          shade=None, font_rows=None, center_all=False, cell_align=None):
    """rows: list of lists of str (rich markup allowed). widths in twips.
    shade: dict {(r,c): 'HEX'}; cell_align: list per column of 'left'/'center'."""
    total = sum(widths)
    grid = ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    x = (f'<w:tbl><w:tblPr><w:tblW w:w="{total}" w:type="dxa"/><w:jc w:val="center"/>'
         '<w:tblBorders>' + ''.join(
             f'<w:{s} w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
             for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')) +
         '</w:tblBorders><w:tblLayout w:type="fixed"/>'
         '<w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="90" w:type="dxa"/>'
         '<w:bottom w:w="40" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar>'
         f'</w:tblPr><w:tblGrid>{grid}</w:tblGrid>')
    for r, row in enumerate(rows):
        is_h = header and r == 0
        trpr = '<w:trPr><w:cantSplit/>' + ('<w:tblHeader/>' if is_h else '') + '</w:trPr>'
        x += f'<w:tr>{trpr}'
        for c, cell in enumerate(row):
            fill = None
            if is_h:
                fill = 'D9D9D9'
            if shade and (r, c) in shade:
                fill = shade[(r, c)]
            tcpr = f'<w:tcW w:w="{widths[c]}" w:type="dxa"/><w:vAlign w:val="center"/>'
            if fill:
                tcpr += f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
            al = 'center' if (is_h or center_all) else (cell_align[c] if cell_align else 'left')
            b = is_h or (bold_first_col and c == 0)
            lines = str(cell).split('\n')
            ps = ''.join(para(rich(ln, b=b, sz=sz), align=al, before=0, after=0, line=1.0)
                         for ln in lines)
            x += f'<w:tc><w:tcPr>{tcpr}</w:tcPr>{ps}</w:tc>'
        x += '</w:tr>'
    return x + '</w:tbl>'


# ---------- math (OMML) ----------
def mt(s, plain=True):
    sty = '<m:rPr><m:sty m:val="p"/></m:rPr>' if plain else ''
    return (f'<m:r>{sty}<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr>'
            f'<m:t xml:space="preserve">{esc(s)}</m:t></m:r>')


def mv(s):
    return mt(s, plain=False)


def frac(n, d):
    return f'<m:f><m:num>{n}</m:num><m:den>{d}</m:den></m:f>'


def msub(b, s):
    return f'<m:sSub><m:e>{b}</m:e><m:sub>{s}</m:sub></m:sSub>'


def msup(b, s):
    return f'<m:sSup><m:e>{b}</m:e><m:sup>{s}</m:sup></m:sSup>'


def msubsup(b, s, p):
    return f'<m:sSubSup><m:e>{b}</m:e><m:sub>{s}</m:sub><m:sup>{p}</m:sup></m:sSubSup>'


def nsum(body, lo='', hi=''):
    lim = ''
    if not lo:
        lim += '<m:subHide m:val="1"/>'
    if not hi:
        lim += '<m:supHide m:val="1"/>'
    return (f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/>{lim}</m:naryPr>'
            f'<m:sub>{lo}</m:sub><m:sup>{hi}</m:sup><m:e>{body}</m:e></m:nary>')


def paren(body, l='(', r=')'):
    return f'<m:d><m:dPr><m:begChr m:val="{esc(l)}"/><m:endChr m:val="{esc(r)}"/></m:dPr><m:e>{body}</m:e></m:d>'


def msqrt(body):
    return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{body}</m:e></m:rad>'


def equation(math, num):
    """Display equation centred in a borderless 3-cell row, number on the right."""
    nb = '<w:tcBorders>' + ''.join(f'<w:{x} w:val="nil"/>' for x in ('top', 'left', 'bottom', 'right')) + '</w:tcBorders>'
    def tc(w, inner):
        return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{nb}<w:vAlign w:val="center"/></w:tcPr>{inner}</w:tc>'
    eq = f'<w:p><w:pPr><w:spacing w:before="60" w:after="60"/><w:jc w:val="center"/></w:pPr><m:oMathPara><m:oMath>{math}</m:oMath></m:oMathPara></w:p>'
    no = para(run('(') + num + run(')'), align='right', before=0, after=0)
    return ('<w:tbl><w:tblPr><w:tblW w:w="9026" w:type="dxa"/><w:tblLayout w:type="fixed"/>'
            '<w:tblCellMar><w:left w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            '<w:tblGrid><w:gridCol w:w="900"/><w:gridCol w:w="7226"/><w:gridCol w:w="900"/></w:tblGrid>'
            f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{tc(900, para(""))}{tc(7226, eq)}{tc(900, no)}</w:tr></w:tbl>')


# ---------- images ----------
def png_size(path):
    with open(path, 'rb') as f:
        d = f.read(24)
    return struct.unpack('>II', d[16:24])


class Doc:
    def __init__(self):
        self.body = []
        self.media = []  # (name, path)
        self.pic_id = 0

    def add(self, *xml):
        self.body.extend(xml)

    def image(self, path, width_in, align='center', after=4):
        self.add(para(self.drawing(path, width_in), align=align, before=6, after=after, keep=True))

    def drawing(self, path, width_in):
        self.pic_id += 1
        n = self.pic_id
        rid = f'rIdImg{n}'
        name = f'image{n}.png'
        self.media.append((name, path, rid))
        w, h = png_size(path)
        cx = int(width_in * EMU)
        cy = int(cx * h / w)
        drawing = (
            f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{n}" name="Picture {n}"/>'
            '<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
            '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{n}" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')
        return drawing

    def save(self, path, sections):
        """sections: list of (index_into_body_where_section_ends, fmt, start)."""
        body = list(self.body)
        # insert section breaks: every section except the last gets sectPr in its final paragraph
        out = []
        start = 0
        for k, (end, fmt, st) in enumerate(sections):
            chunk = body[start:end]
            start = end
            if k < len(sections) - 1:
                chunk.append(f'<w:p><w:pPr>{sect_pr(fmt, st)}</w:pPr></w:p>')
                out.extend(chunk)
            else:
                out.extend(chunk)
                out.append(sect_pr(fmt, st))
        doc_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document {NS}><w:body>' + ''.join(out) + '</w:body></w:document>')
        rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
                '<Relationship Id="rIdSettings" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
                '<Relationship Id="rIdNum" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
                '<Relationship Id="rIdFooter" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
                + ''.join(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{n}"/>'
                          for n, _, rid in self.media) + '</Relationships>')
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('[Content_Types].xml', CONTENT_TYPES)
            z.writestr('_rels/.rels', ROOT_RELS)
            z.writestr('word/document.xml', doc_xml)
            z.writestr('word/_rels/document.xml.rels', rels)
            z.writestr('word/styles.xml', STYLES)
            z.writestr('word/settings.xml', SETTINGS)
            z.writestr('word/numbering.xml', NUMBERING)
            z.writestr('word/footer1.xml', FOOTER)
            for n, p, _ in self.media:
                z.write(p, f'word/media/{n}')


def sect_pr(fmt, start):
    foot = '' if fmt is None else '<w:footerReference w:type="default" r:id="rIdFooter"/>'
    fmt = fmt or 'decimal'
    return (
        f'<w:sectPr>{foot}'
        '<w:type w:val="nextPage"/>'
        '<w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="567" w:gutter="0"/>'
        f'<w:pgNumType w:fmt="{fmt}" w:start="{start}"/>'
        '<w:docGrid w:linePitch="360"/></w:sectPr>')


NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')

CONTENT_TYPES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Default Extension="png" ContentType="image/png"/>'
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
    '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
    '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
    '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
    '</Types>')

ROOT_RELS = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
    '</Relationships>')

SETTINGS = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
    'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
    '<w:updateFields w:val="true"/><w:defaultTabStop w:val="720"/><w:characterSpacingControl w:val="doNotCompress"/>'
    '<m:mathPr><m:mathFont m:val="Cambria Math"/><m:dispDef/></m:mathPr>'
    '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>'
    '</w:settings>')

FOOTER = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    f'<w:ftr {NS}>' + para(field('PAGE'), align='center', before=0, after=0) + '</w:ftr>')


def _style(sid, name, ppr='', rpr='', based='Normal', nxt='Normal', typ='paragraph', extra=''):
    return (f'<w:style w:type="{typ}" w:styleId="{sid}"><w:name w:val="{name}"/>'
            f'<w:basedOn w:val="{based}"/><w:next w:val="{nxt}"/>{extra}<w:qFormat/>'
            f'<w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>')


TNR = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>'

STYLES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    f'<w:docDefaults><w:rPrDefault><w:rPr>{TNR}<w:sz w:val="24"/><w:szCs w:val="24"/>'
    '<w:lang w:val="en-IN"/></w:rPr></w:rPrDefault>'
    '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="360" w:lineRule="auto"/>'
    '<w:jc w:val="both"/></w:pPr></w:pPrDefault></w:docDefaults>'
    '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
    + _style('Heading1', 'heading 1',
             '<w:keepNext/><w:spacing w:before="0" w:after="240"/><w:jc w:val="center"/><w:outlineLvl w:val="0"/>',
             '<w:b/><w:bCs/><w:sz w:val="32"/><w:szCs w:val="32"/>')
    + _style('Heading2', 'heading 2',
             '<w:keepNext/><w:spacing w:before="240" w:after="120"/><w:jc w:val="left"/><w:outlineLvl w:val="1"/>',
             '<w:b/><w:bCs/><w:sz w:val="28"/><w:szCs w:val="28"/>')
    + _style('Heading3', 'heading 3',
             '<w:keepNext/><w:spacing w:before="180" w:after="80"/><w:jc w:val="left"/><w:outlineLvl w:val="2"/>',
             '<w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/>')
    + _style('FrontTitle', 'Front Title',
             '<w:keepNext/><w:spacing w:before="0" w:after="240"/><w:jc w:val="center"/>',
             '<w:b/><w:bCs/><w:sz w:val="32"/><w:szCs w:val="32"/>')
    + _style('Caption', 'caption',
             '<w:spacing w:before="60" w:after="240"/><w:jc w:val="center"/>',
             '<w:b/><w:bCs/><w:sz w:val="22"/><w:szCs w:val="22"/>')
    + _style('TableCaption', 'Table Caption',
             '<w:keepNext/><w:spacing w:before="200" w:after="80"/><w:jc w:val="center"/>',
             '<w:b/><w:bCs/><w:sz w:val="22"/><w:szCs w:val="22"/>', based='Caption')
    + _style('ListPara', 'List Paragraph',
             '<w:spacing w:after="60"/><w:ind w:left="720" w:hanging="360"/>', '')
    + ''.join(_style(f'TOC{k}', f'toc {k}',
                     f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9016"/></w:tabs>'
                     f'<w:spacing w:after="60"/><w:ind w:left="{(k-1)*360}"/><w:jc w:val="left"/>',
                     '<w:b/>' if k == 1 else '') for k in (1, 2, 3))
    + _style('TableofFigures', 'table of figures',
             '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9016"/></w:tabs>'
             '<w:spacing w:after="60"/><w:jc w:val="left"/>', '')
    + '</w:styles>')

NUMBERING = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/>'
    '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/>'
    '<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr></w:lvl>'
    '<w:lvl w:ilvl="1"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="–"/>'
    '<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="1260" w:hanging="360"/></w:pPr></w:lvl>'
    '</w:abstractNum>'
    '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>'
    '</w:numbering>')
