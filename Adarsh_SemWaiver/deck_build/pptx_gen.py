"""Minimal dependency-free PPTX writer (16:9). Shapes: filled rects, text boxes, tables, PNG pictures."""
import zipfile, zlib, struct
from xml.sax.saxutils import escape

EMU_IN = 914400
W, H = 12192000, 6858000
NS = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"')

def inch(v): return int(v * EMU_IN)

# ---------------- PNG drawing (RGB, stdlib only) ----------------
class Canvas:
    def __init__(self, w, h, bg=(255, 255, 255)):
        self.w, self.h = w, h
        self.buf = bytearray(bytes(bg) * (w * h))
    def rect(self, x, y, w, h, color, border=None, bw=2):
        for yy in range(max(0, y), min(self.h, y + h)):
            row = yy * self.w
            for xx in range(max(0, x), min(self.w, x + w)):
                i = (row + xx) * 3
                self.buf[i:i + 3] = bytes(color)
        if border:
            self.rect(x, y, w, bw, border); self.rect(x, y + h - bw, w, bw, border)
            self.rect(x, y, bw, h, border); self.rect(x + w - bw, y, bw, h, border)
    def line(self, x0, y0, x1, y1, color, t=3):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for k in range(n + 1):
            x = x0 + (x1 - x0) * k // n; y = y0 + (y1 - y0) * k // n
            self.rect(x - t // 2, y - t // 2, t, t, color)
    def png(self):
        raw = b''.join(b'\x00' + bytes(self.buf[y * self.w * 3:(y + 1) * self.w * 3]) for y in range(self.h))
        def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
        return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', self.w, self.h, 8, 2, 0, 0, 0))
                + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))

# ---------------- text model ----------------
def run(text, size=20, bold=False, italic=False, color='000000', font='Calibri'):
    return dict(text=text, size=size, bold=bold, italic=italic, color=color, font=font)

def para(runs, bullet=None, level=0, align='l', space_after=6, line_spacing=None):
    """runs: list from run() or a single string (uses defaults). bullet: None | '•' | '–' | 'num'."""
    if isinstance(runs, str): runs = [run(runs)]
    if isinstance(runs, dict) and 'text' in runs: runs = [runs]
    return dict(runs=runs, bullet=bullet, level=level, align=align, space_after=space_after, line_spacing=line_spacing)

def _rpr(r):
    return (f'<a:rPr lang="en-US" sz="{int(r["size"]*100)}" b="{1 if r["bold"] else 0}" i="{1 if r["italic"] else 0}" dirty="0">'
            f'<a:solidFill><a:srgbClr val="{r["color"]}"/></a:solidFill>'
            f'<a:latin typeface="{r["font"]}"/><a:cs typeface="{r["font"]}"/></a:rPr>')

def _para_xml(p):
    marL = 342900 * (p['level'] + 1) if p['bullet'] else 0
    indent = -342900 if p['bullet'] else 0
    ppr = f'<a:pPr marL="{marL}" indent="{indent}" algn="{p["align"]}">'
    if p['line_spacing']: ppr += f'<a:lnSpc><a:spcPct val="{int(p["line_spacing"]*1000)}"/></a:lnSpc>'
    ppr += f'<a:spcAft><a:spcPts val="{int(p["space_after"]*100)}"/></a:spcAft>'
    if p['bullet'] == 'num': ppr += '<a:buFont typeface="+mj-lt"/><a:buAutoNum type="arabicPeriod"/>'
    elif p['bullet']: ppr += f'<a:buFont typeface="Arial"/><a:buChar char="{p["bullet"]}"/>'
    else: ppr += '<a:buNone/>'
    ppr += '</a:pPr>'
    runs = ''.join(f'<a:r>{_rpr(r)}<a:t>{escape(r["text"])}</a:t></a:r>' for r in p['runs'])
    return f'<a:p>{ppr}{runs}</a:p>'

# ---------------- slide ----------------
class Slide:
    def __init__(self, pres, bg='FFFFFF'):
        self.pres, self.bg, self.shapes, self.rels, self._id = pres, bg, [], [], 1
    def _nid(self):
        self._id += 1; return self._id
    def rect(self, x, y, w, h, fill, line=None, line_w=1.0, shape='rect'):
        ln = f'<a:ln w="{int(line_w*12700)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>' if line else '<a:ln><a:noFill/></a:ln>'
        fl = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else '<a:noFill/>'
        self.shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{self._nid()}" name="Rect"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{inch(x)}" y="{inch(y)}"/><a:ext cx="{inch(w)}" cy="{inch(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{shape}"><a:avLst/></a:prstGeom>{fl}{ln}</p:spPr>'
            f'<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-US"/></a:p></p:txBody></p:sp>')
    def text(self, x, y, w, h, paras, fill=None, line=None, anchor='t', margin=0.1, autofit=True, shape='rect'):
        if isinstance(paras, str) or (isinstance(paras, dict) and 'text' in paras): paras = [para(paras)]
        elif isinstance(paras, dict): paras = [paras]
        paras = [para(p) if isinstance(p, str) or (isinstance(p, dict) and 'text' in p) else p for p in paras]
        fl = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else '<a:noFill/>'
        ln = f'<a:ln w="12700"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>' if line else '<a:ln><a:noFill/></a:ln>'
        m = inch(margin)
        fit = '<a:normAutofit/>' if autofit else ''
        self.shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{self._nid()}" name="Text"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{inch(x)}" y="{inch(y)}"/><a:ext cx="{inch(w)}" cy="{inch(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{shape}"><a:avLst/></a:prstGeom>{fl}{ln}</p:spPr>'
            f'<p:txBody><a:bodyPr wrap="square" lIns="{m}" tIns="{m}" rIns="{m}" bIns="{m}" anchor="{anchor}">{fit}</a:bodyPr><a:lstStyle/>'
            + ''.join(_para_xml(p) for p in paras) + '</p:txBody></p:sp>')
    def table(self, x, y, w, rows, col_widths=None, row_h=0.45, header_fill='1F3864', header_color='FFFFFF',
              band_fill='F2F2F2', body_fill='FFFFFF', body_color='000000', size=16, font='Calibri', border='BFBFBF'):
        ncol = len(rows[0])
        if not col_widths: col_widths = [w / ncol] * ncol
        grid = ''.join(f'<a:gridCol w="{inch(cw)}"/>' for cw in col_widths)
        trs = ''
        for ri, row in enumerate(rows):
            tcs = ''
            for cell in row:
                hdr = ri == 0
                fillc = header_fill if hdr else (band_fill if ri % 2 == 0 else body_fill)
                r = run(str(cell), size=size, bold=hdr, color=header_color if hdr else body_color, font=font)
                bd = ''.join(f'<a:{s} w="12700"><a:solidFill><a:srgbClr val="{border}"/></a:solidFill></a:{s}>' for s in ('lnL', 'lnR', 'lnT', 'lnB'))
                tcs += (f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>{_para_xml(para([r]))}</a:txBody>'
                        f'<a:tcPr marL="91440" marR="91440" marT="45720" marB="45720" anchor="ctr">{bd}<a:solidFill><a:srgbClr val="{fillc}"/></a:solidFill></a:tcPr></a:tc>')
            trs += f'<a:tr h="{inch(row_h)}">{tcs}</a:tr>'
        self.shapes.append(f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{self._nid()}" name="Table"/>'
            f'<p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr>'
            f'<p:xfrm><a:off x="{inch(x)}" y="{inch(y)}"/><a:ext cx="{inch(w)}" cy="{inch(row_h*len(rows))}"/></p:xfrm>'
            f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl>'
            f'<a:tblPr firstRow="1" bandRow="1"/><a:tblGrid>{grid}</a:tblGrid>{trs}</a:tbl></a:graphicData></a:graphic></p:graphicFrame>')
    def connector(self, pts, color='404040', width=1.75, head='triangle', start_head=None, dash=None):
        """Polyline through pts [(x, y), ...] in inches; arrowhead only on the final point."""
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            flip = (' flipH="1"' if x1 < x0 else '') + (' flipV="1"' if y1 < y0 else '')
            dsh = f'<a:prstDash val="{dash}"/>' if dash else ''
            hd = f'<a:headEnd type="{start_head}" w="med" len="med"/>' if start_head and i == 0 else ''
            tl = f'<a:tailEnd type="{head}" w="med" len="med"/>' if head and i == len(pts) - 2 else ''
            self.shapes.append(f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{self._nid()}" name="Connector"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>'
                f'<p:spPr><a:xfrm{flip}><a:off x="{inch(min(x0, x1))}" y="{inch(min(y0, y1))}"/><a:ext cx="{inch(abs(x1 - x0))}" cy="{inch(abs(y1 - y0))}"/></a:xfrm>'
                f'<a:prstGeom prst="straightConnector1"><a:avLst/></a:prstGeom>'
                f'<a:ln w="{int(width * 12700)}"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill>{dsh}{hd}{tl}</a:ln></p:spPr></p:cxnSp>')
    def image(self, x, y, w, h, img_bytes, ext='png'):
        idx = self.pres._add_media(img_bytes, ext)
        rid = f'rId{len(self.rels) + 2}'
        self.rels.append((rid, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image', f'../media/image{idx}.{ext}'))
        self.shapes.append(f'<p:pic><p:nvPicPr><p:cNvPr id="{self._nid()}" name="Picture"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
            f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
            f'<p:spPr><a:xfrm><a:off x="{inch(x)}" y="{inch(y)}"/><a:ext cx="{inch(w)}" cy="{inch(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
    def xml(self):
        return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sld {NS}><p:cSld>'
            f'<p:bg><p:bgPr><a:solidFill><a:srgbClr val="{self.bg}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
            '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            + ''.join(self.shapes) + '</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>')
    def rels_xml(self):
        r = '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
        r += ''.join(f'<Relationship Id="{i}" Type="{t}" Target="{g}"/>' for i, t, g in self.rels)
        return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{r}</Relationships>'

# ---------------- presentation ----------------
class Presentation:
    def __init__(self, title='Presentation', major_font='Calibri', minor_font='Calibri'):
        self.slides, self.media, self.title = [], [], title
        self.major, self.minor = major_font, minor_font
    def add_slide(self, bg='FFFFFF'):
        s = Slide(self, bg); self.slides.append(s); return s
    def _add_media(self, b, ext='png'):
        for i, (mb, me) in enumerate(self.media):
            if mb == b and me == ext: return i + 1
        self.media.append((b, ext)); return len(self.media)
    def save(self, path):
        n = len(self.slides)
        ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
              '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
              '<Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Default Extension="jpg" ContentType="image/jpeg"/><Default Extension="jpeg" ContentType="image/jpeg"/>'
              '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
              '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>'
              '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>'
              '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>'
              '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
              '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
              + ''.join(f'<Override PartName="/ppt/slides/slide{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>' for i in range(n))
              + '</Types>')
        root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
              '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
              '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
              '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/></Relationships>')
        pres = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:presentation {NS} saveSubsetFonts="1">'
              '<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>'
              + ''.join(f'<p:sldId id="{256+i}" r:id="rId{i+3}"/>' for i in range(n))
              + f'</p:sldIdLst><p:sldSz cx="{W}" cy="{H}"/><p:notesSz cx="6858000" cy="9144000"/>'
              '<p:defaultTextStyle><a:defPPr><a:defRPr lang="en-US"/></a:defPPr></p:defaultTextStyle></p:presentation>')
        pres_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
              '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
              '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>'
              + ''.join(f'<Relationship Id="rId{i+3}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i+1}.xml"/>' for i in range(n))
              + '</Relationships>')
        tree = ('<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/>'
                '<a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree>')
        master = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldMaster {NS}><p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>{tree}</p:cSld>'
                '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
                '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>'
                '<p:txStyles><p:titleStyle><a:lvl1pPr><a:defRPr sz="4000"/></a:lvl1pPr></p:titleStyle><p:bodyStyle><a:lvl1pPr><a:defRPr sz="2000"/></a:lvl1pPr></p:bodyStyle><p:otherStyle><a:lvl1pPr><a:defRPr sz="1800"/></a:lvl1pPr></p:otherStyle></p:txStyles></p:sldMaster>')
        master_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
                '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/></Relationships>')
        layout = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldLayout {NS} type="blank" preserve="1"><p:cSld name="Blank">{tree}</p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>')
        layout_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>')
        fill3 = ('<a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>')
        ln3 = ''.join(f'<a:ln w="{w}" cap="flat" cmpd="sng" algn="ctr"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:prstDash val="solid"/></a:ln>' for w in (6350, 12700, 19050))
        theme = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Custom"><a:themeElements>'
                '<a:clrScheme name="Custom"><a:dk1><a:srgbClr val="000000"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="1F3864"/></a:dk2><a:lt2><a:srgbClr val="EEECE1"/></a:lt2>'
                '<a:accent1><a:srgbClr val="2E75B6"/></a:accent1><a:accent2><a:srgbClr val="ED7D31"/></a:accent2><a:accent3><a:srgbClr val="A5A5A5"/></a:accent3><a:accent4><a:srgbClr val="FFC000"/></a:accent4>'
                '<a:accent5><a:srgbClr val="5B9BD5"/></a:accent5><a:accent6><a:srgbClr val="70AD47"/></a:accent6><a:hlink><a:srgbClr val="0563C1"/></a:hlink><a:folHlink><a:srgbClr val="954F72"/></a:folHlink></a:clrScheme>'
                f'<a:fontScheme name="Custom"><a:majorFont><a:latin typeface="{self.major}"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="{self.minor}"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme>'
                f'<a:fmtScheme name="Custom">{fill3}<a:lnStyleLst>{ln3}</a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>'
                f'<a:bgFillStyleLst>{fill3[len("<a:fillStyleLst>"):-len("</a:fillStyleLst>")]}</a:bgFillStyleLst></a:fmtScheme></a:themeElements><a:objectDefaults/><a:extraClrSchemeLst/></a:theme>')
        core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                f'<dc:title>{escape(self.title)}</dc:title><dc:creator>Adarsh Kumar Malviya</dc:creator></cp:coreProperties>')
        app = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"><Application>Microsoft Office PowerPoint</Application><Slides>'
               f'{n}</Slides></Properties>')
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('[Content_Types].xml', ct); z.writestr('_rels/.rels', root_rels)
            z.writestr('docProps/core.xml', core); z.writestr('docProps/app.xml', app)
            z.writestr('ppt/presentation.xml', pres); z.writestr('ppt/_rels/presentation.xml.rels', pres_rels)
            z.writestr('ppt/slideMasters/slideMaster1.xml', master); z.writestr('ppt/slideMasters/_rels/slideMaster1.xml.rels', master_rels)
            z.writestr('ppt/slideLayouts/slideLayout1.xml', layout); z.writestr('ppt/slideLayouts/_rels/slideLayout1.xml.rels', layout_rels)
            z.writestr('ppt/theme/theme1.xml', theme)
            for i, s in enumerate(self.slides):
                z.writestr(f'ppt/slides/slide{i+1}.xml', s.xml()); z.writestr(f'ppt/slides/_rels/slide{i+1}.xml.rels', s.rels_xml())
            for i, (m, ext) in enumerate(self.media):
                z.writestr(f'ppt/media/image{i+1}.{ext}', m)
