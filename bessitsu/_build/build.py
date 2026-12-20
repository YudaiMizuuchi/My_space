#!/usr/bin/env python3
"""別室（/bessitsu/）の HTML を kyoyo.json から作り直す。

使い方: リポジトリの直下で  python3 bessitsu/_build/build.py
回を公開したら kyoyo.json の episodes で status を "published" にし、url と date を入れてから実行する。
"""
import json
import html
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent  # bessitsu/
D = json.loads((HERE / "kyoyo.json").read_text(encoding="utf-8"))
EP = D["episodes"]
SRC = D["sources"]
FIELDS = D["fields"]
F = {f["id"]: f for f in FIELDS}
SITE = "https://aoi-s-office.jp"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@600;800'
         '&family=Zen+Kaku+Gothic+New:wght@400;700&display=swap" rel="stylesheet">')


def e(s):
    return html.escape(str(s), quote=True)


def head(title, desc, path):
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="別室｜あおい技術サービス事務所">
<meta property="og:locale" content="ja_JP">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
{FONTS}
<link rel="stylesheet" href="/bessitsu/bessitsu.css">
</head>
<body>
"""


def nav(cur):
    items = [("/bessitsu/", "入口", "top"), ("/bessitsu/kyoyo/", "教養の間", "kyoyo"), ("/bessitsu/densho/", "伝承の間", "densho")]
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{t}</a>' for h, t, k in items)
    return f'<nav class="top"><a class="home" href="/bessitsu/">別室</a><span>{links}<a href="/">事務所のトップへ</a></span></nav>\n'


FOOT = """<footer class="band site"><div class="in"><span>別室｜あおい技術サービス事務所の読みもの</span><a href="/">事務所のトップへ戻る</a></div></footer>
"""


def ep_status(k):
    return EP[k]["status"]


def ep_chip(k):
    x = EP[k]
    if x["status"] == "published":
        return f'<a class="read" href="{e(x["url"])}" target="_blank" rel="noopener">読む：{e(x["title"])} ↗</a>'
    pre = "次回" if x["status"] == "next" else "予定"
    return f'<span class="read plan">{pre}：{e(x["title"])}</span>'


def ep_fields(k):
    return " ⇄ ".join(F[f]["name"] for f in EP[k]["fields"])


def ep_card(k, extra=""):
    x = EP[k]
    st = {"published": "公開", "next": "次回", "plan": "予定"}[x["status"]]
    t = e(x["title"])
    if x["status"] == "published":
        t = f'<a href="{e(x["url"])}" target="_blank" rel="noopener">{t} ↗</a>'
    inner = (f'<b><span class="st">{st}</span>{t}</b>'
             f'<small>{e(ep_fields(k))}｜{e(x["books"])}</small>{extra}')
    return f'<div class="ep{"" if x["status"] == "published" else " plan"}">{inner}</div>'


def order(keys):
    rank = {"published": 0, "next": 1, "plan": 2}
    allk = list(EP)
    return sorted(keys, key=lambda k: (rank[EP[k]["status"]], allk.index(k)))


# ---------- 入口 ----------
DOOR_DENSHO = """<svg viewBox="0 0 300 360" aria-hidden="true">
<rect x="0" y="0" width="300" height="360" rx="4" fill="#3b2a22"/>
<rect x="14" y="14" width="272" height="332" fill="#c8371e"/>
<rect x="14" y="14" width="272" height="332" fill="none" stroke="#2a1b14" stroke-width="6"/>
<line x1="150" y1="14" x2="150" y2="346" stroke="#2a1b14" stroke-width="5"/>
<path d="M14 250 Q80 220 150 245 T286 238 V346 H14Z" fill="#a52a15"/>
<path d="M14 290 Q90 262 150 288 T286 280 V346 H14Z" fill="#8c2210"/>
<circle cx="214" cy="92" r="30" fill="#f2c9a8" opacity=".9"/>
<path d="M40 120 q20 -30 40 0 q20 -30 40 0" fill="none" stroke="#f6d9c4" stroke-width="3" opacity=".7"/>
<ellipse cx="128" cy="190" rx="9" ry="14" fill="#2a1b14"/><ellipse cx="128" cy="190" rx="5" ry="9" fill="#d9a441"/>
<ellipse cx="172" cy="190" rx="9" ry="14" fill="#2a1b14"/><ellipse cx="172" cy="190" rx="5" ry="9" fill="#d9a441"/>
</svg>"""
DOOR_KYOYO = """<svg viewBox="0 0 300 360" aria-hidden="true">
<rect x="0" y="0" width="300" height="360" rx="4" fill="#202a36"/>
<rect x="14" y="14" width="272" height="332" fill="#2f5f93"/>
<rect x="14" y="14" width="272" height="332" fill="none" stroke="#141c26" stroke-width="6"/>
<line x1="150" y1="14" x2="150" y2="346" stroke="#141c26" stroke-width="5"/>
<g fill="none" stroke="#c9dcf0" stroke-width="2" opacity=".55">
<path d="M14 300 H286"/><path d="M14 270 Q150 255 286 270"/><path d="M14 240 Q150 222 286 240"/><path d="M14 210 Q150 190 286 210"/></g>
<g fill="#e9f0f8" opacity=".85" font-family="Shippori Mincho B1,serif" font-size="30" text-anchor="middle">
<text x="82" y="96">學</text><text x="220" y="80">美</text><text x="226" y="150">史</text><text x="70" y="160" font-size="22">σχολή</text></g>
<ellipse cx="128" cy="190" rx="9" ry="14" fill="#141c26"/><ellipse cx="128" cy="190" rx="5" ry="9" fill="#d9a441"/>
<ellipse cx="172" cy="190" rx="9" ry="14" fill="#141c26"/><ellipse cx="172" cy="190" rx="5" ry="9" fill="#d9a441"/>
</svg>"""


def latest_published():
    pub = [k for k in EP if EP[k]["status"] == "published"]
    pub.sort(key=lambda k: EP[k].get("date", ""), reverse=True)
    return pub[0] if pub else None


def page_top():
    lp = latest_published()
    news = ep_card(lp) if lp else ""
    return (head("別室｜あおい技術サービス事務所の読みもの",
                 "事務所の業務とは別に、言葉や伝承をたどる読みものを集めた部屋。伝説・神話をたどる「伝承の間」と、一つの言葉から古代と名著へ遡る「教養の間」があります。",
                 "/bessitsu/")
            + nav("top")
            + f"""<main>
<section class="band hero"><div class="in">
<h1>別室</h1>
<p class="lead">事務所の書斎の奥にある、読みもののための部屋です。化学物質管理・作業環境管理の業務のご案内とは別に、言葉や伝承をたどる記事をここに集めています。</p>
<div class="doors">
<a class="door" href="/bessitsu/densho/">{DOOR_DENSHO}<strong>伝承の間</strong><span>語り継がれた伝説・神話・怪異を、原典と地図でたどる</span></a>
<a class="door" href="/bessitsu/kyoyo/">{DOOR_KYOYO}<strong>教養の間</strong><span>一つの言葉から古代へ遡り、名著と学問の地図へ</span></a>
</div>
<p class="note">記事そのものは note で公開しています。ここは、記事どうしのつながりと、高校・大学の学びとの関係を眺めるための地図です。</p>
</div></section>
<section class="band"><div class="in">
<h2>教養の間の新着</h2>
{news}
<p class="note"><a href="{e(D["magazine"])}" target="_blank" rel="noopener">note のマガジン「教養の間」</a>にも、公開した回をまとめています。</p>
</div></section>
</main>
""" + FOOT + "</body>\n</html>\n")


def page_densho():
    return (head("伝承の間｜別室", "語り継がれた伝説・神話・怪異を、原典と地図でたどる部屋。", "/bessitsu/densho/")
            + nav("densho")
            + """<main>
<section class="band hero"><div class="in">
<div class="crumb"><a href="/bessitsu/" style="color:#b9c7d8">別室</a> ／ 伝承の間</div>
<h1>伝承の間</h1>
<p class="lead">語り継がれた伝説・神話・怪異を、原典と地図でたどる部屋です。ただいま支度をしています。</p>
<p class="lead">それまでのあいだ、記事は事務所の note で読めます。</p>
<p style="margin-top:18px"><a href="https://note.com/aoi_s_office" target="_blank" rel="noopener">note で伝説の記事を読む ↗</a></p>
</div></section>
<section class="band"><div class="in">
<p>言葉の由来から古代と名著へ遡る読みものは、となりの<a href="/bessitsu/kyoyo/">教養の間</a>にあります。</p>
</div></section>
</main>
""" + FOOT + "</body>\n</html>\n")


# ---------- 教養の間 ----------
def page_kyoyo():
    mapdata = {
        "F": {f["id"]: {"n": f["name"], "hs": f["hs_short"], "un": f["un_short"], "w": f["wide"], "nw": f["narrow"]} for f in FIELDS},
        "E": {k: {"t": x["title"], "f": x["fields"], "b": x["books"], "q": x["q"], "s": x["status"],
                  "u": x.get("url", ""), "l": x.get("label", "")} for k, x in EP.items()},
    }
    fl = "".join(
        f'<li><a href="/bessitsu/kyoyo/{f["id"]}/"><b>{e(f["name"])}</b>'
        f'<small>高校：{e(f["hs_short"])}／大学：{e(f["un_short"])}</small></a></li>' for f in FIELDS)
    eps = "".join(ep_card(k) for k in order(list(EP)))
    js = MAP_JS.replace("__DATA__", json.dumps(mapdata, ensure_ascii=False))
    return (head("教養の間｜別室",
                 "高校の教科と大学の学問を、ことばを入口に行き来する地図。六つの分野と、それをつなぐ連載の回。",
                 "/bessitsu/kyoyo/")
            + nav("kyoyo")
            + f"""<main>
<section class="band maphead"><div class="in">
<div class="crumb"><a href="/bessitsu/">別室</a> ／ 教養の間</div>
<h1>教養の間</h1>
<p class="lead">高校の教科と大学の学問を、ことばを入口に行き来するための地図です。箱を押すと分野のページへ、線の上の言葉を押すと、その二つの分野をつなぐ回が出てきます。</p>
<svg id="map" role="group" aria-label="教養の俯瞰図：六つの分野と、それをつなぐ回"></svg>
<div class="legend"><span><i></i>公開した回</span><span><i class="p"></i>これから書く回</span></div>
<div id="panel" class="panel" hidden></div>
</div></section>
<section class="band"><div class="in">
<h2>六つの分野</h2>
<p class="note">どの分野のページも「高校では」「大学では」「この連載では」の三段です。高校は現行の学習指導要領（平成30年告示）、大学は日本学術会議の分野別の参照基準を骨組みにしています。</p>
<ul class="fieldlist">{fl}</ul>
</div></section>
<section class="band" style="padding-top:0"><div class="in">
<h2>この連載の回</h2>
<p class="note">連載「ことばの地層」（仮題）は、毎回一つの言葉を入口に古代へ遡り、名著の一節にたどり着きます。予定の回は、書く前に名著と語源を一つずつ確かめるため、題が変わることがあります。</p>
{eps}
<p class="note"><a href="{e(D["magazine"])}" target="_blank" rel="noopener">note のマガジン「教養の間」</a></p>
</div></section>
</main>
""" + FOOT + f"<script>\n{js}\n</script>\n</body>\n</html>\n")


MAP_JS = r"""{
const D=__DATA__,F=D.F,E=D.E;
const L=Object.entries(E).filter(([k,x])=>x.f.length===2);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const svg=document.getElementById('map'),panel=document.getElementById('panel');
function draw(){
 const w=svg.clientWidth||700,nar=w<600,cols=nar?2:3,rows=nar?3:2;
 const gx=nar?40:56,gy=nar?64:70,bw=(w-gx*(cols-1))/cols,bh=nar?84:92;
 const H=rows*bh+(rows-1)*gy+4;
 svg.setAttribute('viewBox',`0 0 ${w} ${H}`);
 const pos=k=>{const [c,r]=nar?F[k].nw:F[k].w;return {x:c*(bw+gx),y:r*(bh+gy)+2}};
 const fs=nar?12:13.5;let s='';
 for(const [k,x] of L){
  const A=pos(x.f[0]),B=pos(x.f[1]);let d,lx,ly,anc='middle';
  if(A.y===B.y){const l=Math.min(A.x,B.x)+bw,r=Math.max(A.x,B.x);d=`M${l} ${A.y+bh/2}H${r}`;lx=(l+r)/2;ly=A.y+bh/2-9}
  else if(A.x===B.x){const t=Math.min(A.y,B.y)+bh,u=Math.max(A.y,B.y);d=`M${A.x+bw/2} ${t}V${u}`;lx=A.x+bw/2+8;ly=(t+u)/2+5;anc='start'}
  else{const top=A.y<B.y?A:B,bot=A.y<B.y?B:A,rt=top.x<bot.x;const x1=top.x+(rt?bw*0.82:bw*0.18),y1=top.y+bh,x2=bot.x+(rt?bw*0.18:bw*0.82),y2=bot.y;const mx=(x1+x2)/2,my=(y1+y2)/2;d=`M${x1} ${y1}C${x1} ${my} ${x2} ${my} ${x2} ${y2}`;lx=mx;ly=my-8}
  const pub=x.s==='published';
  const st=pub?'stroke="var(--shu)" stroke-width="3"':'stroke="var(--plan)" stroke-width="2" stroke-dasharray="5 4"';
  s+=`<g class="lk" tabindex="0" role="button" aria-label="${esc(x.t)}（${pub?'公開':'予定'}）" data-e="${k}"><path class="vis" d="${d}" fill="none" ${st}/><path d="${d}" fill="none" stroke="transparent" stroke-width="18"/><text x="${lx}" y="${ly}" text-anchor="${anc}" font-size="${nar?13:14}" font-weight="700" fill="${pub?'var(--shu)':'var(--ink)'}" style="paint-order:stroke" stroke="var(--aitint)" stroke-width="5">${esc(x.l)}</text></g>`;
 }
 for(const k in F){const p=pos(k),f=F[k];
  s+=`<a class="box" href="/bessitsu/kyoyo/${k}/" aria-label="${esc(f.n)}のページへ"><rect x="${p.x+1}" y="${p.y}" width="${bw-2}" height="${bh}" rx="8" fill="var(--bg)" stroke="var(--line)" stroke-width="1.25"/>
  <text x="${p.x+bw/2}" y="${p.y+28}" text-anchor="middle" font-family="Shippori Mincho B1,serif" font-size="${nar?16:18}" font-weight="800" fill="var(--ink)">${esc(f.n)}</text>
  <text x="${p.x+12}" y="${p.y+bh-34}" font-size="${fs}" fill="var(--ink)"><tspan fill="var(--ai)" font-weight="700">高校 </tspan>${esc(f.hs)}</text>
  <text x="${p.x+12}" y="${p.y+bh-14}" font-size="${fs}" fill="var(--sub)"><tspan fill="var(--ai)" font-weight="700">大学 </tspan>${esc(f.un)}</text></a>`;}
 svg.innerHTML=s;
}
new ResizeObserver(draw).observe(svg);draw();
function showEp(k){const x=E[k];panel.hidden=false;
 const go=x.s==='published'?`<p style="margin:10px 0 0"><a href="${esc(x.u)}" target="_blank" rel="noopener">note で読む ↗</a></p>`:`<p class="note" style="margin:10px 0 0">${x.s==='next'?'次に公開する回です。':'これから書く回です。題は変わることがあります。'}</p>`;
 panel.innerHTML=`<h3>${esc(x.t)}</h3><div>${esc(x.q)}</div><div class="tags">${x.f.map(f=>`<a class="tag" href="/bessitsu/kyoyo/${f}/">${esc(F[f].n)}</a>`).join('')}<span class="tag shu">名著：${esc(x.b)}</span></div>${go}`;}
svg.addEventListener('click',ev=>{const l=ev.target.closest('.lk');if(l)showEp(l.dataset.e)});
svg.addEventListener('keydown',ev=>{if(ev.key!=='Enter'&&ev.key!==' ')return;const l=ev.target.closest('.lk');if(l){ev.preventDefault();showEp(l.dataset.e)}});
}"""


# ---------- 分野のページ ----------
def item_html(it):
    body = ""
    if it.get("quote"):
        body += f'<p><q>{e(it["quote"])}</q></p>'
    if it.get("text"):
        body += f'<p>{e(it["text"])}</p>'
    src = SRC[it["src"]]
    where = f'<span class="where">{e(it["where"])}｜<a href="{e(src["url"])}" target="_blank" rel="noopener">出典</a></span>'
    chips = "".join(ep_chip(k) for k in order(it["eps"]))
    if it.get("densho"):
        chips += '<a class="read" href="/bessitsu/densho/">伝承の間へ</a>'
    if not chips:
        chips = '<span class="read none">この連載ではまだ扱っていません</span>'
    subj = f'<span class="subj">{e(it["subject"])}</span>' if it.get("subject") else ""
    return f'<li class="it" id="{e(it["id"])}">{subj}<b>{e(it["head"])}</b>{body}{where}<div class="reads">{chips}</div></li>'


def page_field(f):
    fid = f["id"]
    mini = "".join(
        f'<a href="/bessitsu/kyoyo/{g["id"]}/"{" aria-current=\"page\"" if g["id"] == fid else ""}>{e(g["name"])}</a>'
        for g in FIELDS)
    hs = "".join(item_html(it) for it in f["hs"])
    un = "".join(item_html(it) for it in f["un"])
    # この連載では：この分野を通る回と、触れている項目
    touched = {}
    for side, items in (("高校", f["hs"]), ("大学", f["un"])):
        for it in items:
            for k in it["eps"]:
                touched.setdefault(k, []).append((side, it))
    keys = set(touched) | {k for k, x in EP.items() if fid in x["fields"]}
    cards = ""
    for k in order(list(keys)):
        lis = "".join(
            f'<li>{side}：<a href="#{e(it["id"])}">{e((it.get("subject") + " " if it.get("subject") else "") + it["head"])}</a></li>'
            for side, it in touched.get(k, []))
        cards += ep_card(k, f"<ul>{lis}</ul>" if lis else "")
    basis = "".join(
        f'<li><a href="{e(SRC[s]["url"])}" target="_blank" rel="noopener">{e(SRC[s]["title"])}</a></li>' for s in f["un_basis"])
    hs_src = sorted({it["src"] for it in f["hs"]}, key=list(SRC).index)
    hs_basis = "".join(
        f'<li><a href="{e(SRC[s]["url"])}" target="_blank" rel="noopener">{e(SRC[s]["title"])}</a></li>' for s in hs_src)
    return (head(f"{f['name']}｜教養の間｜別室",
                 f"{f['name']}の分野を、高校の学習指導要領・大学の参照基準・連載の回の三段で見る。",
                 f"/bessitsu/kyoyo/{fid}/")
            + nav("kyoyo")
            + f"""<main>
<section class="band fhead"><div class="in">
<div class="crumb"><a href="/bessitsu/">別室</a> ／ <a href="/bessitsu/kyoyo/">教養の間</a> ／ {e(f['name'])}</div>
<h1>{e(f['name'])}</h1>
<p class="lead">{e(f['intro'])}</p>
<div class="mini">{mini}</div>
</div></section>
<section class="band"><div class="in cols">
<div class="col"><h2>高校では</h2>
<p class="subjects">{e(f['hs_subjects'])}</p>
<p class="basis">学習指導要領（平成30年告示）から、この連載に関わる箇所を選んでいます。「」の中は本文のままです。</p>
<ul class="items">{hs}</ul>
</div>
<div class="col"><h2>大学では</h2>
<p class="basis">{e(f['un_note'])}</p>
<ul class="items">{un}</ul>
</div>
<div class="col"><h2>この連載では</h2>
<p class="basis">この分野を通る回と、その回が触れている高校・大学の項目です。</p>
{cards}
</div>
</div></section>
<section class="band" style="padding-top:0"><div class="in">
<h2 style="font-size:20px">このページの出典</h2>
<ul class="srcs">{hs_basis}{basis}<li><a href="{e(SRC['mext_kaisetsu']['url'])}" target="_blank" rel="noopener">{e(SRC['mext_kaisetsu']['title'])}</a></li><li><a href="{e(SRC['scj_list']['url'])}" target="_blank" rel="noopener">{e(SRC['scj_list']['title'])}</a></li></ul>
<p class="note">大学の欄の説明は参照基準の要約で、文責は当事務所にあります。正確な文言は各 PDF でご確認ください。</p>
</div></section>
</main>
""" + FOOT + "</body>\n</html>\n")


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    print("wrote", p.relative_to(ROOT.parent))


def check():
    for f in FIELDS:
        for it in f["hs"] + f["un"]:
            assert it["src"] in SRC, it["id"]
            for k in it["eps"]:
                assert k in EP, (it["id"], k)
    for k, x in EP.items():
        for g in x["fields"]:
            assert g in F, (k, g)
        if x["status"] == "published":
            assert x.get("url"), k


if __name__ == "__main__":
    check()
    write("index.html", page_top())
    write("densho/index.html", page_densho())
    write("kyoyo/index.html", page_kyoyo())
    for f in FIELDS:
        write(f"kyoyo/{f['id']}/index.html", page_field(f))
