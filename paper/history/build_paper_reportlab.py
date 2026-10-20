"""Reproducible manuscript production; vector figures and embedded Times New Roman."""
from pathlib import Path
from xml.sax.saxutils import escape
from math import sin,cos,pi
import json,hashlib,shutil,zipfile
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY,TA_CENTER,TA_LEFT
from reportlab.platypus import (BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,
    PageBreak,Table,TableStyle,Flowable,KeepTogether,HRFlowable)
from reportlab.graphics.shapes import Drawing,Line,Circle,String,Rect,Polygon

ROOT=Path(__file__).resolve().parents[1]; HERE=Path(__file__).parent
OUT=ROOT/'output/pdf';OUT.mkdir(parents=True,exist_ok=True)
for name,file in [('TNR','times.ttf'),('TNR-Bold','timesbd.ttf'),('TNR-Italic','timesi.ttf'),('TNR-BoldItalic','timesbi.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
pdfmetrics.registerFontFamily('TNR',normal='TNR',bold='TNR-Bold',italic='TNR-Italic',boldItalic='TNR-BoldItalic')
pdfmetrics.registerFont(TTFont('Math','C:/Windows/Fonts/cambria.ttc',subfontIndex=1))
INK=colors.HexColor('#182C39');BLUE=colors.HexColor('#275E79');TEAL=colors.HexColor('#277D80');RED=colors.HexColor('#B35647');GRAY=colors.HexColor('#687784');LIGHT=colors.HexColor('#EAF0F3')
styles={
 'body':ParagraphStyle('body',fontName='TNR',fontSize=10,leading=12,alignment=TA_JUSTIFY,spaceAfter=6,allowWidows=0,allowOrphans=0),
 'head':ParagraphStyle('head',fontName='TNR-Bold',fontSize=12,leading=15,spaceBefore=9,spaceAfter=8,keepWithNext=True),
 'sub':ParagraphStyle('sub',fontName='TNR-Bold',fontSize=10,leading=12,spaceBefore=6,spaceAfter=6,keepWithNext=True),
 'eq':ParagraphStyle('eq',fontName='TNR',fontSize=10.3,leading=15,alignment=TA_CENTER,spaceBefore=4,spaceAfter=7),
 'caption':ParagraphStyle('caption',fontName='TNR',fontSize=9,leading=11,alignment=TA_JUSTIFY,spaceAfter=10),
 'ref':ParagraphStyle('ref',fontName='TNR',fontSize=9,leading=11,alignment=TA_LEFT,spaceAfter=6),
 'cell':ParagraphStyle('cell',fontName='TNR',fontSize=9,leading=11),
 'small':ParagraphStyle('small',fontName='TNR',fontSize=9,leading=11,spaceAfter=5),
 'title':ParagraphStyle('title',fontName='TNR-Bold',fontSize=17.2,leading=20,alignment=TA_CENTER,spaceAfter=13),
 'subtitle':ParagraphStyle('subtitle',fontName='TNR-Italic',fontSize=11,leading=14,alignment=TA_CENTER,spaceAfter=20),
 'center':ParagraphStyle('center',fontName='TNR',fontSize=10,leading=14,alignment=TA_CENTER,spaceAfter=16),
 'abshead':ParagraphStyle('abshead',fontName='TNR-Bold',fontSize=12,leading=15,alignment=TA_CENTER,spaceBefore=9,spaceAfter=12),
}
def P(s,kind='body'):
    # ReportLab defaults to a half-em subscript drop, which collides with
    # the following line at our 12-point leading. Use compact math scripts.
    s=s.replace('<sub>','<sub rise="2" size="7">').replace('<sup>','<sup rise="3" size="7">')
    for glyph in '↦∈∪⊥⊆':s=s.replace(glyph,'<font name="Math">'+glyph+'</font>')
    return Paragraph(s,styles[kind])
def text(d,x,y,s,size=9,font='TNR',fill=INK,anchor='start'):
    d.add(String(x,y,s,fontName=font,fontSize=size,fillColor=fill,textAnchor=anchor))
def line(d,x1,y1,x2,y2,c=GRAY,w=1):d.add(Line(x1,y1,x2,y2,strokeColor=c,strokeWidth=w))
def arrow(d,a,b,c=BLUE,w=1.2):
    x,y=a;u,v=b;line(d,x,y,u,v,c,w);dx=u-x;dy=v-y;norm=(dx*dx+dy*dy)**.5;dx/=norm;dy/=norm
    d.add(Polygon([u,v,u-6*dx+2.8*dy,v-6*dy-2.8*dx,u-6*dx-2.8*dy,v-6*dy+2.8*dx],fillColor=c,strokeColor=c))
def ring_points(cx,cy,r):return [(cx+r*cos(pi/2-2*pi*i/7),cy+r*sin(pi/2-2*pi*i/7)) for i in range(7)]

def figure_access():
    d=Drawing(396,295)
    text(d,0,282,'A  Original access rule',11,'TNR-Bold');text(d,210,282,'B  Dual graph',11,'TNR-Bold')
    for dual,cx in [(False,88),(True,302)]:
        pts=ring_points(cx,196,58)
        for i in range(7):
            for j in range(i+1,7):
                adjacent=(j-i) in (1,6)
                if dual and not adjacent:line(d,*pts[i],*pts[j],BLUE,.8)
                elif not dual and adjacent:line(d,*pts[i],*pts[j],TEAL if i in range(4) and j in range(1,5) else colors.HexColor('#CED7DD'),2.8 if i<4 and j<=4 else 1)
        for i,(x,y) in enumerate(pts):
            selected=dual or i<5;d.add(Circle(x,y,10,fillColor=BLUE if dual else TEAL if selected else LIGHT,strokeColor=colors.white,strokeWidth=1))
            text(d,x,y-3,str(i),9,'TNR-Bold',colors.white if selected else GRAY,'middle')
    text(d,88,109,'Five consecutive shares recover S',9,anchor='middle');text(d,302,109,'Every nonadjacent pair recovers S',9,anchor='middle')
    line(d,0,92,396,92,colors.HexColor('#CAD5DB'),.6)
    text(d,0,75,'C  Share size relative to the secret',10,'TNR-Bold')
    left,right=48,352
    def pos(x):return left+(x-1.5)/.125*(right-left)
    line(d,left,44,right,44,GRAY,1)
    line(d,pos(50/33),44,pos(1.6),44,BLUE,3)
    for x,label,c in [(1.5,'3/2',GRAY),(50/33,'50/33',BLUE),(1.6,'8/5',TEAL),(1.625,'13/8',RED)]:
        d.add(Circle(pos(x),44,3.5,fillColor=c,strokeColor=c));text(d,pos(x),27 if x!=1.5 else 57,label,9,'TNR-Bold',c,'middle')
    text(d,pos(1.6),56,'attained; linear optimum',8.5,fill=TEAL,anchor='middle')
    text(d,pos(1.625),10,'previous upper bound',8,fill=RED,anchor='end')
    text(d,left,10,'new uniform lower bound: 50/33 = 1.51515...',8,fill=BLUE)
    return d

def figure_atoms():
    d=Drawing(396,244);text(d,0,231,'Fourteen atoms, one relation, seven local spaces',11,'TNR-Bold')
    start=75;step=21.1;top=196
    atoms=[{i,(i+2)%7,(i+4)%7} for i in range(7)]+[{i,(i+3)%7} for i in range(7)]
    text(d,138,213,'Triple atoms T',9,'TNR-Bold',BLUE,'middle');text(d,286,213,'Pair atoms E',9,'TNR-Bold',TEAL,'middle')
    for a in range(14):text(d,start+a*step,top,str(a%7),8,anchor='middle')
    for i in range(7):
        y=177-i*17; text(d,0,y-2,'Participant '+str(i),8.5)
        for a,A in enumerate(atoms):
            x=start+a*step;d.add(Circle(x,y,3.3,fillColor=(BLUE if a<7 else TEAL) if i in A else colors.white,strokeColor=(BLUE if a<7 else TEAL) if i in A else colors.HexColor('#DCE4E9'),strokeWidth=.7))
    line(d,212,66,212,205,colors.HexColor('#B9C8D2'),.6)
    text(d,0,47,'Filled: forced to zero. Open: available coordinate.',8.5,fill=GRAY)
    for x,title,detail in [(0,'14 → 13','one sum-zero relation'),(142,'9 → 8','local allowed coordinates'),(286,'5 → 5','reconstruction difference')]:
        text(d,x,25,title,12,'TNR-Bold',BLUE);text(d,x,10,detail,8.2,fill=GRAY)
    return d

def figure_cycle():
    d=Drawing(396,246);text(d,0,232,'A local entropy increase cannot persist around a cycle',11,'TNR-Bold')
    cx,cy=132,117;r=77;order=[0,2,4,6,1,3,5];positions=ring_points(cx,cy,r)
    points={label:positions[j] for j,label in enumerate(order)}
    for i in range(7):
        a=points[order[i]];b=points[order[(i+1)%7]]
        dx=b[0]-a[0];dy=b[1]-a[1];norm=(dx*dx+dy*dy)**.5
        arrow(d,(a[0]+14*dx/norm,a[1]+14*dy/norm),(b[0]-14*dx/norm,b[1]-14*dy/norm),BLUE,.9)
    for i,(x,y) in points.items():
        d.add(Circle(x,y,13,fillColor=LIGHT,strokeColor=BLUE,strokeWidth=.8));text(d,x,y-3,'h'+str(i),9,'TNR-Bold',BLUE,'middle')
    text(d,246,164,'Each arrow requires',10,'TNR-Bold');text(d,246,144,'an increase of at least 1/2.',9)
    text(d,246,108,'Seven steps return',10,'TNR-Bold');text(d,246,88,'to the same entropy.',9)
    text(d,246,49,'0 ≥ 7/2',17,'TNR-Bold',RED);text(d,246,30,'Contradiction',10,'TNR-Italic',RED)
    text(d,0,5,'Here h_i = H(X_(Q+i))/H(S), with Q = {1, 2, 4, 6}.',8.7,fill=GRAY)
    return d

FIGURES={'access':figure_access,'atoms':figure_atoms,'cycle':figure_cycle}

def table(headers,rows,widths):
    t=Table([[P('<b>'+h+'</b>','cell') for h in headers]]+[[P(str(c),'cell') for c in row] for row in rows],colWidths=widths,hAlign='LEFT',repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),LIGHT),('LINEBELOW',(0,0),(-1,0),.6,BLUE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LINEBELOW',(0,-1),(-1,-1),.5,colors.HexColor('#BAC7CF'))]))
    return t

def build():
    source=json.loads((HERE/'manuscript.json').read_text(encoding='utf-8'))
    manuscript_date=source.get('date','19 October 2026')
    target=OUT/'cyclic_secret_sharing_paper.pdf'
    doc=BaseDocTemplate(str(target),pagesize=(612,792),leftMargin=108,rightMargin=108,topMargin=72,bottomMargin=58,title=source['title'].replace(' | ',' '),author='Thomas Julsgaard',subject='Cyclic secret sharing: linear optimality, family bounds and five unrestricted optima; manuscript for author review')
    def footer(c,doc):
        c.setFont('TNR',10);c.drawCentredString(306,39,str(doc.page))
    doc.addPageTemplates(PageTemplate(id='main',frames=[Frame(108,58,396,662,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer))
    story=[]
    story.extend([Spacer(1,2),HRFlowable(width='100%',thickness=.5,color=colors.black),Spacer(1,14),P(source['title'].replace(' | ','<br/>'),'title'),HRFlowable(width='100%',thickness=.5,color=colors.black),Spacer(1,16),P(source['subtitle'],'subtitle'),P('Thomas Julsgaard<br/>IT University of Copenhagen<br/>'+manuscript_date,'center'),P('Abstract','abshead')])
    abstract=[P(t) for t in source['abstract']]
    abstract.extend([P('<b>Keywords</b> '+source['keywords'],'small'),P('<b>Research scope</b> Exact finite constructions and certificate-assisted entropy arguments. The unrestricted (5,7) optimum remains open.','small')])
    story.append(Table([[abstract]],colWidths=[324],style=[('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)],hAlign='CENTER'))
    for page in source['pages']:
        story.append(PageBreak())
        for item in page:
            kind=item[0]
            if kind in ('head','sub','body','eq','small','ref','caption'):story.append(P(item[1],kind))
            elif kind=='figure':story.extend([Spacer(1,5),FIGURES[item[1]](),P(item[2],'caption')])
            elif kind=='table':story.extend([table(item[1],item[2],item[3]),Spacer(1,7)])
            elif kind=='space':story.append(Spacer(1,item[1]))
            else:raise ValueError(f'Unsupported manuscript block: {kind}')
    doc.build(story)
    # Preserve vector figures separately for reuse and journal production.
    from reportlab.graphics import renderPDF,renderSVG
    (HERE/'figures').mkdir(exist_ok=True)
    for name,fn in FIGURES.items():
        renderPDF.drawToFile(fn(),str(HERE/'figures'/f'{name}.pdf'))
        renderSVG.drawToFile(fn(),str(HERE/'figures'/f'{name}.svg'))
        svg=HERE/'figures'/f'{name}.svg'
        svg_text=svg.read_text(encoding='utf-8')
        svg_text=svg_text.replace('<title>...</title>',f'<title>{name.capitalize()} diagram for cyclic secret sharing</title>')
        svg_text=svg_text.replace('<desc>...</desc>','<desc>Vector figure from the manuscript by Thomas Julsgaard.</desc>')
        svg.write_text(svg_text,encoding='utf-8')
    # An immediately readable, editable version accompanies the structured source.
    md=['# '+source['title'].replace(' | ',' '),'',source['subtitle'],'','Thomas Julsgaard | IT University of Copenhagen | '+manuscript_date,'','## Abstract','']+source['abstract']
    for page in source['pages']:
        for item in page:
            kind=item[0]
            if kind=='head':md+=['','## '+item[1],'']
            elif kind=='sub':md+=['','### '+item[1],'']
            elif kind=='figure':md+=['',f'![{item[1]}](figures/{item[1]}.svg)','',item[2],'']
            elif kind=='table':
                md+=['','| '+' | '.join(item[1])+' |','| '+' | '.join(['---']*len(item[1]))+' |']
                md+=['| '+' | '.join(map(str,row))+' |' for row in item[2]];md+=['']
            elif kind!='space':md += [item[1],'']
    (HERE/'manuscript.md').write_text('\n'.join(md).rstrip()+'\n',encoding='utf-8')
    print(target)

if __name__=='__main__':build()
