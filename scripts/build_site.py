#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AIKitBase v4 static site generator.
Single source of truth for affiliate links: data/offers_config.json
Run: python3 scripts/build_site.py
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from catalog_data import (  # noqa: E402
    ALTERNATIVES,
    CATEGORIES,
    LANGS,
    LANG_META,
    LEGACY_TOOL_META,
    NEW_TOOLS,
    NEW_VS,
    UI,
    WORKFLOWS,
)
from earn_data import (  # noqa: E402
    AFFILIATE_PROGRAMS,
    AFFILIATE_TRAPS,
    EARN_EXTRA_TRACKS,
    EARN_HOME_COPY,
)

SITE_BASE = "https://aikitbase.com"
TODAY = "2026-12-28"
VERIFICATION_META = (
    '  <meta name="p:domain_verify" content="1b60dd43ab403600545c07c3feda8d33"/>\n'
    '  <meta name="mitgo-verification" content="b8cf6032-2546-4f8e-b727-ef3dcaa016a6" />\n'
)
GOOGLE_FONTS_LINK = (
    '  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">\n'
)



def fmt_price(price: str, lang: str) -> str:
    if lang == "ru":
        return (price
                .replace("Check site", "На сайте (USD)")
                .replace("/mo", "/мес")
                .replace("self-host", "свой VDS"))
    return price


def esc(text: str) -> str:
    return html.escape(str(text or ""), quote=True)


def loc(obj, lang: str, fallback: str = "en"):
    if isinstance(obj, dict):
        return obj.get(lang) or obj.get(fallback) or next(iter(obj.values()), "")
    return obj


def rel_prefix(depth: int) -> str:
    return "../" * depth if depth > 0 else ""


def load_inputs():
    offers_data = json.loads((ROOT / "data/offers_config.json").read_text(encoding="utf-8"))
    snapshot = json.loads((ROOT / "data/legacy_snapshot.json").read_text(encoding="utf-8"))
    return offers_data["offers"], snapshot


def offer_href(offer_key: str, src: str, depth: int, offers: dict) -> tuple[str, str]:
    info = offers.get(offer_key, {})
    gw = info.get("gateway", "go")
    prefix = rel_prefix(depth)
    if gw == "out":
        return f"{prefix}out/{offer_key}/index.html?src={esc(src)}", "out"
    return f"{prefix}go/{offer_key}?src={esc(src)}", "go"


def extract_legacy_tool_summary(main_html: str) -> dict:
    """Pull structured pieces cleanly from legacy tool HTML."""
    h1 = re.search(r"<h1>(.*?)</h1>", main_html, re.S)
    badge = re.search(r'<span class="badge">(.*?)</span>', main_html, re.S)
    leads = re.findall(r'<p class="lead">(.*?)</p>', main_html, re.S)
    tiers = re.findall(r'<div class="tier">(.*?)</div>', main_html, re.S)
    features = re.findall(r"<li>(.*?)</li>", main_html, re.S)
    prompt = re.search(r'<div class="prompt-box"[^>]*>(.*?)</div>', main_html, re.S)
    faqs = re.findall(r'<div class="faq-item"><h3>(.*?)</h3><div class="prose"><p>(.*?)</p></div></div>', main_html, re.S)
    strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
    badge_txt = strip(badge.group(1)) if badge else ""
    parts = [p.strip() for p in badge_txt.split("•")]
    category_lbl = parts[0] if parts else "AI Tool"
    domain = parts[1] if len(parts) > 1 else ""
    return {
        "name": strip(h1.group(1)) if h1 else "",
        "category_lbl": category_lbl,
        "domain": domain,
        "leads": [strip(x) for x in leads if strip(x)],
        "tiers": [strip(x) for x in tiers if strip(x)],
        "features": [strip(x) for x in features if strip(x)],
        "prompt": strip(prompt.group(1)) if prompt else "",
        "faqs": [(strip(q), strip(a)) for q, a in faqs],
    }


def write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def hreflang_block(page_rel: str) -> str:
    """page_rel example: 'tools/submagic/' or '' for language hub."""
    lines = []
    for l in LANGS:
        url = f"{SITE_BASE}/{l}/{page_rel}"
        lines.append(f'  <link rel="alternate" hreflang="{l}" href="{url}">')
    lines.append(f'  <link rel="alternate" hreflang="x-default" href="{SITE_BASE}/en/{page_rel}">')
    return "\n".join(lines) + "\n"


def render_header(lang: str, depth: int, page_rel: str, active_nav: str = "", is_root: bool = False) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    home_href = f"{p}index.html" if not is_root else "index.html"
    lang_home = f"{p}{lang}/index.html"
    nav_items = [
        ("tools", f"{lang_home}#catalog", u["nav_tools"]),
        ("workflows", f"{p}{lang}/workflows/index.html", u["nav_workflows"]),
        ("vs", f"{lang_home}#comparisons", u["nav_vs"]),
        ("alternatives", f"{p}{lang}/alternatives/index.html", u["nav_alt"]),
        ("guides", f"{lang_home}#guides", u["nav_guides"]),
        ("earn", f"{p}{lang}/earn/index.html", u["nav_earn"]),
    ]
    nav_html = "".join(
        f'<a href="{href}"{" class=\"active\"" if key == active_nav else ""}>{esc(label)}</a>'
        for key, href, label in nav_items
    )
    if is_root:
        lang_html = "".join(
            f'<a class="lang-pill{" active" if l == "en" else ""}" href="{l}/index.html">{l.upper()}</a>'
            for l in LANGS
        )
    else:
        target_rel = page_rel + "index.html" if (page_rel.endswith("/") or page_rel == "") else page_rel
        lang_html = "".join(
            f'<a class="lang-pill{" active" if l == lang else ""}" href="{p}{l}/{target_rel}">{l.upper()}</a>'
            for l in LANGS
        )
    return f"""  <header class="topbar">
    <div class="wrap topbar-inner">
      <a class="brand" href="{home_href}">
        <span class="brand-mark">AK</span>
        <span>AIKit<span class="brand-accent">Base</span></span>
      </a>
      <nav class="main-nav" aria-label="Primary">{nav_html}</nav>
      <div class="lang-switch" aria-label="Language">{lang_html}</div>
    </div>
  </header>"""


def render_digest_section(lang: str) -> str:
    # Strict 152-FZ compliance: zero email collection on /ru/
    if lang == "ru":
        return """<section class="panel panel-dark" id="ru-self-serve">
  <div class="eyebrow" style="color:#5eead4;">Self-Serve • Без звонков и переписок</div>
  <h2>Готовые материалы и AI-агенты для самостоятельного запуска</h2>
  <p class="lead">Заберите бесплатный промпт для разбора входящих заявок в Telegram-боте, либо откройте готовый пакет 5 JSON-сценариев для n8n и закрытый клуб с разборами лимитов и связок.</p>
  <div class="btn-row">
    <a class="btn btn-primary" href="https://web.tribute.tg/p/O5n" target="_blank" rel="noopener">Пакет 5 AI-агентов (n8n) →</a>
    <a class="btn btn-secondary" href="https://web.tribute.tg/s/1gAT" target="_blank" rel="noopener">Закрытый клуб (690 ₽/мес) →</a>
    <a class="btn btn-secondary" href="https://t.me/AIToolsAgentsHubBot?start=gift_lead_agent" target="_blank" rel="noopener">Бесплатный шаблон в боте</a>
  </div>
</section>"""
    u = UI[lang]
    return f"""<section class="panel" aria-label="Email Digest">
  <h3>{esc(u['digest_title'])}</h3>
  <p class="lead">{esc(u['digest_lead'])}</p>
  <form id="doi-subscribe-form" action="/api/subscribe" method="post" data-lang="{lang}" data-ok-msg="{esc(u['digest_ok'])}">
    <div class="form-row">
      <input class="input" type="email" name="email" required placeholder="you@company.com" aria-label="Email">
      <button class="btn btn-primary" type="submit">{esc(u['digest_btn'])}</button>
    </div>
    <label style="display:block; margin-top:10px; font-size:0.84rem; color:var(--text-muted);">
      <input type="checkbox" required> {esc(u['digest_consent'])}
    </label>
    <p id="doi-status" style="margin:10px 0 0; color:var(--ok); font-weight:600;"></p>
  </form>
</section>"""


def render_footer(lang: str, depth: int) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    return f"""  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-col">
          <div class="brand" style="margin-bottom:10px;">
            <span class="brand-mark">AK</span>
            <span>AIKit<span class="brand-accent">Base</span></span>
          </div>
          <p style="margin:0; max-width:44ch;">{esc(u['footer_tagline'])}</p>
          <p class="disclosure-note">{esc(u['lbl_affiliate_note'])}</p>
        </div>
        <div class="footer-col">
          <h4>{esc(u['footer_col_dir'])}</h4>
          <ul class="footer-links">
            <li><a href="{p}{lang}/index.html#catalog">{esc(u['nav_tools'])}</a></li>
            <li><a href="{p}{lang}/workflows/index.html">{esc(u['nav_workflows'])}</a></li>
            <li><a href="{p}{lang}/alternatives/index.html">{esc(u['nav_alt'])}</a></li>
            <li><a href="{p}{lang}/earn/index.html">{esc(u['nav_earn'])}</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>{esc(u['footer_col_legal'])}</h4>
          <ul class="footer-links">
            <li><a href="{p}{lang}/legal/privacy/index.html">{esc(u['privacy'])}</a></li>
            <li><a href="{p}{lang}/legal/disclosure/index.html">{esc(u['disclosure'])}</a></li>
            <li><a href="{p}{lang}/legal/cookies/index.html">{esc(u['cookies'])}</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 AIKitBase • {esc(u['lbl_verified'])}: {TODAY}</span>
        <span>{' · '.join(f'<a href="{p}{l}/index.html">{l.upper()}</a>' for l in LANGS)}</span>
      </div>
    </div>
  </footer>"""


def render_page(
    *,
    lang: str,
    depth: int,
    page_rel: str,
    title: str,
    description: str,
    body_html: str,
    active_nav: str = "",
    canonical_url: str | None = None,
    ld_json_list: list[str] | None = None,
    include_digest: bool = True,
    is_root: bool = False,
) -> str:
    p = rel_prefix(depth)
    canonical = canonical_url or (f"{SITE_BASE}/" if is_root else f"{SITE_BASE}/{lang}/{page_rel}")
    # Honor 152-FZ strictly on /ru/: no external Google Fonts request!
    fonts_html = "" if lang == "ru" else GOOGLE_FONTS_LINK
    ld_html = "\n".join(f'  <script type="application/ld+json">{blk}</script>' for blk in (ld_json_list or []))
    digest_html = render_digest_section(lang) if include_digest else ""
    alt_links = hreflang_block("" if is_root else page_rel)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
{VERIFICATION_META}  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="icon" type="image/svg+xml" href="{p}assets/favicon.svg">
  <link rel="canonical" href="{canonical}">
{alt_links}{fonts_html}  <link rel="stylesheet" href="{p}assets/style.css">
{ld_html}
</head>
<body>
{render_header(lang, depth, page_rel, active_nav=active_nav, is_root=is_root)}
  <main class="wrap">
{body_html}
{digest_html}
  </main>
{render_footer(lang, depth)}
  <script src="{p}assets/app.js" defer></script>
</body>
</html>
"""


def build_all_tools(snapshot: dict) -> list[dict]:
    """Combine 10 legacy tools + 9 new Tier-1 tools into unified list."""
    tools: list[dict] = []
    # Legacy 10 tools first (preserve order & slugs)
    for slug, meta in LEGACY_TOOL_META.items():
        per_lang = {}
        for l in LANGS:
            legacy = snapshot["legacy_pages"][l]["tools"].get(slug, {})
            parsed = extract_legacy_tool_summary(legacy.get("main_html", ""))
            per_lang[l] = parsed
        base_en = per_lang["en"]
        tools.append({
            "slug": slug,
            "name": base_en["name"] or slug,
            "domain": base_en["domain"],
            "category": meta["category"],
            "offer_global": meta["offer_global"],
            "offer_ru": meta["offer_ru"],
            "gateway": "go",
            "commercial_ok": meta["commercial_ok"],
            "ru_ok": meta["ru_ok"],
            "est_price_usd": meta["est_price_usd"],
            "price_badge": meta["price_badge"],
            "alt_callout": meta.get("alt_callout"),
            "is_new": False,
            "verified_at": TODAY,
            "per_lang": per_lang,
        })
    # New 9 Tier-1 tools
    for item in NEW_TOOLS:
        per_lang = {}
        for l in LANGS:
            per_lang[l] = {
                "name": item["name"],
                "category_lbl": loc(CATEGORIES[item["category"]], l),
                "domain": item["domain"],
                "leads": [loc(item["tagline"], l)],
                "tiers": loc(item["tiers"], l),
                "features": loc(item["features"], l),
                "prompt": loc(item["prompt"], l),
                "faqs": loc(item["faq"], l),
                "best_for": loc(item["best_for"], l),
                "skip_if": loc(item["skip_if"], l),
            }
        tools.append({
            "slug": item["slug"],
            "name": item["name"],
            "domain": item["domain"],
            "category": item["category"],
            "offer_global": item["offer_global"],
            "offer_ru": item["offer_ru"],
            "gateway": item["gateway"],
            "commercial_ok": item["commercial_ok"],
            "ru_ok": item["ru_ok"],
            "est_price_usd": item["est_price_usd"],
            "price_badge": item["price_badge"],
            "alt_callout": None,
            "is_new": True,
            "verified_at": item["verified_at"],
            "per_lang": per_lang,
        })
    return tools


def render_tool_card(tool: dict, lang: str, depth: int, offers: dict, prefix_lang: bool = False) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    data = tool["per_lang"][lang]
    cat_label = loc(CATEGORIES[tool["category"]], lang)
    tagline = data["leads"][0] if data["leads"] else ""
    price_txt = loc(tool["price_badge"], lang)
    offer_key = tool["offer_ru"] if lang == "ru" else tool["offer_global"]
    go_url, _ = offer_href(offer_key, f"site_{lang}_card_{tool['slug']}", depth, offers)
    detail_url = f"{p}{lang}/tools/{tool['slug']}/index.html" if prefix_lang else f"tools/{tool['slug']}/index.html"
    search_blob = f"{tool['name']} {cat_label} {tagline} {tool['domain']} {'ru cis' if tool['ru_ok'] else ''}".lower()
    badge_cls = "status-ok" if tool["ru_ok"] else "status-info"
    badge_txt = u["tag_ru_ok"] if tool["ru_ok"] else u["tag_tier1"]
    return f"""<article class="card tool-card" data-category="{tool['category']}" data-commercial="{'1' if tool['commercial_ok'] else '0'}" data-ru="{'1' if tool['ru_ok'] else '0'}" data-search="{esc(search_blob)}">
  <div class="card-body">
    <div class="meta-row">
      <span class="cat-tag">{esc(cat_label)}</span>
      <span class="status-tag {badge_cls}">{esc(badge_txt)}</span>
    </div>
    <h3><a href="{detail_url}" style="color:var(--text);">{esc(tool['name'])}</a></h3>
    <p class="card-desc">{esc(tagline)}</p>
    <div class="card-price">{esc(price_txt)}</div>
  </div>
  <div class="card-footer">
    <a class="btn btn-primary btn-sm" href="{detail_url}">{esc(u['btn_review'])}</a>
    <a class="btn btn-secondary btn-sm" href="{go_url}" data-go-offer="{offer_key}" data-go-src="site_{lang}_card_{tool['slug']}" rel="nofollow sponsored">{esc(u['btn_visit'])}</a>
  </div>
</article>"""


def render_estimator(lang: str, depth: int, offers: dict, tools_by_slug: dict, prefix_lang: bool = False) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    tabs_html = "".join(
        f'<button type="button" class="est-tab{" active" if i == 0 else ""}" data-est-tab="{wf["slug"]}">{esc(loc(wf["title"], lang).split(":")[0])}</button>'
        for i, wf in enumerate(WORKFLOWS)
    )
    first = WORKFLOWS[0]
    first_url = f"{p}{lang}/workflows/{first['slug']}/index.html" if prefix_lang else f"workflows/{first['slug']}/index.html"
    items_html = ""
    for t_ref in first["tools"]:
        t = tools_by_slug[t_ref["slug"]]
        t_url = f"{p}{lang}/tools/{t['slug']}/index.html" if prefix_lang else f"tools/{t['slug']}/index.html"
        items_html += f"""<div class="est-item">
  <div><a class="est-item-name" href="{t_url}">{esc(t['name'])}</a><div class="est-item-role">{esc(loc(t_ref['role'], lang))}</div></div>
  <span class="est-item-price">{esc(fmt_price(t_ref['price'], lang))}</span>
</div>"""
    return f"""<section class="panel panel-dark" id="stack-estimator" data-lang="{lang}" data-prefix="{p}{lang + '/' if prefix_lang else ''}">
  <div class="eyebrow" style="color:#5eead4;">{esc(u['nav_workflows'])}</div>
  <h2>{esc(u['sec_stacks_title'])}</h2>
  <p class="lead">{esc(u['sec_stacks_sub'])}</p>
  <div class="estimator-tabs" role="tablist">{tabs_html}</div>
  <div class="est-body">
    <div class="est-tools" id="est-tools-list">{items_html}</div>
    <div class="est-summary">
      <div class="est-item-role">{esc(u['lbl_est_total'])}</div>
      <div class="est-total" id="est-total-val">{esc(first['est_label_usd'])} <span style="font-size:0.95rem;color:var(--term-muted);">{esc(u['est_per_mo'])}</span></div>
      <p style="font-size:0.83rem;margin:8px 0 16px;">{esc(u['lbl_est_note'])}</p>
      <a class="btn btn-primary btn-block" id="est-open-wf" href="{first_url}">{esc(u['btn_open_wf'])}</a>
    </div>
  </div>
</section>"""


def render_catalog_section(lang: str, depth: int, tools: list[dict], offers: dict, prefix_lang: bool = False) -> str:
    u = UI[lang]
    pills = "".join(
        f'<button type="button" class="filter-pill{" active" if c == "all" else ""}" data-cat-filter="{c}">{esc(loc(CATEGORIES[c], lang))}</button>'
        for c in ["all", "video", "voice", "automation", "marketing", "workspace"]
    )
    cards = "\n".join(render_tool_card(t, lang, depth, offers, prefix_lang=prefix_lang) for t in tools)
    return f"""<section class="section" id="catalog">
  <div class="section-head">
    <div>
      <h2>{esc(u['sec_catalog_title'])}</h2>
      <p class="section-sub">{esc(u['sec_catalog_sub'])}</p>
    </div>
    <span class="result-count" id="catalog-count">{len(tools)} {esc(u['count_suffix'])}</span>
  </div>
  <div class="catalog-controls">
    <div class="search-row">
      <input type="search" id="catalog-search" class="search-input" placeholder="{esc(u['search_placeholder'])}" aria-label="{esc(u['search_placeholder'])}">
      <button type="button" class="filter-pill" id="filter-ru-only" data-ru-toggle="1">{esc(u['filter_ru'])}</button>
    </div>
    <div class="filter-pills" role="group" aria-label="Categories">{pills}</div>
  </div>
  <div class="grid" id="catalog-grid">
{cards}
  </div>
</section>"""


def render_vs_cards(lang: str, depth: int, snapshot: dict, prefix_lang: bool = False) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    cards = []
    # 5 new high-intent pairs first
    for vs in NEW_VS:
        href = f"{p}{lang}/vs/{vs['slug']}/index.html" if prefix_lang else f"vs/{vs['slug']}/index.html"
        cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(vs['name_a'])} vs {esc(vs['name_b'])}</span><span class="status-tag status-info">2026</span></div>
    <h3><a href="{href}" style="color:var(--text);">{esc(loc(vs['title'], lang))}</a></h3>
    <p class="card-desc">{esc(loc(vs['lead'], lang))}</p>
  </div>
  <div class="card-footer"><a class="btn btn-secondary btn-sm" href="{href}">{esc(u['btn_compare'])}</a></div>
</article>""")
    # 3 legacy pairs preserved
    for slug in ["cursor-ai-vs-claude-workspace", "gamma-slides-vs-notion-ai-brain", "heygen-avatars-vs-elevenlabs-voice"]:
        legacy = snapshot["legacy_pages"][lang]["vs"].get(slug, {})
        href = f"{p}{lang}/vs/{slug}/index.html" if prefix_lang else f"vs/{slug}/index.html"
        cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(u['nav_vs'])}</span></div>
    <h3><a href="{href}" style="color:var(--text);">{esc(legacy.get('title', slug))}</a></h3>
    <p class="card-desc">{esc((legacy.get('description') or '')[:180])}</p>
  </div>
  <div class="card-footer"><a class="btn btn-secondary btn-sm" href="{href}">{esc(u['btn_compare'])}</a></div>
</article>""")
    return "\n".join(cards)


def render_alt_cards(lang: str, depth: int, prefix_lang: bool = False) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    cards = []
    for alt in ALTERNATIVES:
        href = f"{p}{lang}/alternatives/{alt['slug']}/index.html" if prefix_lang else f"alternatives/{alt['slug']}/index.html"
        cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(alt['target'])}</span><span class="status-tag status-ok">{esc(u['nav_alt'])}</span></div>
    <h3><a href="{href}" style="color:var(--text);">{esc(loc(alt['title'], lang))}</a></h3>
    <p class="card-desc">{esc(loc(alt['summary'], lang))}</p>
  </div>
  <div class="card-footer"><a class="btn btn-secondary btn-sm" href="{href}">{esc(u['btn_alt'])}</a></div>
</article>""")
    return "\n".join(cards)


def render_wf_cards(lang: str, depth: int, prefix_lang: bool = False) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    cards = []
    for wf in WORKFLOWS:
        href = f"{p}{lang}/workflows/{wf['slug']}/index.html" if prefix_lang else f"workflows/{wf['slug']}/index.html"
        cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{len(wf['tools'])} {'сервиса' if lang == 'ru' else 'tools'}</span><span class="status-tag status-info">{esc(wf['est_label_usd'])}</span></div>
    <h3><a href="{href}" style="color:var(--text);">{esc(loc(wf['title'], lang))}</a></h3>
    <p class="card-desc">{esc(loc(wf['summary'], lang))}</p>
  </div>
  <div class="card-footer"><a class="btn btn-primary btn-sm" href="{href}">{esc(u['btn_open_wf'])}</a></div>
</article>""")
    return "\n".join(cards)


def render_guide_cards(lang: str, depth: int, snapshot: dict, prefix_lang: bool = False) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    cards = []
    for slug in ["ai-stack-2026", "automation-workflows", "ai-agents-business-automation-2026"]:
        legacy = snapshot["legacy_pages"][lang]["guides"].get(slug, {})
        href = f"{p}{lang}/guides/{slug}/index.html" if prefix_lang else f"guides/{slug}/index.html"
        cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(u['nav_guides'])}</span></div>
    <h3><a href="{href}" style="color:var(--text);">{esc(legacy.get('title', slug))}</a></h3>
    <p class="card-desc">{esc((legacy.get('description') or '')[:175])}</p>
  </div>
  <div class="card-footer"><a class="btn btn-secondary btn-sm" href="{href}">{esc(u['btn_review'])} →</a></div>
</article>""")
    return "\n".join(cards)



def render_affiliate_table(lang: str, depth: int, offers: dict, tools_by_slug: dict, prefix_lang: bool = False) -> str:
    p = rel_prefix(depth)
    ec = loc(EARN_HOME_COPY, lang)
    u = UI[lang]
    rows = []
    for prog in AFFILIATE_PROGRAMS:
        t_slug = prog["slug"]
        t_href = f"{p}{lang}/tools/{t_slug}/index.html" if prefix_lang else f"../tools/{t_slug}/index.html"
        go_url, _ = offer_href(prog["offer_key"], f"site_{lang}_aff_{t_slug}", depth, offers)
        mkt_badge = "status-ok" if prog["market"] == "ru" else "status-info"
        mkt_txt = "RUB" if prog["market"] == "ru" else "USD"
        rows.append(
            f'<tr class="aff-row" data-aff-market="{prog["market"]}">'
            f'<td><strong><a href="{t_href}" style="color:var(--text);">{esc(prog["name"])}</a></strong>'
            f' <span class="status-tag {mkt_badge}" style="margin-left:6px;">{mkt_txt}</span>'
            f'<div style="font-size:0.82rem;color:var(--text-muted);margin-top:3px;">{esc(loc(prog["fit"], lang))}</div></td>'
            f'<td style="font-family:var(--font-mono);font-weight:700;color:var(--accent);white-space:nowrap;">{esc(prog["commission"])}</td>'
            f'<td>{esc(loc(prog["duration"], lang))}</td>'
            f'<td><div>{esc(prog["network"])}</div><div style="font-size:0.8rem;color:var(--text-muted);">{esc(loc(prog["cookie"], lang))} · {esc(loc(prog["payout"], lang))}</div></td>'
            f'<td style="white-space:nowrap;">'
            f'<a class="btn btn-primary btn-sm" href="{esc(prog["program_url"])}" target="_blank" rel="nofollow sponsored noopener">{esc(ec["btn_join"])}</a> '
            f'<a class="btn btn-secondary btn-sm" href="{t_href}">{esc(ec["btn_review"])}</a>'
            f'</td></tr>'
        )
    traps = "".join(
        f"<li><strong>{esc(name)}:</strong> {esc(desc)}</li>"
        for name, desc in loc(AFFILIATE_TRAPS, lang)
    )
    return f"""<section class="panel" id="affiliate-programs">
  <div class="section-head" style="margin-bottom:14px;">
    <div>
      <h2>{esc(ec["table_title"])}</h2>
      <p class="section-sub">{esc(ec["table_sub"])}</p>
    </div>
    <div class="filter-pills" role="group" aria-label="Market filter">
      <button type="button" class="filter-pill active" data-aff-filter="all">{esc(ec["filter_all"])}</button>
      <button type="button" class="filter-pill" data-aff-filter="global">{esc(ec["filter_global"])}</button>
      <button type="button" class="filter-pill" data-aff-filter="ru">{esc(ec["filter_ru"])}</button>
    </div>
  </div>
  <div class="table-wrap">
    <table class="compare-table" id="affiliate-table">
      <thead><tr><th>{esc(ec["col_tool"])}</th><th>{esc(ec["col_comm"])}</th><th>{esc(ec["col_dur"])}</th><th>{esc(ec["col_net"])}</th><th>{esc(ec["col_action"])}</th></tr></thead>
      <tbody>{"".join(rows)}</tbody>
    </table>
  </div>
  <div class="verdict-box caution" style="margin-top:16px;">
    <h4>{esc(ec["traps_title"])}</h4>
    <ul class="features" style="margin:6px 0 0;">{traps}</ul>
  </div>
  <p class="disclosure-note">{esc(u["lbl_affiliate_note"])}</p>
</section>"""


def render_earn_home_section(lang: str, depth: int, snapshot: dict, prefix_lang: bool = False) -> str:
    p = rel_prefix(depth)
    ec = loc(EARN_HOME_COPY, lang)
    u = UI[lang]
    earn_hub = f"{p}{lang}/earn/index.html" if prefix_lang else "earn/index.html"
    cards = []
    # 2 new flagship recurring/system tracks first
    for tr in EARN_EXTRA_TRACKS:
        href = f"{p}{lang}/earn/{tr['slug']}/index.html" if prefix_lang else f"earn/{tr['slug']}/index.html"
        cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(loc(tr["badge"], lang))}</span><span class="status-tag status-ok">NEW</span></div>
    <h3><a href="{href}" style="color:var(--text);">{esc(loc(tr["title"], lang))}</a></h3>
    <p class="card-desc">{esc(loc(tr["summary"], lang))}</p>
    <div class="card-price">{esc(loc(tr["cost_line"], lang))}</div>
  </div>
  <div class="card-footer"><a class="btn btn-primary btn-sm" href="{href}">{esc(u["btn_open_wf"])}</a></div>
</article>""")
    # 4 existing proven tracks
    for slug in ["ai-agents-automation", "faceless-short-video", "micro-web-services", "ecommerce-decks-copy"]:
        legacy = snapshot["legacy_pages"][lang]["earn"].get(slug, {})
        href = f"{p}{lang}/earn/{slug}/index.html" if prefix_lang else f"earn/{slug}/index.html"
        cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(u["nav_earn"])}</span></div>
    <h3><a href="{href}" style="color:var(--text);">{esc(legacy.get("title", slug))}</a></h3>
    <p class="card-desc">{esc((legacy.get("description") or "")[:165])}</p>
  </div>
  <div class="card-footer"><a class="btn btn-secondary btn-sm" href="{href}">{esc(u["btn_review"])} →</a></div>
</article>""")
    return f"""<section class="section" id="earn">
  <div class="section-head">
    <div>
      <div class="eyebrow" style="margin-bottom:6px;">{esc(ec["eyebrow"])}</div>
      <h2>{esc(ec["title"])}</h2>
      <p class="section-sub">{esc(ec["sub"])}</p>
    </div>
    <div class="btn-row" style="margin-top:0;">
      <a class="btn btn-primary btn-sm" href="{earn_hub}">{esc(ec["cta_all"])}</a>
      <a class="btn btn-secondary btn-sm" href="{earn_hub}#affiliate-programs">{esc(ec["cta_aff"])}</a>
    </div>
  </div>
  <div class="grid">{"".join(cards)}</div>
</section>"""


def build_extra_earn_page(tr: dict, lang: str, offers: dict, tools_by_slug: dict) -> str:
    depth = 3
    u = UI[lang]
    steps_html = "".join(
        f'<div class="step-card"><div class="step-num">0{i}</div><div><h3>{esc(st)}</h3><p style="margin:6px 0 0;color:var(--text-secondary);">{esc(sd)}</p></div></div>'
        for i, (st, sd) in enumerate(loc(tr["steps"], lang), 1)
    )
    tool_cards = []
    for slug in tr["related_tools"]:
        t = tools_by_slug[slug]
        offer_key = t["offer_ru"] if lang == "ru" else t["offer_global"]
        go_url, _ = offer_href(offer_key, f"site_{lang}_earn_{tr['slug']}_{slug}", depth, offers)
        tool_cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(loc(CATEGORIES[t["category"]], lang))}</span><span class="status-tag status-info">{esc(loc(t["price_badge"], lang))}</span></div>
    <h3><a href="../../tools/{slug}/index.html" style="color:var(--text);">{esc(t["name"])}</a></h3>
  </div>
  <div class="card-footer">
    <a class="btn btn-primary btn-sm" href="{go_url}" data-go-offer="{offer_key}" data-go-src="site_{lang}_earn_{tr['slug']}_{slug}" rel="nofollow sponsored">{esc(u["btn_visit"])}</a>
    <a class="btn btn-secondary btn-sm" href="../../tools/{slug}/index.html">{esc(u["btn_review"])}</a>
  </div>
</article>""")
    aff_block = render_affiliate_table(lang, depth, offers, tools_by_slug, prefix_lang=True) if tr["slug"] == "recurring-ai-affiliates" else ""
    body = f"""<nav class="breadcrumbs"><a href="../../index.html">{esc(u["crumb_home"])}</a> <span>/</span> <a href="../index.html">{esc(u["nav_earn"])}</a> <span>/</span> <span>{esc(tr["slug"])}</span></nav>
<section class="hero">
  <div class="eyebrow">{esc(loc(tr["badge"], lang))}</div>
  <h1>{esc(loc(tr["title"], lang))}</h1>
  <p class="lead">{esc(loc(tr["summary"], lang))}</p>
  <div class="card-price" style="display:inline-block;margin-top:14px;">{esc(loc(tr["cost_line"], lang))}</div>
</section>
<section class="section">
  <h2>{esc("Пошаговый план" if lang == "ru" else "Step-by-Step Playbook")}</h2>
  <div class="step-list">{steps_html}</div>
</section>
{aff_block}
<section class="section">
  <h2>{esc("Инструменты для этой модели" if lang == "ru" else "Recommended Stack for This Model")}</h2>
  <div class="grid">{"".join(tool_cards)}</div>
</section>
<p class="disclosure-note">{esc(u["lbl_affiliate_note"])}</p>"""
    return render_page(
        lang=lang,
        depth=depth,
        page_rel=f"earn/{tr['slug']}/",
        title=f"{loc(tr['title'], lang)} | AIKitBase",
        description=loc(tr["summary"], lang)[:160],
        body_html=body,
        active_nav="earn",
    )


def render_hub_body(lang: str, depth: int, tools: list[dict], offers: dict, snapshot: dict, tools_by_slug: dict, is_root: bool = False) -> str:
    p = rel_prefix(depth)
    u = UI[lang]
    prefix_lang = is_root
    switch_href = f"{p}ru/index.html" if (is_root or lang != "ru") else f"{p}en/index.html"
    editions = "".join(
        f'<a class="lang-card" href="{p}{l}/index.html"><strong>{LANG_META[l]["code"]} — {LANG_META[l]["name"]}</strong><span>{esc(LANG_META[l]["short"])}</span></a>'
        for l in LANGS
    )
    return f"""<div class="notice-strip">
  <p>{esc(u['lbl_switch_banner'])}</p>
  <a class="btn btn-secondary btn-sm" href="{switch_href}">{esc(u['lbl_switch_cta'])}</a>
</div>
<section class="hero">
  <div class="hero-split">
    <div>
      <div class="eyebrow">{esc(u['eyebrow'])}</div>
      <h1>{esc(u['hero_title'])}</h1>
      <p class="lead">{esc(u['hero_lead'])}</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="#catalog">{esc(u['hero_cta_primary'])}</a>
        <a class="btn btn-secondary" href="#stack-estimator">{esc(u['hero_cta_secondary'])}</a>
      </div>
      <div class="hero-metrics">
        <div><div class="metric-val">{u['metric_1_val']}</div><div class="metric-label">{esc(u['metric_1_lbl'])}</div></div>
        <div><div class="metric-val">{u['metric_2_val']}</div><div class="metric-label">{esc(u['metric_2_lbl'])}</div></div>
        <div><div class="metric-val">{u['metric_3_val']}</div><div class="metric-label">{esc(u['metric_3_lbl'])}</div></div>
      </div>
    </div>
    <div class="hero-media">
      <img src="{p}assets/hero-architecture.jpg" alt="Modular AI workflow stack diagram" width="1280" height="720" loading="eager">
    </div>
  </div>
</section>
{render_catalog_section(lang, depth, tools, offers, prefix_lang=prefix_lang)}
{render_estimator(lang, depth, offers, tools_by_slug, prefix_lang=prefix_lang)}
<section class="section" id="workflows">
  <div class="section-head">
    <div><h2>{esc(u['sec_wf_title'])}</h2><p class="section-sub">{esc(u['sec_wf_sub'])}</p></div>
    <a class="section-link" href="{p}{lang}/workflows/index.html">{esc(u['nav_workflows'])} →</a>
  </div>
  <div class="grid-2">{render_wf_cards(lang, depth, prefix_lang=prefix_lang)}</div>
</section>
{render_earn_home_section(lang, depth, snapshot, prefix_lang=prefix_lang)}
<section class="section" id="comparisons">
  <div class="section-head">
    <div><h2>{esc(u['sec_vs_title'])}</h2><p class="section-sub">{esc(u['sec_vs_sub'])}</p></div>
  </div>
  <div class="grid">{render_vs_cards(lang, depth, snapshot, prefix_lang=prefix_lang)}</div>
</section>
<section class="section" id="alternatives">
  <div class="section-head">
    <div><h2>{esc(u['sec_alt_title'])}</h2><p class="section-sub">{esc(u['sec_alt_sub'])}</p></div>
    <a class="section-link" href="{p}{lang}/alternatives/index.html">{esc(u['nav_alt'])} →</a>
  </div>
  <div class="grid-2">{render_alt_cards(lang, depth, prefix_lang=prefix_lang)}</div>
</section>
<section class="section" id="guides">
  <div class="section-head">
    <div><h2>{esc(u['sec_guides_title'])}</h2><p class="section-sub">{esc(u['sec_guides_sub'])}</p></div>
  </div>
  <div class="grid">{render_guide_cards(lang, depth, snapshot, prefix_lang=prefix_lang)}</div>
</section>
<section class="section" id="editions">
  <h2>{esc(u['sec_editions_title'])}</h2>
  <p class="section-sub">{esc(u['sec_editions_sub'])}</p>
  <div class="lang-grid">{editions}</div>
</section>"""


def build_tool_page(tool: dict, lang: str, offers: dict, tools_by_slug: dict) -> str:
    depth = 3
    u = UI[lang]
    d = tool["per_lang"][lang]
    cat_label = loc(CATEGORIES[tool["category"]], lang)
    offer_key = tool["offer_ru"] if lang == "ru" else tool["offer_global"]
    go_url, _ = offer_href(offer_key, f"site_{lang}_{tool['slug']}", depth, offers)
    leads_html = "".join(f'<p class="lead">{esc(x)}</p>' for x in d["leads"])
    tiers_html = "".join(f'<div class="tier">{esc(t)}</div>' for t in d["tiers"])
    feats_html = "".join(f"<li>{esc(f)}</li>" for f in d["features"])
    faqs_html = "".join(
        f'<div class="faq-item"><h3>{esc(q)}</h3><div class="prose"><p>{esc(a)}</p></div></div>'
        for q, a in d["faqs"]
    )
    verdict_html = ""
    if d.get("best_for"):
        verdict_html = f"""<div class="verdict-grid">
  <div class="verdict-box good"><h4>{esc(u['lbl_verdict_good'])}</h4><p>{esc(d['best_for'])}</p></div>
  <div class="verdict-box caution"><h4>{esc(u['lbl_verdict_bad'])}</h4><p>{esc(d['skip_if'])}</p></div>
</div>"""
    alt_banner = ""
    if tool.get("alt_callout"):
        ac = loc(tool["alt_callout"], lang)
        if ac:
            alt_slug, alt_msg = ac
            alt_tool = tools_by_slug[alt_slug]
            alt_offer = alt_tool["offer_ru"] if lang == "ru" else alt_tool["offer_global"]
            alt_go, _ = offer_href(alt_offer, f"site_{lang}_alt_{tool['slug']}_to_{alt_slug}", depth, offers)
            alt_banner = f"""<section class="panel panel-accent">
  <h3>{esc(u['alt_callout_title'])}: {esc(alt_tool['name'])}</h3>
  <p class="lead" style="font-size:0.95rem;">{esc(alt_msg)}</p>
  <div class="btn-row">
    <a class="btn btn-primary btn-sm" href="../{alt_slug}/index.html">{esc(alt_tool['name'])} — {esc(u['btn_review'])}</a>
    <a class="btn btn-secondary btn-sm" href="{alt_go}" data-go-offer="{alt_offer}" data-go-src="site_{lang}_alt_{tool['slug']}_to_{alt_slug}" rel="nofollow sponsored">{esc(u['btn_visit'])}</a>
  </div>
</section>"""
    prompt_block = ""
    if d.get("prompt"):
        pid = f"tool-prompt-{tool['slug']}"
        prompt_block = f"""<section class="panel">
  <h2>{esc(u['lbl_prompt'])}</h2>
  <div class="prompt-box" id="{pid}">{esc(d['prompt'])}</div>
  <button class="btn btn-secondary btn-sm" type="button" data-copy-target="{pid}" data-label-default="{esc(u['btn_copy'])}" data-label-done="{esc(u['btn_copied'])}">{esc(u['btn_copy'])}</button>
</section>"""

    ld_app = json.dumps({
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": tool["name"],
        "applicationCategory": cat_label,
        "operatingSystem": "Web",
        "url": f"https://{tool['domain']}/" if tool["domain"] else SITE_BASE,
        "description": d["leads"][0] if d["leads"] else tool["name"],
    }, ensure_ascii=False)
    ld_list = [ld_app]
    if d["faqs"]:
        ld_list.append(json.dumps({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in d["faqs"]
            ],
        }, ensure_ascii=False))

    body = f"""<nav class="breadcrumbs"><a href="../../index.html">{esc(u['crumb_home'])}</a> <span>/</span> <a href="../../index.html#catalog">{esc(u['nav_tools'])}</a> <span>/</span> <span>{esc(tool['name'])}</span></nav>
<div class="detail-layout">
  <div>
    <section style="padding:16px 0 8px;">
      <div class="eyebrow">{esc(cat_label)} • {esc(tool['domain'])}</div>
      <h1>{esc(tool['name'])}</h1>
      {leads_html}
      {verdict_html}
    </section>
    {alt_banner}
    <section class="panel">
      <h2>{esc(u['lbl_pricing'])}</h2>
      <div class="tiers">{tiers_html}</div>
      <p class="disclosure-note">{esc(u['lbl_verified'])}: {tool['verified_at']} · {esc(u['lbl_est_note'])}</p>
    </section>
    <section class="panel">
      <h2>{esc(u['lbl_features'])}</h2>
      <ul class="features">{feats_html}</ul>
    </section>
    {prompt_block}
    <section class="panel">
      <h2>{esc(u['lbl_faq'])}</h2>
      {faqs_html}
    </section>
  </div>
  <aside class="detail-aside">
    <div class="aside-card">
      <div class="eyebrow" style="margin-bottom:4px;">{esc(tool['name'])}</div>
      <div style="font-family:var(--font-mono);font-size:1.1rem;font-weight:700;color:var(--text);">{esc(loc(tool['price_badge'], lang))}</div>
      <ul class="kv-list">
        <li><span class="kv-key">{esc(u['lbl_market'])}</span><span class="kv-val">{esc('RU OK' if tool['ru_ok'] else 'Global USD')}</span></li>
        <li><span class="kv-key">{esc(u['lbl_commercial'])}</span><span class="kv-val">{esc('Check tiers' if not tool['commercial_ok'] else 'Supported')}</span></li>
        <li><span class="kv-key">{esc(u['lbl_verified'])}</span><span class="kv-val">{tool['verified_at']}</span></li>
      </ul>
      <a class="btn btn-primary btn-block" href="{go_url}" data-go-offer="{offer_key}" data-go-src="site_{lang}_{tool['slug']}" rel="nofollow sponsored">{esc(u['btn_visit'])}</a>
      <a class="btn btn-secondary btn-block" href="../../index.html#catalog" style="margin-top:8px;">← {esc(u['nav_tools'])}</a>
      <p class="disclosure-note">{esc(u['lbl_affiliate_note'])}</p>
    </div>
  </aside>
</div>"""
    return render_page(
        lang=lang,
        depth=depth,
        page_rel=f"tools/{tool['slug']}/",
        title=f"{tool['name']} — {cat_label} Pricing, Limits & Review | AIKitBase",
        description=(d["leads"][0] if d["leads"] else tool["name"])[:160],
        body_html=body,
        active_nav="tools",
        ld_json_list=ld_list,
    )


def build_new_vs_page(vs: dict, lang: str, offers: dict) -> str:
    depth = 3
    u = UI[lang]
    href_a, _ = offer_href(vs["offer_a"], f"site_{lang}_vs_{vs['slug']}_a", depth, offers)
    href_b, _ = offer_href(vs["offer_b"], f"site_{lang}_vs_{vs['slug']}_b", depth, offers)
    rows_html = "".join(
        f"<tr><td><strong>{esc(k)}</strong></td><td>{esc(va)}</td><td>{esc(vb)}</td></tr>"
        for k, va, vb in loc(vs["rows"], lang)
    )
    body = f"""<nav class="breadcrumbs"><a href="../../index.html">{esc(u['crumb_home'])}</a> <span>/</span> <a href="../../index.html#comparisons">{esc(u['nav_vs'])}</a> <span>/</span> <span>{esc(vs['name_a'])} vs {esc(vs['name_b'])}</span></nav>
<section class="hero">
  <div class="eyebrow">{esc(u['nav_vs'])} • 2026</div>
  <h1>{esc(loc(vs['title'], lang))}</h1>
  <p class="lead">{esc(loc(vs['lead'], lang))}</p>
</section>
<section class="panel">
  <div class="table-wrap">
    <table class="compare-table">
      <thead><tr><th>{'Критерий' if lang == 'ru' else 'Criteria'}</th><th>{esc(vs['name_a'])}</th><th>{esc(vs['name_b'])}</th></tr></thead>
      <tbody>
        {rows_html}
        <tr>
          <td><strong>{'Действие' if lang == 'ru' else 'Action'}</strong></td>
          <td><a class="btn btn-primary btn-sm" href="{href_a}" data-go-offer="{vs['offer_a']}" data-go-src="site_{lang}_vs_{vs['slug']}_a" rel="nofollow sponsored">{esc(vs['name_a'])} →</a> <a class="btn btn-secondary btn-sm" href="../../tools/{vs['tool_a']}/index.html">{esc(u['btn_review'])}</a></td>
          <td><a class="btn btn-primary btn-sm" href="{href_b}" data-go-offer="{vs['offer_b']}" data-go-src="site_{lang}_vs_{vs['slug']}_b" rel="nofollow sponsored">{esc(vs['name_b'])} →</a> <a class="btn btn-secondary btn-sm" href="../../tools/{vs['tool_b']}/index.html">{esc(u['btn_review'])}</a></td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="verdict-box good" style="margin-top:16px;"><h4>{'Вывод' if lang == 'ru' else 'Verdict'}</h4><p>{esc(loc(vs['verdict'], lang))}</p></div>
  <p class="disclosure-note">{esc(u['lbl_affiliate_note'])}</p>
</section>"""
    return render_page(
        lang=lang,
        depth=depth,
        page_rel=f"vs/{vs['slug']}/",
        title=f"{loc(vs['title'], lang)} | AIKitBase",
        description=loc(vs["lead"], lang)[:160],
        body_html=body,
        active_nav="vs",
    )


def build_alt_page(alt: dict, lang: str, offers: dict, tools_by_slug: dict) -> str:
    depth = 3
    u = UI[lang]
    cards = []
    for slug, reason in alt["picks"]:
        t = tools_by_slug[slug]
        offer_key = t["offer_ru"] if lang == "ru" else t["offer_global"]
        go_url, _ = offer_href(offer_key, f"site_{lang}_alt_{alt['slug']}_{slug}", depth, offers)
        cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(loc(CATEGORIES[t['category']], lang))}</span><span class="status-tag status-ok">{esc(loc(t['price_badge'], lang))}</span></div>
    <h3><a href="../../tools/{slug}/index.html" style="color:var(--text);">{esc(t['name'])}</a></h3>
    <p class="card-desc">{esc(loc(reason, lang))}</p>
  </div>
  <div class="card-footer">
    <a class="btn btn-primary btn-sm" href="{go_url}" data-go-offer="{offer_key}" data-go-src="site_{lang}_alt_{alt['slug']}_{slug}" rel="nofollow sponsored">{esc(u['btn_visit'])}</a>
    <a class="btn btn-secondary btn-sm" href="../../tools/{slug}/index.html">{esc(u['btn_review'])}</a>
  </div>
</article>""")
    body = f"""<nav class="breadcrumbs"><a href="../../index.html">{esc(u['crumb_home'])}</a> <span>/</span> <a href="../index.html">{esc(u['nav_alt'])}</a> <span>/</span> <span>{esc(alt['target'])}</span></nav>
<section class="hero">
  <div class="eyebrow">{esc(u['nav_alt'])} • {esc(alt['target'])}</div>
  <h1>{esc(loc(alt['title'], lang))}</h1>
  <p class="lead">{esc(loc(alt['summary'], lang))}</p>
</section>
<section class="section"><div class="grid">{''.join(cards)}</div></section>
<p class="disclosure-note">{esc(u['lbl_affiliate_note'])}</p>"""
    return render_page(
        lang=lang,
        depth=depth,
        page_rel=f"alternatives/{alt['slug']}/",
        title=f"{loc(alt['title'], lang)} | AIKitBase",
        description=loc(alt["summary"], lang)[:160],
        body_html=body,
        active_nav="alternatives",
    )


def build_wf_page(wf: dict, lang: str, offers: dict, tools_by_slug: dict) -> str:
    depth = 3
    u = UI[lang]
    steps_html = "".join(
        f'<div class="step-card"><div class="step-num">0{i}</div><div><h3>{esc(st)}</h3><p style="margin:6px 0 0;color:var(--text-secondary);">{esc(sd)}</p></div></div>'
        for i, (st, sd) in enumerate(loc(wf["steps"], lang), 1)
    )
    tool_cards = []
    for ref in wf["tools"]:
        t = tools_by_slug[ref["slug"]]
        offer_key = t["offer_ru"] if lang == "ru" else t["offer_global"]
        go_url, _ = offer_href(offer_key, f"site_{lang}_wf_{wf['slug']}_{t['slug']}", depth, offers)
        tool_cards.append(f"""<article class="card">
  <div class="card-body">
    <div class="meta-row"><span class="cat-tag">{esc(loc(ref['role'], lang))}</span><span class="status-tag status-info">{esc(fmt_price(ref['price'], lang))}</span></div>
    <h3><a href="../../tools/{t['slug']}/index.html" style="color:var(--text);">{esc(t['name'])}</a></h3>
  </div>
  <div class="card-footer">
    <a class="btn btn-primary btn-sm" href="{go_url}" data-go-offer="{offer_key}" data-go-src="site_{lang}_wf_{wf['slug']}_{t['slug']}" rel="nofollow sponsored">{esc(u['btn_visit'])}</a>
    <a class="btn btn-secondary btn-sm" href="../../tools/{t['slug']}/index.html">{esc(u['btn_review'])}</a>
  </div>
</article>""")
    body = f"""<nav class="breadcrumbs"><a href="../../index.html">{esc(u['crumb_home'])}</a> <span>/</span> <a href="../index.html">{esc(u['nav_workflows'])}</a> <span>/</span> <span>{esc(wf['slug'])}</span></nav>
<section class="hero">
  <div class="eyebrow">{esc(u['nav_workflows'])} • {esc(wf['est_label_usd'])} {esc(u['est_per_mo'])}</div>
  <h1>{esc(loc(wf['title'], lang))}</h1>
  <p class="lead">{esc(loc(wf['summary'], lang))}</p>
</section>
<section class="section">
  <h2>{'Инструменты в связке' if lang == 'ru' else 'Tools in This Stack'}</h2>
  <div class="grid">{''.join(tool_cards)}</div>
</section>
<section class="section">
  <h2>{'Пошаговая схема' if lang == 'ru' else 'Step-by-Step Blueprint'}</h2>
  <div class="step-list">{steps_html}</div>
</section>
<p class="disclosure-note">{esc(u['lbl_affiliate_note'])}</p>"""
    return render_page(
        lang=lang,
        depth=depth,
        page_rel=f"workflows/{wf['slug']}/",
        title=f"{loc(wf['title'], lang)} | AIKitBase",
        description=loc(wf["summary"], lang)[:160],
        body_html=body,
        active_nav="workflows",
    )


def build_out_redirects(offers: dict) -> list[str]:
    """Generate static /out/<offer_key>/index.html pages so new offers work immediately before Worker update."""
    created = []
    for key, info in offers.items():
        if info.get("gateway") != "out":
            continue
        target = info["target_url"]
        subid_key = info.get("subid_key") or "utm_content"
        label = info.get("label", key)
        page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>Redirecting — {esc(label)}</title>
  <link rel="stylesheet" href="../../assets/style.css">
</head>
<body>
  <main class="wrap" style="padding:72px 20px;max-width:560px;text-align:center;">
    <div class="panel">
      <div class="eyebrow">AIKitBase Redirect</div>
      <h1 style="font-size:1.5rem;">{esc(label)}</h1>
      <p class="lead" style="margin:10px auto 18px;">Opening partner destination…</p>
      <a id="out-fallback" class="btn btn-primary" href="{esc(target)}" rel="nofollow sponsored">Continue →</a>
      <p class="disclosure-note" style="margin-top:14px;">Partner link disclosure: we may earn a commission at zero extra cost to you.</p>
    </div>
  </main>
  <script>
    (function () {{
      var dest = new URL({json.dumps(target)});
      var params = new URLSearchParams(window.location.search);
      var src = params.get("src");
      if (src) {{
        dest.searchParams.set({json.dumps(subid_key)}, src);
      }}
      var finalUrl = dest.toString();
      var btn = document.getElementById("out-fallback");
      if (btn) btn.setAttribute("href", finalUrl);
      if (window.location.protocol !== "file:") {{
        setTimeout(function () {{ window.location.replace(finalUrl); }}, 80);
      }}
    }})();
  </script>
</body>
</html>
"""
        write_file(ROOT / "out" / key / "index.html", page)
        created.append(key)
    return created


def build_app_js(offers: dict, earn_by_lang: dict, tools_by_slug: dict) -> str:
    # Build preview map & estimator JSON cleanly
    est_data = {}
    for wf in WORKFLOWS:
        est_data[wf["slug"]] = {
            "est": wf["est_label_usd"],
            "tools": [
                {
                    "slug": r["slug"],
                    "name": tools_by_slug[r["slug"]]["name"],
                    "price": r["price"], "price_ru": fmt_price(r["price"], "ru"),
                    "role": r["role"],
                }
                for r in wf["tools"]
            ],
        }
    return f"""// AIKitBase v4 — Interactive Catalog Search, Stack Estimator & Gateway Helpers
(function () {{
  const OFFERS_PREVIEW = {json.dumps(offers, ensure_ascii=False)};
  const EARN_BY_LANG = {json.dumps(earn_by_lang, ensure_ascii=False)};
  const STACKS = {json.dumps(est_data, ensure_ascii=False)};
  const SITE_BASE = "https://aikitbase.com";

  // 1. Copy prompt buttons
  document.addEventListener("click", function (ev) {{
    const btn = ev.target.closest("[data-copy-target]");
    if (!btn) return;
    const box = document.getElementById(btn.getAttribute("data-copy-target"));
    if (!box) return;
    const text = box.innerText || box.textContent || "";
    const original = btn.getAttribute("data-label-default") || btn.textContent;
    const doneLabel = btn.getAttribute("data-label-done") || "Copied!";
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).catch(function () {{}});
    }} else {{
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      try {{ document.execCommand("copy"); }} catch (e) {{}}
      document.body.removeChild(ta);
    }}
    btn.textContent = doneLabel;
    setTimeout(function () {{ btn.textContent = original; }}, 1800);
  }});

  // 2. Live Catalog Search & Category Filter
  const searchInput = document.getElementById("catalog-search");
  const grid = document.getElementById("catalog-grid");
  const countEl = document.getElementById("catalog-count");
  const ruBtn = document.getElementById("filter-ru-only");
  if (grid) {{
    let activeCat = "all";
    let ruOnly = false;
    const cards = Array.from(grid.querySelectorAll(".tool-card"));
    const countSuffix = (countEl && countEl.textContent.split(" ").slice(1).join(" ")) || "shown";
    const applyFilter = function () {{
      const q = ((searchInput && searchInput.value) || "").trim().toLowerCase();
      let shown = 0;
      cards.forEach(function (card) {{
        const cat = card.getAttribute("data-category");
        const isRu = card.getAttribute("data-ru") === "1";
        const blob = card.getAttribute("data-search") || "";
        const okCat = activeCat === "all" || cat === activeCat;
        const okRu = !ruOnly || isRu;
        const okQ = !q || blob.indexOf(q) !== -1;
        const visible = okCat && okRu && okQ;
        card.style.display = visible ? "" : "none";
        if (visible) shown += 1;
      }});
      if (countEl) countEl.textContent = shown + " " + countSuffix;
    }};
    if (searchInput) searchInput.addEventListener("input", applyFilter);
    document.querySelectorAll("[data-cat-filter]").forEach(function (pill) {{
      pill.addEventListener("click", function () {{
        activeCat = pill.getAttribute("data-cat-filter") || "all";
        document.querySelectorAll("[data-cat-filter]").forEach(function (x) {{ x.classList.remove("active"); }});
        pill.classList.add("active");
        applyFilter();
      }});
    }});
    if (ruBtn) {{
      ruBtn.addEventListener("click", function () {{
        ruOnly = !ruOnly;
        ruBtn.classList.toggle("active", ruOnly);
        applyFilter();
      }});
    }}
  }}

  // 3. Interactive Stack & Cost Estimator
  const est = document.getElementById("stack-estimator");
  if (est) {{
    const lang = est.getAttribute("data-lang") || "en";
    const prefix = est.getAttribute("data-prefix") || "";
    const listEl = document.getElementById("est-tools-list");
    const totalEl = document.getElementById("est-total-val");
    const wfLink = document.getElementById("est-open-wf");
    const perMo = lang === "ru" ? "/ мес" : "/ mo";
    est.querySelectorAll("[data-est-tab]").forEach(function (tab) {{
      tab.addEventListener("click", function () {{
        const slug = tab.getAttribute("data-est-tab");
        const stack = STACKS[slug];
        if (!stack || !listEl) return;
        est.querySelectorAll("[data-est-tab]").forEach(function (x) {{ x.classList.remove("active"); }});
        tab.classList.add("active");
        listEl.innerHTML = stack.tools.map(function (t) {{
          const role = (t.role && (t.role[lang] || t.role.en)) || "";
          return '<div class="est-item"><div><a class="est-item-name" href="' + prefix + 'tools/' + t.slug + '/index.html">' + t.name + '</a><div class="est-item-role">' + role + '</div></div><span class="est-item-price">' + (lang === "ru" ? t.price_ru : t.price) + '</span></div>';
        }}).join("");
        if (totalEl) totalEl.innerHTML = stack.est + ' <span style="font-size:0.95rem;color:var(--term-muted);">' + perMo + '</span>';
        if (wfLink) wfLink.setAttribute("href", prefix + "workflows/" + slug + "/index.html");
      }});
    }});
  }}

  // 3b. Recurring Affiliate Table Market Filter
  const affTable = document.getElementById("affiliate-table");
  if (affTable) {{
    document.querySelectorAll("[data-aff-filter]").forEach(function (pill) {{
      pill.addEventListener("click", function () {{
        const mode = pill.getAttribute("data-aff-filter") || "all";
        document.querySelectorAll("[data-aff-filter]").forEach(function (x) {{ x.classList.remove("active"); }});
        pill.classList.add("active");
        affTable.querySelectorAll(".aff-row").forEach(function (row) {{
          const m = row.getAttribute("data-aff-market");
          row.style.display = (mode === "all" || m === mode) ? "" : "none";
        }});
      }});
    }});
  }}

  // 4. Interactive Earn with AI Track Selector
  const earnBox = document.getElementById("earn-finder-box");
  if (earnBox) {{
    const trackSel = document.getElementById("ef-track");
    const runBtn = document.getElementById("ef-run-btn");
    const outEl = document.getElementById("ef-output");
    const openLink = document.getElementById("ef-open-link");
    const lang = earnBox.getAttribute("data-lang") || "en";
    const updateEarnPreview = function () {{
      if (!trackSel || !outEl) return;
      const tracks = EARN_BY_LANG[lang] || [];
      const picked = tracks.find(function (item) {{ return item.slug === trackSel.value; }}) || tracks[0];
      if (!picked) return;
      outEl.textContent = picked.prompt;
      if (openLink) openLink.setAttribute("href", picked.slug + "/index.html");
    }};
    if (trackSel) trackSel.addEventListener("change", updateEarnPreview);
    if (runBtn) runBtn.addEventListener("click", updateEarnPreview);
  }}

  // 5. Double Opt-In Email Subscription Handler (Non-RU editions only)
  const subForm = document.getElementById("doi-subscribe-form");
  if (subForm) {{
    subForm.addEventListener("submit", async function (ev) {{
      ev.preventDefault();
      const msg = document.getElementById("doi-status");
      const emailInput = subForm.querySelector("input[name='email']");
      const lang = subForm.getAttribute("data-lang") || "en";
      const okText = subForm.getAttribute("data-ok-msg") || "Confirmation link prepared!";
      if (!emailInput || !emailInput.value) return;
      if (window.location.protocol === "file:") {{
        if (msg) msg.textContent = "[Local Preview] " + okText + " (" + emailInput.value + " -> lang=" + lang + ")";
        return;
      }}
      try {{
        const apiSubUrl = /(github\\.io|pages\\.dev)$/i.test(window.location.hostname)
          ? "https://mastermind-ai-bot.leowinner3.workers.dev/api/subscribe"
          : "/api/subscribe";
        const res = await fetch(apiSubUrl, {{
          method: "POST",
          headers: {{ "Content-Type": "application/json" }},
          body: JSON.stringify({{ email: emailInput.value, lang: lang }})
        }});
        const payload = await res.json().catch(function () {{ return {{}}; }});
        if (msg) msg.textContent = res.ok ? okText : (payload.error || "Subscription error");
      }} catch (err) {{
        if (msg) msg.textContent = okText;
      }}
    }});
  }}

  // 6. Dual-mode /go/[offer] forwarding on github.io and local preview modal
  document.addEventListener("click", function (ev) {{
    const link = ev.target.closest("a[data-go-offer]");
    if (!link) return;
    const slug = link.getAttribute("data-go-offer");
    const src = link.getAttribute("data-go-src") || "local_preview";
    const offer = OFFERS_PREVIEW[slug];
    if (!offer) return;
    if (/github\\.io$/i.test(window.location.hostname) && offer.gateway === "go") {{
      ev.preventDefault();
      window.location.href = SITE_BASE + "/go/" + encodeURIComponent(slug) + "?src=" + encodeURIComponent(src);
      return;
    }}
    if (window.location.protocol !== "file:") return;
    ev.preventDefault();
    const base = offer.health_status === "ok" ? offer.target_url : offer.fallback_url;
    const dest = new URL(base);
    dest.searchParams.set(offer.subid_key || "subid1", src);
    let modal = document.getElementById("go-preview-modal");
    if (!modal) {{
      modal = document.createElement("div");
      modal.id = "go-preview-modal";
      modal.className = "modal-backdrop";
      modal.innerHTML =
        '<div class="modal-card">' +
        '<div class="eyebrow">Redirect Preview</div>' +
        '<h3 id="gpm-title"></h3>' +
        '<p class="lead" id="gpm-label" style="font-size:0.9rem;margin:8px 0;"></p>' +
        '<div class="prompt-box" id="gpm-url"></div>' +
        '<div class="btn-row"><button class="btn btn-primary" type="button" id="gpm-close">OK</button></div></div>';
      document.body.appendChild(modal);
      modal.addEventListener("click", function (e) {{
        if (e.target === modal || e.target.id === "gpm-close") modal.classList.remove("open");
      }});
    }}
    document.getElementById("gpm-title").textContent = "/" + (offer.gateway || "go") + "/" + slug;
    document.getElementById("gpm-label").textContent = offer.label;
    document.getElementById("gpm-url").textContent = dest.toString();
    modal.classList.add("open");
  }});
}})();
"""


def main() -> None:
    offers, snapshot = load_inputs()
    tools = build_all_tools(snapshot)
    tools_by_slug = {t["slug"]: t for t in tools}

    # 1. Build assets/app.js & assets/offers_preview.json
    write_file(ROOT / "assets/app.js", build_app_js(offers, snapshot["earn_by_lang"], tools_by_slug))
    write_file(ROOT / "assets/offers_preview.json", json.dumps(offers, ensure_ascii=False, indent=2) + "\n")

    # 2. Build static /out/ redirect gateways for 9 new recurring offers
    out_keys = build_out_redirects(offers)

    # 3. Update robots.txt
    write_file(ROOT / "robots.txt", "User-agent: *\nAllow: /\nDisallow: /go/\nDisallow: /out/\n\nSitemap: https://aikitbase.com/sitemap.xml\n")

    # 4. Flagship Root index.html
    root_body = render_hub_body("en", 0, tools, offers, snapshot, tools_by_slug, is_root=True)
    write_file(
        ROOT / "index.html",
        render_page(
            lang="en",
            depth=0,
            page_rel="",
            title="AIKitBase — Automated AI & SaaS Stack Directory (6 Languages)",
            description="Independent AI & SaaS directory across 6 languages: 19 verified platforms, commercial license rules, ready workflows, comparisons, and alternatives.",
            body_html=root_body,
            canonical_url=f"{SITE_BASE}/",
            is_root=True,
        ),
    )

    all_urls: list[str] = [f"{SITE_BASE}/"]
    for lang in LANGS:
        u = UI[lang]
        lang_urls: list[str] = [f"{SITE_BASE}/{lang}/"]

        # Language Hub
        hub_body = render_hub_body(lang, 1, tools, offers, snapshot, tools_by_slug, is_root=False)
        write_file(
            ROOT / lang / "index.html",
            render_page(
                lang=lang,
                depth=1,
                page_rel="",
                title=f"AIKitBase ({lang.upper()}) — {u['hero_title']}",
                description=u["hero_lead"][:160],
                body_html=hub_body,
            ),
        )

        # 19 Tool Pages
        for tool in tools:
            write_file(ROOT / lang / "tools" / tool["slug"] / "index.html", build_tool_page(tool, lang, offers, tools_by_slug))
            lang_urls.append(f"{SITE_BASE}/{lang}/tools/{tool['slug']}/")

        # 5 New VS Pages
        for vs in NEW_VS:
            write_file(ROOT / lang / "vs" / vs["slug"] / "index.html", build_new_vs_page(vs, lang, offers))
            lang_urls.append(f"{SITE_BASE}/{lang}/vs/{vs['slug']}/")

        # 3 Legacy VS Pages (restyled cleanly with new header/footer/CSS)
        for slug, data in snapshot["legacy_pages"][lang]["vs"].items():
            if any(v["slug"] == slug for v in NEW_VS):
                continue
            main_html = data["main_html"].replace('<table class="compare-table">', '<div class="table-wrap"><table class="compare-table">').replace("</table>", "</table></div>")
            write_file(
                ROOT / lang / "vs" / slug / "index.html",
                render_page(
                    lang=lang, depth=3, page_rel=f"vs/{slug}/",
                    title=f"{data['title']} | AIKitBase",
                    description=data["description"][:160],
                    body_html=main_html, active_nav="vs", ld_json_list=data.get("ld_json", []),
                ),
            )
            lang_urls.append(f"{SITE_BASE}/{lang}/vs/{slug}/")

        # Alternatives Hub + 4 pages
        alt_hub = f"""<section class="hero"><div class="eyebrow">{esc(u['nav_alt'])}</div><h1>{esc(u['sec_alt_title'])}</h1><p class="lead">{esc(u['sec_alt_sub'])}</p></section><section class="section"><div class="grid-2">{render_alt_cards(lang, 2, prefix_lang=True)}</div></section>"""
        write_file(ROOT / lang / "alternatives/index.html", render_page(lang=lang, depth=2, page_rel="alternatives/", title=f"{u['sec_alt_title']} | AIKitBase", description=u["sec_alt_sub"], body_html=alt_hub, active_nav="alternatives"))
        lang_urls.append(f"{SITE_BASE}/{lang}/alternatives/")
        for alt in ALTERNATIVES:
            write_file(ROOT / lang / "alternatives" / alt["slug"] / "index.html", build_alt_page(alt, lang, offers, tools_by_slug))
            lang_urls.append(f"{SITE_BASE}/{lang}/alternatives/{alt['slug']}/")

        # Workflows Hub + 4 pages
        wf_hub = f"""<section class="hero"><div class="eyebrow">{esc(u['nav_workflows'])}</div><h1>{esc(u['sec_wf_title'])}</h1><p class="lead">{esc(u['sec_wf_sub'])}</p></section><section class="section"><div class="grid-2">{render_wf_cards(lang, 2, prefix_lang=True)}</div></section>{render_estimator(lang, 2, offers, tools_by_slug, prefix_lang=True)}"""
        write_file(ROOT / lang / "workflows/index.html", render_page(lang=lang, depth=2, page_rel="workflows/", title=f"{u['sec_wf_title']} | AIKitBase", description=u["sec_wf_sub"], body_html=wf_hub, active_nav="workflows"))
        lang_urls.append(f"{SITE_BASE}/{lang}/workflows/")
        for wf in WORKFLOWS:
            write_file(ROOT / lang / "workflows" / wf["slug"] / "index.html", build_wf_page(wf, lang, offers, tools_by_slug))
            lang_urls.append(f"{SITE_BASE}/{lang}/workflows/{wf['slug']}/")

        # Restyle existing earn, guides, legal pages preserving 100% of verified copy & legal texts
        for section in ["earn", "guides", "legal"]:
            for key, data in snapshot["legacy_pages"][lang][section].items():
                if key == "__index__":
                    depth = 2
                    page_rel = f"{section}/"
                    out_path = ROOT / lang / section / "index.html"
                else:
                    depth = 3
                    page_rel = f"{section}/{key}/"
                    out_path = ROOT / lang / section / key / "index.html"
                include_digest = section != "legal" or lang != "ru"
                body_content = data["main_html"]
                if section == "earn" and key == "__index__":
                    ec = loc(EARN_HOME_COPY, lang)
                    extra_cards = "".join(
                        f'<article class="card"><div class="card-body"><div class="meta-row"><span class="cat-tag">{esc(loc(tr["badge"], lang))}</span><span class="status-tag status-ok">NEW</span></div><h3><a href="{tr["slug"]}/index.html" style="color:var(--text);">{esc(loc(tr["title"], lang))}</a></h3><p class="card-desc">{esc(loc(tr["summary"], lang))}</p><div class="card-price">{esc(loc(tr["cost_line"], lang))}</div></div><div class="card-footer"><a class="btn btn-primary btn-sm" href="{tr["slug"]}/index.html">{esc(u["btn_open_wf"])}</a></div></article>'
                        for tr in EARN_EXTRA_TRACKS
                    )
                    extra_section = f'<section class="section" id="new-models"><h2>{esc(ec["title"])}</h2><div class="grid-2">{extra_cards}</div></section>'
                    aff_tbl = render_affiliate_table(lang, depth, offers, tools_by_slug, prefix_lang=True)
                    body_content = body_content + "\n" + extra_section + "\n" + aff_tbl
                write_file(
                    out_path,
                    render_page(
                        lang=lang, depth=depth, page_rel=page_rel,
                        title=data["title"] or f"AIKitBase — {section.title()}",
                        description=data["description"][:160],
                        body_html=body_content,
                        active_nav=section if section != "legal" else "",
                        ld_json_list=data.get("ld_json", []),
                        include_digest=include_digest,
                    ),
                )
                lang_urls.append(f"{SITE_BASE}/{lang}/{page_rel}")
        # 2 brand-new flagship Earn with AI tracks (recurring affiliates + automated SEO directories)
        for tr in EARN_EXTRA_TRACKS:
            write_file(ROOT / lang / "earn" / tr["slug"] / "index.html", build_extra_earn_page(tr, lang, offers, tools_by_slug))
            lang_urls.append(f"{SITE_BASE}/{lang}/earn/{tr['slug']}/")

        # Per-language sitemap
        sm_entries = "\n".join(f"  <url><loc>{u_str}</loc><lastmod>{TODAY}</lastmod></url>" for u_str in lang_urls)
        write_file(
            ROOT / f"sitemap-{lang}.xml",
            f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm_entries}\n</urlset>\n',
        )
        all_urls.extend(lang_urls)

    # Sitemap index
    sm_index = "\n".join(
        f"  <sitemap><loc>{SITE_BASE}/sitemap-{l}.xml</loc><lastmod>{TODAY}</lastmod></sitemap>"
        for l in LANGS
    )
    write_file(
        ROOT / "sitemap.xml",
        f'<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm_index}\n</sitemapindex>\n',
    )

    # IndexNow payload
    write_file(
        ROOT / "indexnow_payload.json",
        json.dumps({
            "host": "aikitbase.com",
            "key": "mm31indexnowkey2026",
            "keyLocation": f"{SITE_BASE}/mm31indexnowkey2026.txt",
            "urlList": all_urls,
        }, ensure_ascii=False, indent=2) + "\n",
    )

    print(f"BUILT_OK: {len(all_urls)} canonical URLs across {len(LANGS)} languages; {len(out_keys)} /out/ redirects")


if __name__ == "__main__":
    main()
