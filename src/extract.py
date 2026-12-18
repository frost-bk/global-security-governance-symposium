# -*- coding: utf-8 -*-
import json, os, re
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.oxml.ns import qn

BASE="/home/user/Doubao/chats/38461116666859778"
FILES=[
 ("opening","开幕式和主旨发言 Opening Ceremony and Keynote Speeches（修订版 Revised）.docx"),
 ("forum1","第一主题 AI时代下的全球安全治理 Forum 1 Global Security Governance in the AI Era.docx"),
 ("forum2","第二主题 迈向公正合理的人工智能全球治理 Forum 2 Toward a Just and Reasonable Global AI Governance System.docx"),
]

def iter_block(doc):
    for child in doc.element.body.iterchildren():
        if child.tag==qn('w:p'): yield Paragraph(child,doc)
        elif child.tag==qn('w:tbl'): yield Table(child,doc)

def lines(t):
    t=t.replace('\u3000',' ')
    return [x.strip() for x in t.split('\n') if x.strip()]

def parse(path):
    d=Document(os.path.join(BASE,path))
    chapters=[]; cur_ch=None; cur_sp=None
    for b in iter_block(d):
        if isinstance(b,Table):
            rows=[[c.text.strip() for c in r.cells] for r in b.rows]
            head=rows[0][0]
            if "主持人" in head:
                info=[]
                for r in rows:
                    ks=lines(r[0]); vs=lines(r[1])
                    info.append({"kc":ks[0] if ks else "","ke":ks[1] if len(ks)>1 else "",
                                 "vc":vs[0] if vs else "","ve":vs[1] if len(vs)>1 else ""})
                if cur_ch is not None: cur_ch["info"]=info
            elif "姓名" in head:
                guests=[{"cn":lines(r[0])[0] if lines(r[0]) else "","en":lines(r[0])[1] if len(lines(r[0]))>1 else "",
                         "org_cn":lines(r[1])[0] if lines(r[1]) else "","org_en":lines(r[1])[1] if len(lines(r[1]))>1 else ""} for r in rows[1:]]
                if cur_ch is not None:
                    cur_ch["guests"]=guests
                    cur_ch["speakers"].append({"cn":"与会嘉宾","en":"List of Guests","topic_en":"","meta":[],"cn_ps":[],"en_ps":[],"kind":"guests"})
            elif "职务" in head:
                meta=[]
                for r in rows:
                    ks=lines(r[0]); vs=lines(r[1])
                    meta.append({"kc":ks[0] if ks else "","ke":ks[1] if len(ks)>1 else "",
                                 "vc":vs[0] if vs else "","ve":vs[1] if len(vs)>1 else ""})
                if cur_sp is not None: cur_sp["meta"]=meta
            continue
        p=b; txt=p.text.strip()
        if not txt: continue
        size=p.runs[0].font.size.pt if p.runs and p.runs[0].font.size else None
        bold=bool(p.runs and p.runs[0].bold)
        if size and size>=15.5 and bold:
            ls=lines(txt)
            if ls[0].startswith("第五届") or ls[0].startswith("开幕式和主旨") or ls[0].startswith("第一主题") and len(ls[0])<6:
                continue
            cn,en=(ls[0].split(' ',1)+[""])[:2] if ' ' in ls[0] else (ls[0],"")
            cur_ch={"cn":cn.strip(),"en":en.strip(),"speakers":[],"guests":[],"info":[],"cn_ps":[],"en_ps":[]}
            chapters.append(cur_ch); cur_sp=None
            continue
        if size and 13<=size<15 and bold and txt.startswith("（"):
            ls=lines(txt)
            first=ls[0]
            if ' ' in first:
                i=first.index(' '); cn=first[:i]; en=first[i+1:].strip()
            else: cn,en=first,""
            cur_sp={"cn":cn,"en":en,"topic_en":ls[1] if len(ls)>1 else "","meta":[],"cn_ps":[],"en_ps":[]}
            cur_ch["speakers"].append(cur_sp)
            continue
        if txt.startswith("中文实录") or txt.startswith("English Record"):
            continue
        if len(txt)<24 and (txt.startswith("中文") or txt.startswith("English") or txt.startswith("英文")):
            continue
        lang = "en" if (size and size<=11.6) else "cn"
        runs=p.runs
        lead=runs[0].text.strip() if runs and runs[0].bold else ""
        body=("".join(r.text for r in runs[1:]) if lead else "".join(r.text for r in runs)).strip()
        if not body: body=txt; lead=""
        if cur_sp is not None:
            cur_sp["cn_ps" if lang=="cn" else "en_ps"].append({"lead":lead,"text":body})
    chapters=[c for c in chapters if c["speakers"] or c["guests"] or c["info"]]
    return chapters

out={}
for did,fn in FILES:
    ch=parse(fn)
    chars=0; nsp=0
    for c in ch:
        for s in c["speakers"]:
            if s.get("kind")=="guests": continue
            nsp+=1
            for p in s["cn_ps"]+s["en_ps"]: chars+=len(p["text"])+len(p["lead"])
    out[did]={"chapters":ch,"chars":chars,"speakers":nsp,"size":os.path.getsize(os.path.join(BASE,fn))}
    print(did,"chapters",len(ch),"speakers",nsp,"chars",chars)
    for c in ch:
        print("   CH",c["cn"],"|",c["en"],"| info",len(c["info"]),"guests",len(c["guests"]))
        for s in c["speakers"]:
            print("      -",s["cn"],s["en"],"cn",len(s["cn_ps"]),"en",len(s["en_ps"]),"meta",len(s["meta"]))
json.dump(out,open("/tmp/site/data.json","w"),ensure_ascii=False,indent=1)
