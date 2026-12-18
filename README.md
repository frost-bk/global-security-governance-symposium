# 第五届全球安全治理学术研讨会 · 会议逐字稿

**The Fifth Symposium on Global Security Governance — Verbatim Records**

2026 年 12 月 18 日 · 中国重庆 · 嘉泊汀酒店三楼嘉禧厅
主办：西南政法大学白昃战略研究院
*18 December 2026 · Chongqing, China · Hosted by the Baize Institute for Strategic Studies, SWUPL*

在线阅读 / Read online：**https://frost-bk.github.io/global-security-governance-symposium/**

---

## 一、内容 / Contents

开幕式、主旨发言、四个主题论坛与闭幕式的中英双语记录。每份文稿按发言人分节，先「中文实录」，后「English Record」，逐段对应。

Bilingual records of the opening ceremony, keynote speeches, all four thematic forums and the closing ceremony — arranged by speaker, the Chinese record first, followed by its English rendering, paragraph by paragraph.

| # | 文稿 / Document | 页数 Pages | 发言 Speakers | 下载 Download |
| - | - | - | - | - |
| 01 | 开幕式和主旨发言 Opening Ceremony and Keynote Speeches | 24 | 4 | [Word](docs/开幕式和主旨发言%20Opening%20Ceremony%20and%20Keynote%20Speeches（修订版%20Revised）.docx) |
| 02 | 第一主题　AI时代下的全球安全治理<br>Forum 1 · Global Security Governance in the AI Era | 23 | 6 | [Word](docs/第一主题%20AI时代下的全球安全治理%20Forum%201%20Global%20Security%20Governance%20in%20the%20AI%20Era.docx) |
| 03 | 第二主题　迈向公正合理的人工智能全球治理<br>Forum 2 · Toward a Just and Reasonable Global AI Governance System | 26 | 5 | [Word](docs/第二主题%20迈向公正合理的人工智能全球治理%20Forum%202%20Toward%20a%20Just%20and%20Reasonable%20Global%20AI%20Governance%20System.docx) |
| 04 | 第三主题　AI驱动下的共同繁荣<br>Forum 3 · AI-Driven Common Prosperity | 32 | 7 | [Word](docs/第三主题%20AI驱动下的共同繁荣%20Forum%203%20AI-Driven%20Common%20Prosperity.docx) |
| 05 | 第四主题　AI治理与全球南方（含闭幕式）<br>Forum 4 · AI Governance and the Global South, with Closing Ceremony | 28 | 8 | [Word](docs/第四主题与闭幕式%20AI治理与全球南方%20Forum%204%20AI%20Governance%20and%20the%20Global%20South%20and%20Closing%20Ceremony.docx) |

---

## 二、网页 / The site

`index.html` 是一个单文件自包含页面：样式、脚本、四份文稿的全文与 Word（base64）全部内联，双击即可离线打开，也能直接托管在任何静态服务上。

- 顶部可切换「对照 / 中文 / English」三种阅读模式；
- 检索框即时过滤全文，命中处高亮，空章节自动收起；
- 侧边目录随滚动高亮；
- 「下载 Word」走页面内嵌数据，不依赖外部网盘。

`index.html` is a single self-contained page: styles, scripts, the full text and the Word files (base64) are all inlined, so it works offline and can be hosted anywhere.

```
index.html          成品网页（单文件、自包含）
docs/*.docx         四份 Word 文稿
assets/wechat-qr.png  页尾微信二维码
src/style.css       样式
src/app.js          交互逻辑（语言切换、检索、目录、下载）
src/data.json       结构化文本数据
src/build.py        把 style + app + data + docx 打包成 index.html
src/docxlib.py      Word 排版底层函数
src/build_f3.py     生成第三主题 Word 的脚本（正文在 content_f3.py）
src/extract.py      docx → data.json 的解析脚本（旧流程，参考用）
```

### 改内容 / Editing

```bash
pip install python-docx
# 1) 修改文字：编辑 src/data.json
# 2) 重新打包
python3 src/build.py
```

`src/build.py` 顶部的 `BASE` 指向 docx 与输出目录，换机器时改成自己的路径。新增主题的做法见 `src/build_f3.py`（Word）与 README 说明的 `forum4` 数据条目。

GitHub Pages 直接从 `main` 分支根目录发布，无需构建步骤。

---

## 三、说明 / Notes

- 中文部分为现场发言的记录整理，保留发言层次与论点顺序，删去口头重复与语病，不作观点增补；英文部分为逐段对应的译述，供对外交流参考。
- 人名、职务、题目已按会议手册校正，录音识别造成的人名与机构名误差（如「李生」「蓝丽红」「胡跃」）均已订正。
- 个别发言的英文录音识别质量有限，涉及国别与统计口径的表述已作保守处理。

---

以上内容恳请各位教授、专家批评指正。整理仓促，难免疏漏，恐未能尽现各位演讲之精彩。

*These records are submitted for the comment and correction of the professors and experts present. Compiled in haste, they inevitably fall short and cannot fully convey the brilliance of the speeches.*

整理人 **李炳坤　Frost** · [frost-bk.github.io/libingkun](https://frost-bk.github.io/libingkun/)

<img src="assets/wechat-qr.png" alt="微信二维码 WeChat QR code" width="150">

微信 / WeChat：李炳坤 Frost
