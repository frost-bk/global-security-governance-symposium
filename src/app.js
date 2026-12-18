const DATA = JSON.parse(document.getElementById('DATA').textContent);
const DOCS = DATA.docs;
const FILES = window.FILES || {};
const SITE = 'https://frost-bk.github.io/libingkun/';

const state = { lang: 'both', q: '' };

const esc = s => String(s == null ? '' : s)
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const fmtNum = n => n >= 10000 ? (n / 10000).toFixed(1).replace(/\.0$/, '') + ' 万字' : n + ' 字';
const lb = (cn, en) => '<span class="lb">' + cn + '<em>' + en + '</em></span>';

function paraHTML(p) {
  if (!p.lead) return '<p class="para">' + esc(p.text) + '</p>';
  const needSpace = /[A-Za-z0-9.:?!]$/.test(p.lead) && /^[A-Za-z0-9(]/.test(p.text);
  return '<p class="para"><b class="lead">' + esc(p.lead) + '</b>' + (needSpace ? ' ' : '') + esc(p.text) + '</p>';
}

const ACK = `
  <section class="ack">
    <p class="cn">以上内容恳请各位教授、专家批评指正。整理仓促，难免疏漏，恐未能尽现各位演讲之精彩。</p>
    <p class="en">These records are submitted for the comment and correction of the professors and experts present. Compiled in haste, they inevitably fall short and cannot fully convey the brilliance of the speeches.</p>
    <div class="byline">
      <span class="k">整理人 <em>Transcribed by</em></span>
      <strong>李炳坤　Frost</strong>
      <a href="${SITE}" target="_blank" rel="noopener">frost-bk.github.io/libingkun ↗</a>
    </div>
    <div class="qrblock">
      <img class="qr" src="https://media.doubao.com/space/api/box/stream/download/all_by_mount_point/KC1db8XdmonOGUxWYb0c1cpVnqg" alt="微信二维码 WeChat QR code" width="132" height="132">
      <div class="qrtxt">
        <p class="qrtip">微信　WeChat</p>
        <p class="qrname">李炳坤　Frost</p>
      </div>
    </div>
  </section>`;


function homeHTML() {
  const cards = DOCS.map((d, i) => `
    <article class="card">
      <div class="no">${['I', 'II', 'III', 'IV', 'V', 'VI'][i] || (i + 1)}</div>
      <h3>${esc(d.cn)}</h3>
      <div class="ten">${esc(d.en)}</div>
      <div class="facts">
        <span>${lb('时间', 'Time')} ${esc(d.time)}</span>
        <span>${lb('页码', 'Pages')} ${d.pages}</span>
        <span>${lb('发言', 'Speakers')} ${d.speakers}</span>
        <span>${lb('篇幅', 'Length')} ${fmtNum(d.chars)}</span>
      </div>
      <div class="acts">
        <a class="btn" href="#/d/${d.id}">在线阅读<em>Read</em></a>
        <button class="btn ghost" data-dl="${d.id}">下载 Word<em>Download</em></button>
      </div>
    </article>`).join('');

  return `
  <div class="wrap">
    <section class="hero">
      <div class="eyebrow">The Fifth Symposium on Global Security Governance</div>
      <h1>第五届全球安全治理学术研讨会<br>会议逐字稿</h1>
      <div class="h1en">Verbatim Records of the Fifth Symposium on Global Security Governance</div>
      <p class="lead">开幕式、主旨发言与各主题论坛的中英双语记录稿，按发言人分节，先中文实录、后英文译述。可在线通读，也可以下载 Word 版本存档。</p>
      <p class="lead en">Bilingual records of the opening ceremony, keynote speeches and thematic forums, arranged by speaker — the Chinese record first, followed by its English rendering. Read online or download the Word edition for your archive.</p>
      <div class="chips">
        <span class="chip"><b>2026年12月18日</b></span>
        <span class="chip">中国 · 重庆 · 嘉泊汀酒店 三楼嘉禧厅</span>
        <span class="chip">主办：西南政法大学白昃战略研究院</span>
        <span class="chip">中英双语 Bilingual</span>
      </div>
    </section>

    <div class="sectionhead"><h2>会议记录</h2><span>Records</span></div>
    <div class="cards">${cards}</div>

    <div class="sectionhead"><h2>会议信息</h2><span>About the Symposium</span></div>
    <dl class="facts-grid">
      <dt>${lb('会议', 'Symposium')}</dt><dd>第五届全球安全治理学术研讨会<span class="en">The Fifth Symposium on Global Security Governance</span></dd>
      <dt>${lb('时间', 'Date')}</dt><dd>2026年12月18日<span class="en">18 December 2026</span></dd>
      <dt>${lb('地点', 'Venue')}</dt><dd>重庆 · 嘉泊汀酒店三楼嘉禧厅<span class="en">Jiaxi Hall (3F), Jabertin Hotel, Chongqing</span></dd>
      <dt>${lb('主办', 'Organiser')}</dt><dd>西南政法大学白昃战略研究院<span class="en">Baize Institute for Strategic Studies, SWUPL</span></dd>
      <dt>${lb('主题', 'Theme')}</dt><dd>共同繁荣、共同安全、公正合理的全球人工智能治理体系<span class="en">Common prosperity, common security and a just and reasonable global AI governance system</span></dd>
    </dl>


    ${ACK}
  </div>`;
}

function speakerHTML(d, s, ci, si) {
  if (s.kind === 'guests') {
    const rows = (s.guests || []).map(g =>
      `<tr><td>${esc(g.cn)}${g.en ? '<span class="en">' + esc(g.en) + '</span>' : ''}</td>
       <td>${esc(g.org_cn)}${g.org_en ? '<span class="en">' + esc(g.org_en) + '</span>' : ''}</td></tr>`).join('');
    return `
      <section class="sp" id="s-${ci}-${si}">
        <h3>${esc(s.cn)}<span class="hen">${esc(s.en)}</span></h3>
        <table class="gtable">
          <thead><tr><th>姓名 Name</th><th>单位与职务 Affiliation and Position</th></tr></thead>
          <tbody>${rows}</tbody>
        </table>
      </section>`;
  }
  const meta = (s.meta || []).map(m => `
      <div class="row"><div class="k">${esc(m.kc)}<span>${esc(m.ke)}</span></div>
      <div class="v">${esc(m.vc)}${m.ve ? '<span class="ve">' + esc(m.ve) + '</span>' : ''}</div></div>`).join('');
  const cn = s.cn_ps.map(paraHTML).join('');
  const en = s.en_ps.map(paraHTML).join('');
  return `
    <section class="sp" id="s-${ci}-${si}">
      <h3>${esc(s.cn)}<span class="hen">${esc(s.en)}</span></h3>
      ${s.topic_en ? '<div class="topic">' + esc(s.topic_en) + '</div>' : ''}
      ${meta ? '<div class="meta">' + meta + '</div>' : ''}
      ${cn ? '<div class="block cn-block"><div class="lbl">中文实录<span>Chinese Record</span></div>' + cn + '</div>' : ''}
      ${en ? '<div class="block en-block"><div class="lbl">English<span>英文译述</span></div>' + en + '</div>' : ''}
    </section>`;
}

function docHTML(d) {
  let toc = '<div class="tt">目录 Contents</div><ol>';
  let body = '';
  d.chapters.forEach((c, ci) => {
    const cid = 'c-' + ci;
    toc += `<li class="l1"><a href="#${cid}" data-go="${cid}">${esc(c.cn)}</a></li>`;
    body += `<section class="chapter" id="${cid}">
      <h2>${esc(c.cn)}${c.en ? '<span class="h2en">' + esc(c.en) + '</span>' : ''}</h2>`;
    if (c.info && c.info.length) {
      body += '<dl class="chinfo">' + c.info.map(i =>
        `<dt>${esc(i.kc)}</dt><dd>${esc(i.vc)}${i.ve ? '<span class="ve" style="color:#8b9199;font-size:12px;display:block">' + esc(i.ve) + '</span>' : ''}</dd>`).join('') + '</dl>';
    }
    c.speakers.forEach((s, si) => {
      if (s.kind !== 'guests') toc += `<li class="l3"><a href="#s-${ci}-${si}" data-go="s-${ci}-${si}">${esc(s.cn)}</a></li>`;
      body += speakerHTML(d, s, ci, si);
    });
    body += '</section>';
  });
  toc += '</ol>';

  const idx = DOCS.findIndex(x => x.id === d.id);
  const prev = DOCS[idx - 1], next = DOCS[idx + 1];

  return `
  <div class="wrap">
    <div class="dochead">
      <div class="crumbs"><a href="#/">首页 Home</a><span>·</span><span>${esc(d.cn)}</span></div>
      <h1>${esc(d.cn)}</h1>
      <div class="den">${esc(d.en)}</div>
      <div class="chips">
        <span class="chip"><b>${esc(d.time)}</b></span>
        <span class="chip">${d.pages} 页 Pages</span>
        <span class="chip">${d.speakers} 位发言人 Speakers</span>
        <span class="chip">${fmtNum(d.chars)}</span>
      </div>
      <div class="tools">
        <div class="langswitch" id="langswitch">
          <button data-lang="both" class="${state.lang === 'both' ? 'on' : ''}">对照<em>Bilingual</em></button>
          <button data-lang="cn" class="${state.lang === 'cn' ? 'on' : ''}">中文<em>Chinese</em></button>
          <button data-lang="en" class="${state.lang === 'en' ? 'on' : ''}">English<em>英文</em></button>
        </div>
        <div class="searchbox"><input id="q" type="search" placeholder="检索关键词或人名 · search keyword or name" value="${esc(state.q)}"></div>
        <span class="qhint" id="qhint"></span>
        <button class="btn ghost" data-dl="${d.id}">下载 Word<em>Download</em></button>
      </div>
    </div>
    <div class="layout lang-${state.lang}">
      <aside class="toc">${toc}</aside>
      <article id="article">${body}
        ${ACK}
        <div class="pager">
          ${prev ? `<a href="#/d/${prev.id}"><span class="dir">上一份 Previous</span>${esc(prev.cn)}</a>` : '<span></span>'}
          ${next ? `<a href="#/d/${next.id}" style="text-align:right"><span class="dir">下一份 Next</span>${esc(next.cn)}</a>` : '<span></span>'}
        </div>
      </article>
    </div>
  </div>`;
}

const FILE_URLS = window.FILE_URLS || {};

function download(id) {
  const f = FILES[id];
  if (!f) return;
  const a = document.createElement('a');
  // 站点文件版：直接指向仓库里的 docx（WebView 里 data URI 常被拦截）
  if (FILE_URLS[id]) {
    a.href = FILE_URLS[id];
    a.download = f.name;
    a.target = '_blank';
    a.rel = 'noopener';
  } else {
    a.href = 'data:application/vnd.openxmlformats-officedocument.wordprocessingml.document;base64,' + f.b64;
    a.download = f.name;
  }
  document.body.appendChild(a);
  a.click();
  a.remove();
}

function bindDoc() {
  const sw = document.getElementById('langswitch');
  if (sw) sw.addEventListener('click', e => {
    const b = e.target.closest('button[data-lang]');
    if (!b) return;
    state.lang = b.dataset.lang;
    document.querySelector('.layout').className = 'layout lang-' + state.lang;
    [...sw.children].forEach(x => x.classList.toggle('on', x === b));
  });

  const q = document.getElementById('q');
  let timer;
  if (q) q.addEventListener('input', () => {
    clearTimeout(timer);
    timer = setTimeout(() => filter(q.value.trim()), 120);
  });

  document.querySelectorAll('.toc a[data-go]').forEach(a => {
    a.addEventListener('click', e => {
      e.preventDefault();
      const el = document.getElementById(a.dataset.go);
      if (el) window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - 74, behavior: 'smooth' });
    });
  });

  const links = [...document.querySelectorAll('.toc a[data-go]')];
  let ticking = false;
  const spy = () => {
    ticking = false;
    let cur = null;
    for (const a of links) {
      const el = document.getElementById(a.dataset.go);
      if (el && el.getBoundingClientRect().top <= 130) cur = a;
    }
    links.forEach(a => a.classList.toggle('on', a === cur));
  };
  window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(spy); } }, { passive: true });
  spy();
  if (state.q) filter(state.q);
}

function filter(q) {
  state.q = q;
  const hint = document.getElementById('qhint');
  const paras = [...document.querySelectorAll('#article .para')];
  if (!q) {
    paras.forEach(p => { p.classList.remove('hide'); });
    document.querySelectorAll('#article .sp, #article .block').forEach(el => el.classList.remove('is-hidden'));
    document.querySelectorAll('#article mark').forEach(m => { m.replaceWith(document.createTextNode(m.textContent)); });
    if (hint) hint.textContent = '';
    return;
  }
  const low = q.toLowerCase();
  let n = 0;
  paras.forEach(p => {
    const t = p.textContent;
    p.classList.remove('hide');
    p.querySelectorAll('mark').forEach(m => m.replaceWith(document.createTextNode(m.textContent)));
    if (t.toLowerCase().includes(low)) {
      n++;
      const walk = (node) => {
        for (const ch of [...node.childNodes]) {
          if (ch.nodeType === 3 && ch.textContent.toLowerCase().includes(low)) {
            const frag = document.createDocumentFragment();
            const s = ch.textContent, ls = s.toLowerCase();
            let i = 0, j;
            while ((j = ls.indexOf(low, i)) !== -1) {
              frag.appendChild(document.createTextNode(s.slice(i, j)));
              const mk = document.createElement('mark');
              mk.textContent = s.slice(j, j + q.length);
              frag.appendChild(mk);
              i = j + q.length;
            }
            frag.appendChild(document.createTextNode(s.slice(i)));
            ch.replaceWith(frag);
            return;
          } else if (ch.nodeType === 1) walk(ch);
        }
      };
      walk(p);
    } else {
      p.classList.add('hide');
    }
  });
  document.querySelectorAll('#article .sp').forEach(sp => {
    const ps = [...sp.querySelectorAll('.para')];
    const hit = ps.some(p => !p.classList.contains('hide'));
    sp.classList.toggle('is-hidden', !ps.length || !hit);
    sp.querySelectorAll('.block').forEach(b => {
      const bp = [...b.querySelectorAll('.para')];
      b.classList.toggle('is-hidden', bp.length > 0 && !bp.some(p => !p.classList.contains('hide')));
    });
  });
  if (hint) hint.textContent = n ? n + ' 段 ' + n + ' passages' : '无匹配 No match';
}

function route() {
  const h = location.hash.replace(/^#/, '') || '/';
  const app = document.getElementById('app');
  const m = h.match(/^\/d\/([\w-]+)/);
  document.querySelectorAll('.nav a').forEach(a => a.classList.toggle('on', a.dataset.id ? h.includes(a.dataset.id) : h === '/' || h === ''));
  window.scrollTo(0, 0);
  if (m) {
    const d = DOCS.find(x => x.id === m[1]);
    if (!d) { location.hash = '#/'; return; }
    document.title = d.cn + ' · 第五届全球安全治理学术研讨会';
    app.innerHTML = docHTML(d);
    bindDoc();
  } else {
    document.title = '第五届全球安全治理学术研讨会 · 会议逐字稿';
    app.innerHTML = homeHTML();
  }
}

document.addEventListener('click', e => {
  const b = e.target.closest('[data-dl]');
  if (b) { e.preventDefault(); download(b.dataset.dl); }
});

window.addEventListener('hashchange', route);
route();
