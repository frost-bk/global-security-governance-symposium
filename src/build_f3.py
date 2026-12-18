# -*- coding: utf-8 -*-
import sys, json
sys.path.insert(0, 'src')
from docxlib import *
from content_f3 import DOC

OUT = "第三主题 AI驱动下的共同繁荣 Forum 3 AI-Driven Common Prosperity.docx"
HEADER = "第五届全球安全治理学术研讨会 · 第三主题　｜　The Fifth Symposium on Global Security Governance · Forum 3"

doc = setup_document(HEADER)

# ---------------- 封面 ----------------
para(doc, '', 10, space_before=40)
p = para(doc, '西南政法大学白昃战略研究院', 10.5, color=GRAY, align='center', space_before=30, space_after=4)
p = para(doc, 'Baize Institute for Strategic Studies, SWUPL', 9.5, color=LIGHT, align='center', space_after=46)

para(doc, '第五届全球安全治理学术研讨会', 27, True, color=RGBColor(0x14, 0x1A, 0x24),
     align='center', space_after=10, line=1.25)
para(doc, 'The Fifth Symposium on Global Security Governance', 15, color=GRAY,
     align='center', space_after=52, line=1.3)

para(doc, '第三主题', 20, True, color=NAVY, align='center', space_after=6, line=1.3)
para(doc, 'AI驱动下的共同繁荣', 20, True, color=NAVY, align='center', space_after=8, line=1.3)
para(doc, '——技术创新、产业赋能与数字鸿沟弥合', 13, color=GRAY, align='center', space_after=8, line=1.4)
para(doc, 'Forum 3 · AI-Driven Common Prosperity', 12, color=LIGHT, align='center', space_after=2, line=1.4)
para(doc, 'Technological Innovation, Industrial Empowerment and Bridging the Digital Divide',
     11, color=LIGHT, align='center', space_after=90, line=1.4)

for cn, en in [('时间　2026年12月18日 15:15—17:00', 'Time: 15:15–17:00, 18 December 2026'),
               ('地点　中国·重庆　嘉泊汀酒店 三楼嘉禧厅', 'Venue: Jiaxi Hall (3rd Floor), Jabertin Hotel Chongqing, China'),
               ('主办　西南政法大学白昃战略研究院', 'Organiser: Baize Institute for Strategic Studies')]:
    para(doc, cn, 11, align='center', space_after=3, line=1.5)
    para(doc, en, 9.5, color=LIGHT, align='center', space_after=10, line=1.4)

# ---------------- 正文 ----------------
first = True
for ch in DOC['chapters']:
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.page_break_before = True
    pf.space_before = Pt(0)
    pf.space_after = Pt(14)
    pf.line_spacing = 1.2
    set_run(p.add_run(ch['cn']), 16, True, color=NAVY)
    if ch['en']:
        set_run(p.add_run('　' + ch['en']), 13, False, color=NAVY)
    add_border(p, 'bottom', 6, '1F3864', 6)

    if ch['info']:
        meta_table(doc, [(i['kc'], i['ke'], i['vc'], i['ve']) for i in ch['info']])
        para(doc, '', 8, space_after=2)

    for sp in ch['speakers']:
        speaker_heading(doc, sp['cn'], sp['en'], sp.get('topic_en', ''))
        if sp['meta']:
            meta_table(doc, [(m['kc'], m['ke'], m['vc'], m['ve']) for m in sp['meta']])
        if sp['cn_ps']:
            block_label(doc, '中文实录', 'Chinese Record')
            for p_ in sp['cn_ps']:
                body_paragraph(doc, p_['lead'], p_['text'], 'cn')
        if sp['en_ps']:
            block_label(doc, '英文译述', 'English Record')
            for p_ in sp['en_ps']:
                body_paragraph(doc, p_['lead'], p_['text'], 'en')

doc.save(OUT)
print('saved', OUT)
