"""Rebuild Abdul Haseeb's 12-slide CUST project review.
Requires Python 3.10+, python-pptx, matplotlib, numpy, Pillow, lxml.
Usage: python FYP36_Build.py [--backlog FYP36_Product_Backlog.md] [--out deck.pptx]
With no --backlog argument, the chart uses the verified 19 December v0.1 snapshot.
"""
import argparse, re, math, io, itertools, tempfile
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageColor
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR as CON
from pptx.enum.text import PP_ALIGN as ALIGN, MSO_ANCHOR as ANCH, MSO_AUTO_SIZE as AUT
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from lxml import etree as ET
from zipfile import ZipFile
from functools import lru_cache

arg=argparse.ArgumentParser()
arg.add_argument('--backlog',type=Path)
arg.add_argument('--out',type=Path,default=Path('FYP36_Abdul_Haseeb_Defense.pptx'))
cfg=arg.parse_args()
cfg.out.parent.mkdir(parents=True, exist_ok=True)
tmp=tempfile.TemporaryDirectory()
D=Path(tmp.name)
def audit(path):
    if not path: return [9,9,11,11,6,8]
    raw=path.read_text(encoding='utf-8')
    sections=re.split(r'^## PB-US(\d+) — (.*)$',raw,flags=re.M)
    assert len(sections)==76
    counts=[]; unique=set()
    for i in range(1,len(sections),3):
        sid,name,block=sections[i:i+3]
        assert int(sid)==len(counts)+1
        assert all(k in block for k in ['**User story:**','**Success criteria:**','**UI / trace:**','**Test group:** PB-T'+sid+' (planned; not run)'])
        tests=re.findall(r'^\| PB-T.+$',block,re.M)
        assert len(tests)>=2
        for t in tests:
            fields=[f.strip() for f in t.strip('|').split('|')]
            assert len(fields)==4 and all(fields)
            test_id,case_name=fields[0].split('<br>')
            assert case_name and test_id.startswith('PB-T'+sid+'-') and test_id not in unique
            unique.add(test_id)
        counts.append(len(tests))
    results=[sum(counts[a:b]) for a,b in [(0,4),(4,8),(8,13),(13,18),(18,21),(21,25)]]
    assert results==[9,9,11,11,6,8] and len(unique)==54
    print('Backlog audit passed for 25 stories, 25 test groups and 54 named cases with four fields.',results)
    return results
cnt=audit(cfg.backlog)
BG='0B1120'; PANEL='1E293B'; EDGE='334155'; INK='F8FAFC'; DIM='CBD5E1'; CY='38BDF8'; IND='818CF8'; SEA='10B981'; LIGHT='A5B4FC'; MINT='5EE6BB'; MID='9EB2C9'; SKY='7DD3FC'
FONT='Arial'
def fontpath(bold=False):
    return fm.findfont(fm.FontProperties(family=['Arial','Liberation Sans','DejaVu Sans'],weight='bold' if bold else 'normal'))
@lru_cache(None)
def font(sz,b=False):return ImageFont.truetype(fontpath(b), round(sz*8))
def tw(t,sz,b=False):return font(sz,b).getlength(t)/8
def rgb(c):return RGBColor.from_string(c)
def cc(c):return ImageColor.getrgb('#'+c)
def mix(a,b,t):return ''.join('%02X'%round(x*(1-t)+y*t) for x,y in zip(cc(a),cc(b)))
def hero():
    # Three projected glass layers. Draw the clinical file, questionnaire and check
    # on separate planes. Glow is composited behind the polished edges.
    sc=4; N=520; canvas=Image.new('RGBA',(N*sc,N*sc))
    def blank():return Image.new('RGBA',canvas.size)
    def P(a):return [(round(x*sc),round(y*sc)) for x,y in a]
    def ln(im,pts,c,width=1,a=255):ImageDraw.Draw(im).line(P(pts),fill=cc(c)+(a,),width=round(width*sc),joint="curve")
    def glow(im,blur):canvas.alpha_composite(im.filter(ImageFilter.GaussianBlur(blur*sc)))
    y,x=np.mgrid[:N*sc,:N*sc].astype('float32')/sc
    for col,cx,cy,rx,ry,aa in [('3850D8',252,336,155,107,72),('0EA5E9',272,172,130,112,54)]:
        z=blank();z.paste(cc(col)+(255,),(0,0,*canvas.size));z.putalpha(Image.fromarray((aa*np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)).astype('uint8')));canvas.alpha_composite(z)
    def at(u,v,h=0):return (260+1.02*u-0.88*v,167+.48*u+.54*v+h)
    def ring(a,b,r,h=0):
        p=[]
        for cx,cy,ang in [(a-r,b-r,0),(-a+r,b-r,90),(-a+r,-b+r,180),(a-r,-b+r,270)]:
            for theta in np.linspace(ang,ang+90,20):p.append(at(cx+r*math.cos(math.radians(theta)),cy+r*math.sin(math.radians(theta)),h))
        return p+[p[0]]
    # A fine isometric floor and the four vertical guides
    lines=blank()
    for i in range(-4,5):
        for a,b in [(at(-136,i*31,170),at(136,i*31,170)),(at(i*31,-136,170),at(i*31,136,170))]:ln(lines,[a,b],'4E668C',.7,65)
    canvas.alpha_composite(lines)
    for layer in (2,1,0):
        h=layer*81
        col=['37CFFF','5A9AFE','8A7BFF'][layer]
        col2=['0A4D69','263777','372773'][layer]
        if layer<2:
            for u,v in [(-95,74),(95,-74),(87,86),(-87,-86)]:
                a,b=at(u,v,h+15),at(u,v,h+81);beam=blank();ln(beam,[a,b],col,5,190);glow(beam,5);ln(canvas,[a,b],col,1.4,210)
        base=ring(112,101,16,h+16);top=ring(112,101,16,h)
        rim=blank();ln(rim,base,col,5,235);glow(rim,12)
        for offset in range(62,0,-1):
            d=offset/4
            shade=mix(col2,col,.45*(d/16)**2)
            ImageDraw.Draw(canvas).polygon(P(ring(112,101,16,h+d)),fill=cc(shade)+(255,))
        ln(canvas,base,col,1.5,245)
        # Deep transparent-looking internal gradient, colored edge reflections
        mask=Image.new('L',canvas.size);ImageDraw.Draw(mask).polygon(P(top),255)
        z=blank()
        for j in range(0,521):
            q=(j/520)
            linecol=mix(['103047','172955','272752'][layer],['21668C','243F69','2E336B'][layer],q)
            ImageDraw.Draw(z).line((j*sc,0,j*sc,N*sc),fill=cc(linecol)+(255,),width=sc+1)
        canvas.paste(z,(0,0),mask)
        ln(canvas,top,col,2.1);ln(canvas,ring(106,95,13,h),mix(col,'FFFFFF',.35),.7,160)
        shine=blank()
        ln(shine,top[:24],'EFFBFF',2.5,210);glow(shine,3);ln(canvas,top[:24],'BEF5FF',.9)
        if layer:
            for j in range(4):
                ln(canvas,[at(-73,12+j*17,h),at(40-15*(j%2),12+j*17,h)],mix(col,'FFFFFF',.3),2,165)
            for j in range(3):
                ax,ay=at(58+10*j,100,h+8);ImageDraw.Draw(canvas).ellipse(P([(ax-2,ay-2),(ax+2,ay+2)]),fill=cc('BAFFF6')+(255,))
        else:
            def plane(q):return [at(a,b,h-1) for a,b in q]
            # Embossed medical cross and a short record, with three checks
            cross=[(-14,-40),(14,-40),(14,-14),(40,-14),(40,14),(14,14),(14,40),(-14,40),(-14,14),(-40,14),(-40,-14),(-14,-14)]
            cross=plane([(a*.83-48,b*.83-28) for a,b in cross]);halo=blank()
            ImageDraw.Draw(halo).polygon(P(cross),fill=cc('5AEEFF')+(220,));glow(halo,9)
            for dd in range(6,-1,-1):ImageDraw.Draw(canvas).polygon(P([(a,b+dd) for a,b in cross]),fill=cc('C8F9FF' if not dd else '1BADC5')+(255,))
            for j in range(3):
                v=-58+j*23
                ln(canvas,plane([(1,v),(7,v+6),(16,v-7)]),'7DFFE0',3.3)
                ln(canvas,plane([(26,v),(84-9*j,v)]),'BAE5FA',3.2)
            ln(canvas,plane([(-82,24),(80,24)]),'61BFED',1.3)
            ln(canvas,plane([(-82,44),(71,44)]),'86D8FC',3.3)
            ln(canvas,plane([(-82,63),(34,63)]),'60B2DF',3.3)
    canvas.save(D/'hero.png',dpi=(300,300))
hero()
def chart(typ):
    tests=typ=='tests'
    W,H=(430,234) if tests else (413,181)
    fig=plt.figure(figsize=(W/72,H/72),dpi=300,facecolor='none')
    ax=fig.add_axes([0,0,1,1]);ax.axis('off')
    ax.set_xlim(0,W);ax.set_ylim(0,H)
    labs=['Intake','Assessment','Diagnosis','Treatment','Follow-up','AI support'] if tests else ['10%','20%','25%']
    nums=cnt if tests else [10,5,4]
    colors=[CY,CY,CY,IND,IND,IND] if tests else [IND,CY,SEA]
    x=118 if tests else 62;length=262 if tests else 273
    for k,(lab,n,c) in enumerate(zip(labs,nums,colors)):
        y=H-(k+.5)*H/len(nums);wid=n*length/max(nums)
        prop=fm.FontProperties(fname=fontpath(),size=14.5)
        prop2=fm.FontProperties(fname=fontpath(True),size=15.5)
        ax.text(1,y,lab,va='center',ha='left',fontproperties=prop,color='#'+DIM)
        ht=14 if tests else 22
        ax.add_patch(plt.Rectangle((x,y-ht/2),wid,ht,color='#'+c,linewidth=0))
        ax.add_patch(plt.Rectangle((x,y+ht/2-1.2),wid,1.2,color='#'+mix(c,INK,.52),linewidth=0))
        ax.text(x+wid+10,y,str(n),ha='left',va='center',fontproperties=prop2,color='#'+INK)
    fig.savefig(D/(typ+'.png'),transparent=True,dpi=300,pad_inches=0)
    plt.close(fig)
chart('tests');chart('model')
prs=Presentation();prs.slide_width=Pt(960);prs.slide_height=Pt(540)
prs.core_properties.title='AI-Assisted Diagnostic and Treatment Management (ASD)'
prs.core_properties.author='Abdul Haseeb, FYP 36'
prs.core_properties.subject='Full project proposal for the CUST Software Engineering panel'
prs.core_properties.keywords='ASD, clinical workflow, physician review, FYP 36'
issues=[];region=[];anim={};texts=[];styles=[]
def fill(s,c):
    if c:s.fill.solid();s.fill.fore_color.rgb=rgb(c)
    else:s.fill.background()
def setline(s,col,width):
    if col:s.line.color.rgb=rgb(col);s.line.width=Pt(width)
    else:s.line.fill.background()
def obj(name,x,y,w,h,c=None,edge=None,r=0,st=1,typ=None):
    typ=typ or (S.ROUNDED_RECTANGLE if r else S.RECTANGLE)
    t=sl.shapes.add_shape(typ,Pt(x),Pt(y),Pt(w),Pt(h));t.name=name;fill(t,c);setline(t,edge,st)
    if r:t.adjustments[0]=min(.49,r/min(w,h))
    if t._element.find(qn("p:style")) is not None:t._element.remove(t._element.find(qn("p:style")))
    return t
def seg(n,x,y,x2,y2,c=EDGE,width=1):
    sh=sl.shapes.add_connector(CON.STRAIGHT,Pt(x),Pt(y),Pt(x2),Pt(y2));sh.name=n;setline(sh,c,width)
    return sh
def poly(n,pts,c,edge=None,st=1):
    q=[(round(x*100),round(y*100)) for x,y in pts]
    p=sl.shapes.build_freeform(*q[0],scale=Pt(.01));p.add_line_segments(q[1:],close=True)
    sh=p.convert_to_shape();sh.name=n;fill(sh,c);setline(sh,edge,st);return sh
def dot(n,x,y,d,c):return obj(n,x-d/2,y-d/2,d,d,c,typ=S.OVAL)
def group(n,idx):
    children=list(sl.shapes)[idx:];g=sl.shapes.add_group_shape(children);g.name=n;return g
def start():return len(sl.shapes)
def txt(n,t,x,y,w,h,sz=16,col=INK,b=False,align='left',italic=False):
    sh=sl.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h));sh.name=n
    f=sh.text_frame;f.word_wrap=False;f.auto_size=AUT.NONE;f.vertical_anchor=ANCH.MIDDLE
    f.margin_bottom=f.margin_top=f.margin_left=f.margin_right=0
    for j,line in enumerate(t.split('\n')):
        p=f.add_paragraph() if j else f.paragraphs[0];p.alignment={'left':ALIGN.LEFT,'center':ALIGN.CENTER,'right':ALIGN.RIGHT}[align]
        p.space_after=Pt(0);p.space_before=Pt(0);p.line_spacing=Pt(sz*1.15)
        r=p.add_run();r.text=line;r.font.name=FONT;r.font.size=Pt(sz);r.font.color.rgb=rgb(col);r.font.bold=b;r.font.italic=italic
        if tw(line,sz,b)>w+0.6:issues.append((sid,n,round(tw(line,sz,b)-w,1),line))
    if len(t.split('\n'))*sz*1.15>h+1.2:issues.append((sid,'height',round(len(t.split('\n'))*sz*1.15-h,1),t))
    assert sz>=14
    region.append((n,x,y,w,h,t));texts.append((sid,n,t,x,y,w,h,sz));styles.append((sid,t,col,sz))
    return sh
def panel(n,x,y,w,h,accent=CY,main=PANEL,r=12):
    # Identical foreground bounds and intentionally offset shadow layers.
    obj(n+' ambient shadow',x+3,y+7,w,h,'060B15',r=r)
    obj(n+' extruded edge',x+1.5,y+3,w,h,mix(EDGE,'030914',.40),r=r)
    obj(n+' face',x,y,w,h,main,EDGE,r,1.05)
    seg(n+' top glint',x+r,y+.45,x+w-r,y+.45,mix(EDGE,accent,.49),1.1)
    seg(n+' left glint',x+.45,y+r,x+.45,y+h-r,mix(EDGE,accent,.3),.85)
def pic(n,file,x,y,w,h):
    img=sl.shapes.add_picture(str(D/file),Pt(x),Pt(y),Pt(w),Pt(h));img.name=n
    return img
def arrow(n,x,y,x2,y2,col=CY,st=2):
    if y==y2:
        d=1 if x2>x else -1
        return poly(n,[(x,y-st/2),(x2-7*d,y-st/2),(x2-7*d,y-4.6),(x2,y),(x2-7*d,y+4.6),(x2-7*d,y+st/2),(x,y+st/2)],col)
    assert x==x2
    d=1 if y2>y else -1
    return poly(n,[(x-st/2,y),(x-st/2,y2-7*d),(x-4.6,y2-7*d),(x,y2),(x+4.6,y2-7*d),(x+st/2,y2-7*d),(x+st/2,y)],col)
def stack(n,x,y,w,step=6,cols=(IND,CY,SEA)):
    # Native vector isometric slabs. Face colors are intentionally layered.
    k=start();a=w/2;depth=w*.20
    for i,c in enumerate(cols):
        yy=y-i*step;L=(x-a,yy);T=(x,yy-depth);R=(x+a,yy);B=(x,yy+depth)
        poly(n+' left '+str(i),[L,B,(x,B[1]+step*.55),(x-a,yy+step*.55)],mix(c,BG,.52))
        poly(n+' right '+str(i),[R,B,(x,B[1]+step*.55),(x+a,yy+step*.55)],mix(c,BG,.28))
        poly(n+' cap '+str(i),[L,T,R,B],c,mix(c,INK,.27),.6)
    return group(n,k)
def new(i,title=None,sub=None):
    global sl,sid,region
    sl=prs.slides.add_slide(prs.slide_layouts[6]);sid=i;region=[];anim[i]=[]
    sl.background.fill.solid();sl.background.fill.fore_color.rgb=rgb(BG)
    if title:
        txt('Title',title,44,27,842,43,30,INK,True)
        if sub:txt('Subtitle',sub,45,80,872,29,16.5,DIM)
        stack('!!CareLayers',899,58,34,6,(IND,CY,SKY))
def foot(t):
    txt('Source',t,45,494,871,25,14,MID,False,'left',True)
def check():
    for (n,x,y,w,h,t),(m,b,c,d,e,tt) in itertools.combinations(region,2):
        if min(x+w,b+d)-max(x,b)>1 and min(y+h,c+e)-max(y,c)>1:
            issues.append((sid,'text rectangles',t,tt))
    for sh in sl.shapes:
        if min(sh.left,sh.top)<-80 or sh.left+sh.width>prs.slide_width+80 or sh.top+sh.height>prs.slide_height+80:issues.append((sid,'canvas',sh.name))
def reveal(sh,kind='appear'):anim[sid].append((sh.shape_id,kind))
def note(cue,script,refs,trans='morph'):
    f=sl.notes_slide.notes_text_frame;f.clear()
    for j,v in enumerate(['[ANIMATION & TRANSITION CUES]',cue,'','[DEFENSE SCRIPT]',script,'','','Sources',*refs]):
        p=f.add_paragraph() if j else f.paragraphs[0]
        p.space_before=Pt(0);p.space_after=Pt(1);p.line_spacing=1.0
        r=p.add_run();r.font.name=FONT;r.font.bold=j in (0,3,7);r.font.size=Pt(11 if j>=7 else 12);r.text=v
    print('Slide',sid, 'script words',len(script.split()))
    assert 97<=len(script.split())<=135
    # PowerPoint transitions are native. Morph has a standards-compatible fade fallback.
    ns='xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main"'
    if trans=='morph':
        xml=f'<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" {ns} xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main"><mc:Choice Requires="p159"><p:transition spd="med" p14:dur="800"><p159:morph option="byObject"/></p:transition></mc:Choice><mc:Fallback><p:transition spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>'
    else:
        effect='<p:push dir="l"/>' if trans=='push' else '<p:zoom dir="in"/>'
        xml=f'<p:transition {ns} spd="med" p14:dur="700">{effect}</p:transition>'
    sl._element.append(ET.fromstring(xml))
    if anim[sid]:
        fx=[];builds=[]
        for ix,(sp,mode) in enumerate(anim[sid]):
            i=5+ix*6;wait=ix*220
            preset='22' if mode=='wipe' else '10' if mode=='fade' else '1'
            effect='wipe(right)' if mode=='wipe' else 'fade'
            code=f'<p:animEffect transition="in" filter="{effect}"><p:cBhvr><p:cTn id="{i+3}" dur="400"/><p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect>' if mode!='appear' else ''
            fx.append(f'<p:par><p:cTn id="{i}" fill="hold"><p:stCondLst><p:cond delay="{wait}"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{i+1}" presetID="{preset}" presetClass="entr" presetSubtype="{8 if mode=="wipe" else 0}" fill="hold" grpId="{ix}" nodeType="withEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="{i+2}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>{code}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
            builds.append(f'<p:bldP spid="{sp}" grpId="{ix}"/>')
        timing=f'<p:timing {ns}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{"".join(fx)}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{"".join(builds)}</p:bldLst></p:timing>'
        sl._element.append(ET.fromstring(timing))
    check()
M='Supervisor meeting 5, 18 December 2026, transcript '
BA='FYP 36 Business Architecture v0.1, 19 December 2026, '
SA='FYP 36 Solution Architecture v0.1, 19 December 2026, '
PB='FYP 36 Product Backlog v0.1, 19 December 2026, '
SD='FYP 36 Software Development Plan v0.1, 20 December 2026, '
# 1. The cover is a separate, full-project presentation, without module allocation.
new(1)
stack('!!CareLayers',63,57,36,6,(IND,CY,SKY))
txt('Project identifier','FYP 36    /    Project proposal',97,33,404,30,16,CY,True)
txt('Institution','Capital University of Science & Technology',45,450,553,24,15,INK,True)
txt('Department','Department of Software Engineering',45,476,520,24,15,DIM)
txt('Title','AI-Assisted Diagnostic\nand Treatment\nManagement (ASD)',43,107,502,142,39,INK,True)
txt('Subtitle','One clinical record from intake to follow-up',45,267,508,35,20,CY)
txt('Presenter','Abdul Haseeb   /   BSE233195',45,343,484,28,18,INK,True)
txt('Team','With Muhammad Taha and Raja Mustafa',45,377,490,25,15,DIM)
txt('Supervisor','Supervised by Shahzad Rafiq',45,405,473,25,15,DIM)
heroPic=pic('!!ClinicalRecord','hero.png',484,21,472,472);reveal(heroPic,'fade')
note('Zoom in, 0.7 s. Fade in the glass record over 0.4 s. For Float In, select !!ClinicalRecord and choose From Bottom.',
"""Assalamu alaikum. I’m Abdul Haseeb, presenting FYP 36 with Muhammad Taha and Raja Mustafa. Imagine a family has completed a screening questionnaire and a therapist has recorded observations. The physician still needs to know which information belongs to this child, what is missing, and what the family may see. Our project brings those decisions into a single clinical record for autism spectrum disorder, or ASD. We propose to build the complete review process first, so a physician can work even when AI is unavailable. I’ll follow one example through that design and explain exactly what we can test during the next five weeks.""",[M+'02:17–15:25 and 46:46–50:46.',SD+'sections 1–3. Team identifiers from the FYP 36 project register.'],'zoom')
# 2. One local cohort. Use the reported mean interval and separate median ages.
new(2,'A year between consultation and referral','A 2019 study examined the referral histories of 76 children at one autism centre in Pakistan')
txt('Reported mean delay','1 year',42,145,293,87,65,CY,True)
txt('Timing definition','Average delay from first visit\nto specialist referral',46,239,304,59,18,INK,True)
txt('Study limitation','The study describes one centre.\nNational waiting times may differ.',46,350,310,57,15,DIM)
txt('Panel heading','Median age at each step',381,129,508,31,18,INK,True)
for j,(age,word,question) in enumerate([('30','First consultation','What did the family notice?'),('36','Diagnosis','Which findings support the decision?'),('42','Specialist referral','Who follows up with the family?')]):
    y=178+93*j;ix=start();ac=[CY,LIGHT,MINT][j]
    panel('Milestone '+age,381,y,531,75,ac)
    txt('Age '+age,age,396,y+8,62,36,27,ac,True,'center')
    txt('Age unit '+age,'months',390,y+43,75,21,14,DIM,False,'center')
    seg('Age divider '+age,478,y+14,478,y+61,'455870',1)
    txt('Step '+age,word,498,y+9,393,25,17,INK,True)
    txt('Clinical question '+age,question,498,y+39,401,24,15.5,DIM)
    reveal(group('!!Milestone'+str(j+1),ix))
foot('Nadeem et al., Journal of the College of Physicians and Surgeons Pakistan, 2019, 29(4), 390–391')
note('Push from right, 0.7 s. Stagger Appear on the three age cards from top to bottom, 0.22 s apart.',
"""One piece of local evidence shaped our question. Nadeem and colleagues examined the histories of 76 children at a specialist centre in Pakistan. They reported an average delay of one year between first consultation and referral. On the right, the figures are median ages for the group. The first consultation occurred at 30 months, diagnosis at 36 months and referral at 42 months. We cannot infer a national waiting time or say that software caused that delay. We can investigate what gets lost between visits. When a physician receives a case, can they see the family’s history, the therapist’s findings and the next action without reconstructing the record?""",
['Nadeem G et al. Clinical and Demographic Features of 76 Children with Autism Spectrum Disorders at a Centre in Pakistan. JCPSP 2019, 29(4), 390–391. doi 10.29271/jcpsp.2019.04.390. https://pubmed.ncbi.nlm.nih.gov/30925970/','The article reports the one-year average independently of the three group medians. The questions describe our design priorities.'],'push')
# 3. Three explicit handoffs. No additional or invented clinical actors.
new(3,'What each person needs from the record','The physician reviews the evidence and decides what the family receives')
for col,(role,q,action,output,accent) in enumerate([
    ('Parent','Where do I start?','Complete free screening.\nChoose whether to seek care.','Guidance and referral options',CY),
    ('Therapist','What is missing?','Record observations.\nAttach requested evidence.','Assessment for review',LIGHT),
    ('Physician','What can I release?','Approve the clinical report.\nReview family wording separately.','Approved family summary',MINT)]):
    x=44+col*298;ix=start()
    panel('Service '+role,x,158,274,229,accent)
    txt('Role '+role,role,x+17,173,237,27,16,accent,True)
    txt('Question '+role,q,x+17,211,241,32,19,INK,True)
    txt('Action '+role,action,x+17,255,244,48,15,DIM)
    seg('Output divider '+role,x+17,321,x+257,321,'41526C',.9)
    txt('Output '+role,output,x+17,337,245,32,15.5,accent,True)
    reveal(group('!!Role'+str(col),ix),'fade')
    if col<2:arrow('Handoff '+role,x+277,274,x+295,274,CY)
txt('Clinical boundary','Parents can stop after screening. Clinical intake requires a verified link and consent.',45,433,874,37,17,INK,True)
note('Morph by Objects, 0.8 s. Fade the three role cards in sequence, 0.22 s apart. Trace the arrows from left to right.',
"""There are two ways a family can use the service. A parent may complete a free questionnaire, receive general guidance and leave. If the family chooses clinical care, we verify the guardian’s link to the child and record consent. An assigned therapist records observations for that case. The physician then reviews the evidence, requests anything missing and writes an independent finding. A crucial distinction is what happens after approval. Signing a clinical report leaves the family summary private. The lead physician must check that wording separately before a linked parent can read it. That gives us a concrete rule to demonstrate and test.""",
[M+'02:17–15:25.',BA+'sections 4.1–4.6 and 5.1.',PB+'PB-US01–04 and PB-US08–13.'])
# 4. A native PowerPoint comparison table, anchored in described uses.
new(4,'How the proposal compares with existing tools','The comparison covers documented uses. The FYP row describes our proposed workflow')
matrix=[
['Approach','Primary task','What the clinician reviews'],
['Cognoa ASD\nDiagnosis Aid','Support diagnostic assessment\nfor children aged 18–72 months','Caregiver and clinician input\nplus video observations'],
['CentralReach','Manage therapy delivery\nand track progress','Session records, treatment plans\nand outcome measures'],
['FYP 36 proposal','Connect intake and assessment\nto physician review','Clinical report and family summary\nwith separate approvals']]
table=sl.shapes.add_table(4,3,Pt(45),Pt(142),Pt(870),Pt(257))
table.name='Scope comparison';tbl=table.table
for j,w in enumerate([208,317,345]):tbl.columns[j].width=Pt(w)
for i,hr in enumerate([44,71,71,71]):tbl.rows[i].height=Pt(hr)
for i,row in enumerate(matrix):
    for j,v in enumerate(row):
        cell=tbl.cell(i,j);cell.margin_left=Pt(15);cell.margin_right=Pt(9);cell.margin_top=Pt(1);cell.margin_bottom=Pt(1);cell.vertical_anchor=ANCH.MIDDLE
        cell.fill.solid();cell.fill.fore_color.rgb=rgb(['263951','121D30','172338','103245'][i])
        f=cell.text_frame;f.clear();f.word_wrap=False
        sz=15.5 if i else 15
        for k,part in enumerate(v.split('\n')):
            p=f.add_paragraph() if k else f.paragraphs[0];p.space_after=p.space_before=Pt(0);p.line_spacing=Pt(sz*1.18)
            p.alignment=ALIGN.LEFT;r=p.add_run();r.text=part;r.font.name=FONT;r.font.size=Pt(sz);r.font.bold=(not j or not i)
            r.font.color.rgb=rgb(SKY if i==3 and j==0 else INK if not j or not i or i==3 else DIM)
            if tw(part,sz,r.font.bold)>[208,317,345][j]-24:issues.append((sid,'table width',part))
        prop=cell._tc.get_or_add_tcPr()
        for edge in ['L','R','T','B']:
            ln=OxmlElement('a:ln'+edge);ln.set('w','9500');color=OxmlElement('a:solidFill');co=OxmlElement('a:srgbClr');co.set('val','37485D');color.append(co);ln.append(color);prop.insert(0,ln)
reveal(table,'fade')
txt('Research question','Can clinics trace exactly which version a family received and who approved it?',45,421,870,40,17,CY,True)
foot('FDA De Novo review DEN200069, CentralReach platform overview and FYP 36 Product Backlog v0.1')
note('Push from right, 0.7 s. Fade in the matrix over 0.4 s. Pause on the highlighted proposal row.',
"""The two reference products address different parts of the problem. The FDA review describes Cognoa’s aid for clinicians assessing young children at risk of developmental delay. It combines information from caregivers, video review and healthcare professionals. CentralReach describes a broader practice platform for therapy delivery and outcome tracking. Our design question is narrower. Can we trace a particular piece of family-facing wording to a signed clinical report and the physician who released it? That requirement shapes our database and tests. This comparison describes each product’s documented focus. Establishing whether a clinic finds our approach more useful would require a direct evaluation with its staff.""",
['FDA, De Novo Classification Request for Cognoa ASD Diagnosis Aid, DEN200069, pages 1–3. https://www.accessdata.fda.gov/cdrh_docs/reviews/DEN200069.pdf','CentralReach, platform overview, Plan Treatment, Deliver Care and Measure Outcomes. https://centralreach.com/platform/',PB+'PB-US10, PB-US11 and PB-US12.'],'push')
# 5. Runtime and service relationships. Every directional edge is an editable native polygon.
new(5,'A physician can review a case with AI offline','One application connects parent intake, therapist assessment and physician review')
def node(name,x,y,w,h,title,desc,ac=CY):
    k=start();panel(name,x,y,w,h,ac,r=10)
    txt('System '+name,title,x+11,y+10,w-22,29,17,ac,True,'center')
    txt('Detail '+name,desc,x+9,y+44,w-18,h-54,14.5,DIM,False,'center')
    return group('!!'+name,k)
for vals in [('ClinicalClients',44,158,177,113,'React client','Parent, therapist,\nphysician and admin',SKY),
             ('Gateway',255,158,164,113,'API gateway','Sign-in and\nrequest checks',SKY),
             ('Workflow',453,158,231,113,'Clinical workflow','Check consent, assignment\nand approval rights',MINT),
             ('Records',718,158,197,113,'Private storage','PostgreSQL records\nand evidence files',SKY)]:
    node(*vals)
for i,x in enumerate([222,420,685]):
    reveal(arrow('!!ServiceArrow'+str(i),x+3,213,x+30,213,CY),'wipe')
node('AIAdapter',453,331,231,101,'Optional AI adapter','Returns a draft for review',LIGHT)
arrow('AI request',546,278,546,327,IND);arrow('AI response',587,327,587,278,IND)
txt('Panel heading','Four allowed AI tasks',45,336,355,29,17,LIGHT,True)
txt('Permitted uses','Questionnaires and clinical history\nEvidence review and progress checks',45,373,367,58,16,DIM)
txt('Panel heading','Initial file support',719,335,199,30,16.5,SKY,True)
txt('File handling','Text, JPG, MP3 and MP4\nStorage and retrieval only',719,372,206,53,14.5,DIM)
foot('The 4+1 model connects the logical, development, process and physical views through a shared scenario.')
note('Morph by Objects, 0.8 s. Wipe each cyan arrow from left to right over 0.4 s. Then point to the optional AI branch.',
"""Follow the top row first. A React client sends a request through the application’s API entry point. The server checks identity, the person’s relationship to the child and current consent before retrieving a record. The three modules share these checks and store structured records separately from private evidence files. The lower branch is optional. It can later support questionnaires, history, evidence review and progress checks. If that service fails, a physician can still read original observations and record a decision. For this first increment, audio and video are files for authorized retrieval. We have deferred model selection and automated interpretation until suitable evaluation data exists.""",
[SA+'sections 1–8 and 10. The gateway is the application API entry point, without a separate gateway product.',M+'06:22–15:25 and 34:01–39:15.'])
# 6. Epics and roadmap. AI is horizontal support, not a diagnostic stage after follow-up.
new(6,'Six proposed epics cover the care journey','Intake, assessment and physician review come first. Later work covers treatment, follow-up and AI')
for j,(id,ti,body,trace) in enumerate([
    ('E01','Intake','Parents give\nconsent and\nsubmit history.','US01–04'),
    ('E02','Assessment','Therapists add\nobservations\nand files.','US05–08'),
    ('E03','Diagnosis','Physicians review\nfindings and\napprove reports.','US09–13'),
    ('E04','Treatment','Therapists follow\nthe approved\nplan version.','US14–18'),
    ('E05','Follow-up','Clinicians review\nprogress and\nschedule visits.','US19–21')]):
    x=44+j*179;ac=CY if j<3 else LIGHT;k=start()
    panel(id,x,145,154,189,ac,main=('142C3E' if j==2 else PANEL),r=10)
    txt('Epic '+id,'PB-'+id,x+11,156,134,23,14.5,ac,True)
    txt('Name '+id,ti,x+11,189,134,29,17,INK,True)
    txt('User action '+id,body,x+11,224,135,60,14.5,DIM)
    txt('Story IDs '+id,trace,x+11,298,135,22,14,ac,True)
    reveal(group('!!Epic'+id,k))
    if j<4:arrow('Flow '+id,x+158,240,x+176,240,CY if j<2 else IND)
ix=start();panel('AI support',44,377,870,72,IND,'1B2342')
txt('Horizontal AI','PB-E06    AI decision support',60,390,288,40,17,LIGHT,True)
txt('AI dependencies','Requires a working system and evaluation',357,390,432,40,15.5,DIM)
txt('AI story IDs','US22–25',799,391,97,38,14.5,LIGHT,True,'right')
reveal(group('!!EpicE06',ix),'fade')
foot('The three core epics cover 13 of 25 stories. Each week, every student will present a working demo.')
note('Morph by Objects, 0.8 s. Stagger Appear on E01 through E05 at 0.22 s intervals, then fade in the E06 strip.',
"""Our product backlog breaks the project into six epics and 25 user stories. Follow child C01. The parent submits history with consent, and the assigned therapist adds an assessment. The physician reviews both sources and can return the case for missing evidence. That is the first integrated workflow. Later, a therapist can record sessions against an approved plan, and the team can use progress reports to schedule follow-up. The sixth epic sits underneath because AI can support several steps. Each student would own one module from interface through testing. We propose one to four weeks per epic, daily board updates and a weekly demo. Individual assignments await confirmation.""",
[PB+'sections 1–4, proposed PB-E01 through PB-E06. US numbers abbreviate the PB-US identifiers.',SD+'sections 3 and 4.2.',M+'15:26–39:15.'])
# 7. The proposed deployment stack and the data relationships are separate.
new(7,'How each record links back to the child','Proposed technology stack and a simplified data model for case C01')
txt('Technology heading','Application layers',45,129,343,28,17,SKY,True)
txt('Model heading','Records linked to C01',434,129,470,28,17,SKY,True)
for j,(title,desc,accent) in enumerate([
    ('React','Role-specific web screens',CY),
    ('Node.js and TypeScript','Access checks and clinical rules',LIGHT),
    ('PostgreSQL and private files','Clinical data and file references',MINT)]):
    ix=start();y=176+j*98
    panel('Technology '+str(j),45,y,340,79,accent,r=10)
    stack('Technology layer '+str(j),81,y+44,43,8,('3C4974',mix(accent,EDGE,.37),accent))
    txt('Technology '+str(j),title,118,y+10,262,27,16.5,INK,True)
    txt('Responsibility '+str(j),desc,118,y+41,259,25,14.5,DIM)
    reveal(group('!!Layer'+str(j),ix),'fade')
ix=start()
panel('Child',434,176,478,71,SKY,'152E43',10)
txt('Primary record','Child C01',451,192,135,35,19,INK,True)
txt('Scope','Verified guardian and active consent',588,193,307,33,15,SKY,False,'right')
seg('Record branch',673,247,673,270,CY,1.6)
seg('One child, related records',544,270,802,270,CY,1.6)
for j,(name,subtitle,name2,subtitle2) in enumerate([
    ('Assessments','Therapist findings','Evidence files','Private file references'),
    ('Plan versions','Approved activities','Session logs','Exact plan version')]):
    x=434+j*258
    arrow('Child link '+str(j),x+110,270,x+110,292,CY)
    for r,(n,d) in enumerate([(name,subtitle),(name2,subtitle2)]):
        y=296+r*88
        panel(n,x,y,220,65,[SKY,LIGHT][j],r=9)
        txt('Entity '+n,n,x+6,y+6,208,25,16.5,INK,True,'center')
        txt('Attribute '+n,d,x+7,y+33,206,23,14,DIM,False,'center')
    arrow('Foreign key '+str(j),x+110,366,x+110,381,[CY,IND][j])
reveal(group('!!RecordModel',ix),'fade')
foot('Every session keeps its original plan version, even after a physician approves a new one.')
note('Morph by Objects, 0.8 s. Fade in the three layers and the record diagram at 0.22 s intervals.',
"""We propose a modular monolith. One application lets three students share identity checks and database transactions while keeping clear boundaries between modules. React provides the screens. A Node.js API written in TypeScript enforces clinical rules. PostgreSQL stores the relationships, while a private file service holds the evidence itself. On the right, one child can have several assessments and plan versions. Each session points to the exact version that authorized its activities. If a physician changes a plan tomorrow, yesterday’s session still has its original meaning. This example connects the logical data model to the development, runtime and deployment views in our 4+1 architecture.""",
[SA+'logical, development, process and physical views and scenario walkthroughs.',PB+'PB-US06–08 and PB-US14–18.',SD+'training and tools.'])
# 8. Two editable, layered device mock-ups illustrate separate points in time.
new(8,'What the parent and physician see','Interface concepts for synthetic child C01, from intake to the physician’s review of report R01')
ix=start()
obj('Recessed phone',56,137,202,329,'070D16','334A63',25,1.6).rotation=-3
panel('Phone',51,133,202,329,SKY,'101B2D',23)
obj('Earpiece',126,143,52,5,'516882',r=2)
txt('Parent account','Parent   /   G01',68,161,168,26,15,SKY,True)
txt('Intake page','Child C01',68,198,170,30,20,INK,True)
txt('Intake page subtitle','Clinic intake',68,230,171,22,14,DIM)
for j,label in enumerate(['Consent active','History complete','File attached']):
    y=268+j*34
    dot('Complete '+label,74,y+11,8,SEA)
    txt('Parent status '+str(j),label,87,y,158,22,14.5,INK)
obj('Submit intake button',68,383,168,42,CY,r=8)
txt('Submit intake action','Submit intake',72,388,160,31,15,BG,True,'center')
obj('Gesture bar',127,447,51,3,'71849D',r=1)
reveal(group('!!ParentDevice',ix),'fade')
ix=start()
obj('Browser backing',306,145,596,305,'122139','465C79',14,1.1).rotation=1.8
panel('Browser',298,138,612,308,CY,'121D30',13)
for j,c in enumerate([CY,IND,SEA]):dot('Window control '+str(j),318+14*j,158,7,c)
txt('Browser title','Physician workspace',371,145,275,25,14,DIM,True)
txt('Reviewer','Lead physician   /   D01',682,145,209,25,14,SKY,True,'right')
seg('Menu rule',299,178,908,178,EDGE)
txt('Visit menu','Review queue',316,184,136,25,14.5,SKY,True)
txt('Quick navigation','Assessments         Reports         Follow-up',454,184,434,25,14.5,DIM)
seg('Tab line',316,211,416,211,CY,2.4)
txt('Child context','Child C01',316,227,194,33,20,INK,True)
txt('Status text','Family summary still private',598,228,293,29,15,LIGHT,True,'right')
for j,(a,b,c) in enumerate([('Parent history','G01','Submitted'),('Therapist assessment','T01','Complete'),('Report R01, v1','D01','Awaiting approval')]):
    y=267+33*j
    if j==2:obj('Selected version',312,y,580,32,'1F364B',r=5)
    txt('Review row '+str(j),a,322,y+3,265,24,14.5,INK,j==2)
    txt('Author '+str(j),b,591,y+3,75,24,14,DIM)
    txt('Record state '+str(j),c,678,y+3,204,24,14.5,SKY if j==2 else MINT,False,'right')
    if j<2:seg('Review separator '+str(j),319,y+31,887,y+31,EDGE,.7)
obj('Request changes button',518,385,176,41,PANEL,'586F88',8)
txt('Return action','Return with reason',522,390,168,29,14,INK,True,'center')
obj('Approve button',707,385,183,41,CY,r=8)
txt('Approve action','Approve report v1',710,390,177,29,14,BG,True,'center')
obj('Chassis',283,450,642,9,'526881',r=4)
obj('Chassis rim',292,456,624,4,'28394E',r=2)
reveal(group('!!PhysicianDevice',ix),'fade')
foot('The dashboard opens the child record. A confirmation form handles approval or return.')
note('Push from right, 0.7 s. Fade in the phone, then the browser 0.22 s later. Point to Approve report v1.',
"""These are editable design mockups using synthetic data. On the phone, guardian G01 confirms consent, history and a file before submitting intake. The clinic then assigns the case, and therapist T01 adds an assessment. Now look at the physician’s screen. D01 opens the review queue from the dashboard. The master-detail view keeps child C01 above the related records, so the reviewer can see whose report is open. A data management form handles edits, and a base form confirms the decision. D01 can return incomplete evidence with a reason. Approving version one keeps the family summary private until D01 releases the reviewed wording separately.""",
[M+'UI template discussion.',PB+'PB-US04, PB-US08, PB-US10 and PB-US11. Synthetic data only.',SD+'annexes A and C.'],'push')
# 9. The chart describes documentary coverage. No actual runtime results are inferred.
new(9,'All 25 stories have planned tests','The backlog lists 54 test cases. Execution and performance measurements are pending')
txt('Chart label','Planned test cases by epic',45,135,430,32,18,INK,True)
t=pic('Test plan by epic','tests.png',45,181,430,234)
t._element.nvPicPr.cNvPr.set('descr','Planned cases by epic. Intake 9, assessment 9, diagnosis 11, treatment 11, follow-up 6, AI support 8.')
reveal(t,'wipe')
txt('Priority note','The core workflow has 29 cases.',46,435,430,29,15,SKY,True)
for j,(val,lab,ac) in enumerate([('25 / 25','Stories with at least\ntwo test cases',MINT),('0 / 54','Planned cases\nrun so far',SKY)]):
    k=start();x=517+207*j
    panel('Metric '+str(j),x,143,189,133,ac)
    txt('Value '+str(j),val,x+15,159,161,42,30,ac,True)
    txt('Interpretation '+str(j),lab,x+16,207,166,51,15,INK)
    reveal(group('!!Metric'+str(j),k))
txt('Targets caption','Performance targets',517,312,394,30,18,INK,True)
for j,(lab,num) in enumerate([('Standard API response','< 200 ms'),('AI summary','< 3.5 s')]):
    y=357+j*48
    txt('Measure '+str(j),lab,518,y,254,33,15.5,DIM)
    txt('Target '+str(j),num,773,y,136,33,18,LIGHT,True,'right')
    if not j:seg('Measure separator',518,y+40,910,y+40,EDGE)
foot('Backlog v0.1 review checked every case for a name, test script, test data and expected result.')
note('Morph by Objects, 0.8 s. Wipe the chart from the left over 0.4 s. Stagger Appear on the two counts, 0.22 s apart.',
"""We can already verify the structure of the test plan. A script checked the revised backlog and found at least two cases for every story. Each of the 54 cases has a name, steps, data and an expected result. The core workflow has 29 cases. We have yet to run these cases. Before coding, we link each story to a screen, its tests, a use case and activity and class diagrams. We will run them on synthetic data, log actual outcomes and send failures back for correction. After independent verification, a user should validate the workflow. We also need a defined workload and timing method before comparing API and AI response times with these targets.""",
[PB+'audit of all PB-T01 through PB-T25 groups. Counts by epic are 9, 9, 11, 11, 6, 8. Each group is marked planned and not run.',SD+'quality reference targets and verification procedure. No clinical accuracy or measured latency claim.'])
# 10. Show the economics as a sensitivity calculation, independent of actual prices.
new(10,'Could clinic subscriptions cover operating costs?','Families keep free screening. Pakistani autism clinics and therapy centres could pay a monthly fee')
txt('Roadmap heading','How we would test demand',45,140,392,32,18,INK,True)
seg('Pilot path',57,205,57,395,'43536E',2)
for j,(heading,body,color) in enumerate([
    ('Interview clinic teams','Identify buyers and review delays.',SKY),
    ('Pilot at one site','Measure review time and support costs.',LIGHT),
    ('Expand to more sites','Test clinic isolation and peak load.',MINT)]):
    y=189+j*94
    k=start()
    dot('Pilot stage '+str(j),57,y+15,16,BG)
    dot('Stage marker '+str(j),57,y+15,11,color)
    txt('Stage '+str(j),heading,82,y,335,26,16.5,color,True)
    txt('Stage detail '+str(j),body,82,y+30,350,30,15,DIM)
    reveal(group('!!PilotStep'+str(j),k))
ix=start()
panel('Business model',449,141,463,314,IND,'141F34',12)
txt('Economics heading','Clinics needed to break even',470,155,422,34,18,INK,True)
txt('Fixed costs definition','Each fee covers a share of fixed costs\nafter we subtract variable costs.',470,195,420,44,14.5,DIM)
cp=pic('Break-even sensitivity','model.png',470,246,413,181)
cp._element.nvPicPr.cNvPr.set('descr','Illustrative clinic subscriptions required to break even. A 10 percent contribution needs 10 sites. A 20 percent contribution needs 5. A 25 percent contribution needs 4.')
reveal(group('!!BusinessModel',ix),'fade')
foot('Illustrative assumptions only. The team still needs to verify prices, operating costs and willingness to pay.')
note('Push from right, 0.7 s. Stagger Appear on the three steps, 0.22 s apart. Fade in the chart and point to 20%.',
"""Who might pay for this service? Our first hypothesis is a monthly subscription for a clinic, while families can still access initial screening free of charge. Before setting a price, we would speak with clinic managers and measure staff time and support costs in a synthetic pilot. The chart shows the arithmetic. Subtract each clinic’s variable costs from its subscription fee. If the amount left covers one fifth of our monthly fixed costs, five paying clinics would cover those costs. If it covers only one tenth, we need ten clinics. These are hypothetical scenarios. Expansion would also require proven isolation between clinics and reliable performance under load.""",
[BA+'free pre-clinic screening and clinical stakeholders. The SaaS model is a presentation hypothesis outside the agreed implementation scope.','Illustrative model. Required sites = ceiling of monthly fixed cost divided by positive monthly contribution per clinic. The three example contribution shares are 10%, 20% and 25%. No pricing, customer count or demand has been verified.'],'push')
# 11. Match one story to its exact three backlog cases, including negative outcomes.
new(11,'What prevents an incorrect report approval?','Under PB-US10, the assigned lead physician can approve a complete report or return it with a reason')
txt('Risk heading','Approval risk',45,132,339,31,18,SKY,True)
txt('Response heading','Proposed safeguard and expected result',437,132,477,31,18,MINT,True)
for j,(case,problem,answer,detail) in enumerate([
    ('PB-T10-A','Premature release of\nthe family summary','Keep the two approvals separate','Log the report version, physician and time.'),
    ('PB-T10-B','Unauthorized signature\nor missing finding','Check authority and completeness','Reject both attempts. Keep the draft pending.'),
    ('PB-T10-C','The physician signs v1\nafter saving v2','Check the version again when saving','Reject v1 and preserve return reasons.')]):
    k=start();y=176+j*94
    panel('Risk '+case,45,y,347,75,IND,'1A233C',10)
    txt('Case '+case,case,57,y+12,96,50,14,LIGHT,True)
    txt('Challenge '+case,problem,156,y+9,226,57,15.5,INK)
    arrow('Response link '+case,399,y+37,430,y+37,CY)
    panel('Safeguard '+case,437,y,476,75,SEA,'162939',10)
    txt('Decision '+case,answer,453,y+8,447,25,16,INK,True)
    txt('Test oracle '+case,detail,453,y+36,447,26,14.5,DIM)
    reveal(group('!!Approval'+str(j),k))
foot('PB-T10-A uses child C01, report R01 v1, lead D01 and active consent. All three tests are planned.')
note('Morph by Objects, 0.8 s. Stagger Appear on the three test rows, 0.22 s apart. Follow each arrow to its expected result.',
"""Take the story we saw in the mockup. As the assigned lead physician, I want to approve or return a report so the decision is accountable. In test A, D01 approves complete report R01, version one, for C01 with active consent. We expect an audit entry, no active treatment plan and no family release. Test B changes the actor to therapist T01, then asks D01 to approve a report with a missing finding. Both attempts must fail. In test C, someone saves version two while the first version is still open. The server must reject the old approval. A separate check verifies that returning a draft preserves the reason.""",
[PB+'PB-US10 success criteria and group PB-T10-A, B and C. PB-US11 governs subsequent family release.',SA+'authorization, version checks and audit events.'])
# 12. Leave the work and approval criteria visible during questions.
new(12,'The first milestone is a working intake demo','Our five-week goal is to demonstrate the first three epics with synthetic records')
seg('Schedule',55,158,55,391,'3D5873',2.1)
for j,(week,detail) in enumerate([
    ('Week 1','Save intake and verify queue delivery.'),
    ('Weeks 2–3','Submit the therapist’s assessment.'),
    ('Week 4','Verify separate report and family approvals.'),
    ('Week 5','Retest the workflow and document defects.')]):
    y=136+j*59;ix=start()
    dot('Milestone halo '+str(j),55,y+22,17,BG)
    dot('Milestone marker '+str(j),55,y+22,11,CY if j==0 else IND)
    txt('Milestone week '+str(j),week,78,y,115,43,16,SKY if j==0 else LIGHT,True)
    txt('Milestone '+str(j),detail,195,y,380,43,15.5,INK)
    reveal(group('!!Week'+str(j),ix))
dot('Milestone halo 4',55,391,17,BG)
dot('Milestone marker 4',55,391,11,SEA)
txt('Next phase','Phase 2',78,369,113,43,16,MINT,True)
txt('Phase 2 scope','Add treatment, follow-up and AI evaluation.',195,369,386,43,15.5,INK)
pic('!!ClinicalRecord','hero.png',622,106,274,274)
txt('Questions','Q&A',607,373,310,58,36,CY,True,'center')
txt('Review question','How should we measure the 30% implementation target?',45,454,869,40,19,INK,True)
note('Zoom in, 0.7 s. Stagger Appear on the four milestones, 0.22 s apart. Hold the review question on screen.',
"""We have drafted four documents for review. They cover business architecture, solution architecture, the product backlog and our software development plan. In week one, I want to demonstrate that a parent can submit a case, reload it and verify that the clinic can receive it. Each week we will show working progress alongside our individual presentations. Our proposed five-week target covers the first three epics, including separate physician and family approvals, followed by regression testing. Epic counts alone cannot tell us how much engineering effort we have completed. I’d like to confirm how the panel will measure the thirty percent target. I’m happy to take your questions.""",
[M+'weekly demonstrations, required artefacts, five-week window and implementation target.',SD+'proposed milestones M1–M4 and annex D. Week numbers are relative to kickoff. The acceptance measure for 30% is open.',PB+'PB-E04–E06 are follow-on items. Phase 2 is a proposed grouping.'],'zoom')
# Final file verification. The rendered proof is checked separately in a PDF round trip.
if issues:
    raise ValueError(f'Layout findings: {issues}')
prs.save(cfg.out)
roundtrip=Presentation(cfg.out)
assert len(roundtrip.slides)==12
assert (roundtrip.slide_width,roundtrip.slide_height)==(12192000,6858000)
nsmap={'p':'http://schemas.openxmlformats.org/presentationml/2006/main',
       'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
with ZipFile(cfg.out) as pkg:
    assert pkg.testzip() is None
    for i,slide in enumerate(roundtrip.slides,1):
        notes=slide.notes_slide.notes_text_frame.text
        assert notes.startswith('[ANIMATION & TRANSITION CUES]') and '[DEFENSE SCRIPT]' in notes
        xml=ET.fromstring(pkg.read(f'ppt/slides/slide{i}.xml'))
        def xp(expr):return xml.xpath(expr,namespaces=nsmap)
        ids=xp('.//p:cNvPr/@id')
        fx_ids=xp('.//p:timing//p:cTn/@id')
        assert len(ids)==len(set(ids)) and len(fx_ids)==len(set(fx_ids))
        assert xp('.//p:transition') and xp('.//p:timing')
        assert set(xp('.//p:timing//p:spTgt/@spid'))<=set(ids)
        assert '!!CareLayers' in xp('.//p:cNvPr/@name')
        assert min(map(int,xp('.//a:rPr/@sz')))>=1400
    charts=[]
    for n in pkg.namelist():
        if n.startswith('ppt/media/') and n.endswith('.png'):
            im=Image.open(io.BytesIO(pkg.read(n)))
            if im.width!=im.height:
                assert min(im.info['dpi'])>299 and im.mode=='RGBA'
                charts.append(im.size)
    assert len(charts)==2
print('Verified 12 slides, all notes, animation targets, both transparent charts and canvas bounds.')
print('Created',cfg.out.resolve())
