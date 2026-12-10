// Mastermind AI Hub v3.1 — Progressive UI & Local file:// Preview Helpers
(function () {
  const OFFERS_PREVIEW = {"ru_cursor_hub": {"label": "Российский шлюз AI-ассистентов для кода (МИР / СБП)", "target_url": "https://www.cursor.com/", "fallback_url": "https://aikitbase.com/ru/tools/cursor-ai/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_cursor_ai": {"label": "Cursor AI Pro Partner", "target_url": "https://www.cursor.com/?via=mastermind", "fallback_url": "https://aikitbase.com/en/tools/cursor-ai/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_claude_hub": {"label": "Мульти-доступ к текстовым и кодовым ИИ в РФ (МИР / СБП)", "target_url": "https://chat.gogpt.ru/f219730", "fallback_url": "https://gogpt.ru/?f219730", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_claude_ai": {"label": "AI Workspace Suite Global", "target_url": "https://claude.ai/", "fallback_url": "https://aikitbase.com/en/tools/claude-workspace/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_perplexity_hub": {"label": "Поиск и аналитика на базе ИИ с оплатой в РФ", "target_url": "https://chat.gogpt.ru/f219730", "fallback_url": "https://gogpt.ru/?f219730", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_perplexity_ai": {"label": "Perplexity AI Pro Partner", "target_url": "https://www.perplexity.ai/", "fallback_url": "https://aikitbase.com/en/tools/perplexity-research/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_gamma_hub": {"label": "Генератор презентаций на русском (МИР / СБП)", "target_url": "https://gamma.app/", "fallback_url": "https://aikitbase.com/ru/tools/gamma-slides/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_gamma_ai": {"label": "Gamma App Affiliate", "target_url": "https://gamma.app/", "fallback_url": "https://aikitbase.com/en/tools/gamma-slides/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_elevenlabs_hub": {"label": "Русский синтез речи и озвучка видео (МИР / СБП)", "target_url": "https://elevenlabs.io/", "fallback_url": "https://aikitbase.com/ru/tools/elevenlabs-voice/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_elevenlabs_ai": {"label": "ElevenLabs Affiliate Program", "target_url": "https://elevenlabs.io/", "fallback_url": "https://aikitbase.com/en/tools/elevenlabs-voice/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_heygen_hub": {"label": "AI-аватары и перевод видео на русский (МИР / СБП)", "target_url": "https://www.heygen.com/", "fallback_url": "https://aikitbase.com/ru/tools/heygen-avatars/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_heygen_ai": {"label": "HeyGen Creator Partner", "target_url": "https://www.heygen.com/", "fallback_url": "https://aikitbase.com/en/tools/heygen-avatars/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_midjourney_hub": {"label": "Студия генерации фото и дизайна в РФ (МИР / СБП)", "target_url": "https://chat.gogpt.ru/f219730", "fallback_url": "https://gogpt.ru/?f219730", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_midjourney_ai": {"label": "Flux & Creative Cloud AI", "target_url": "https://www.midjourney.com/", "fallback_url": "https://aikitbase.com/en/tools/midjourney-flux/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_notion_hub": {"label": "Умные таблицы и база знаний с ИИ (РФ)", "target_url": "https://www.notion.so/", "fallback_url": "https://aikitbase.com/ru/tools/notion-ai-brain/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_notion_ai": {"label": "Notion AI Affiliate", "target_url": "https://www.notion.so/", "fallback_url": "https://aikitbase.com/en/tools/notion-ai-brain/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_jasper_hub": {"label": "Копирайтер-нейросеть для статей и карточек (МИР)", "target_url": "https://chat.gogpt.ru/f219730", "fallback_url": "https://gogpt.ru/?f219730", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_jasper_ai": {"label": "Jasper / Copywriting AI Partner", "target_url": "https://www.jasper.ai/", "fallback_url": "https://aikitbase.com/en/tools/jasper-copy/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_make_hub": {"label": "Визуальный конструктор AI-ботов и связок (РФ)", "target_url": "https://www.make.com/", "fallback_url": "https://aikitbase.com/ru/tools/make-automation/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_make_ai": {"label": "Make.com AI Automation Partner", "target_url": "https://www.make.com/", "fallback_url": "https://aikitbase.com/en/tools/make-automation/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "test_ru_erid_offer": {"label": "Deterministic SubID + ERID Gateway Verification Slot", "target_url": "https://partner.ru-ai-gateway.example/offer/cursor-pack?ref=mm_ru_01", "fallback_url": "https://partner.ru-ai-backup.example/catalog?utm_source=fallback", "subid_key": "subid1", "erid": "2VtzqvDemoRu01", "health_status": "ok"}, "test_broken_offer": {"label": "Deterministic Watchdog Fallback Verification Slot", "target_url": "https://broken-endpoint.example/404", "fallback_url": "https://healthy-backup.example/offer?plan=safe", "subid_key": "fp_sid", "erid": "", "health_status": "down"}, "ru_gogpt_site": {"label": "GoGPT — все нейросети на русском (МИР / СБП)", "target_url": "https://gogpt.ru/?f219730", "fallback_url": "https://chat.gogpt.ru/f219730", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_gogpt_tg": {"label": "GoGPT в Telegram — нейросети в боте", "target_url": "https://telegram.me/GoGptRuBot?start=f219730", "fallback_url": "https://chat.gogpt.ru/f219730", "subid_key": "subid1", "erid": "", "health_status": "ok"}};
  const GOALS_BY_LANG = {"ru": ["Написать код / сайт", "Сделать презентацию", "Озвучить видео", "Собрать аналитику по PDF"], "en": ["Build App / Code", "Design Pitch Deck", "Voiceover & Video", "Research & PDF Summary"], "de": ["Code & App bauen", "Präsentation erstellen", "Stimme & Video", "PDF-Analyse & Recherche"], "es": ["Programar y crear apps", "Crear presentaciones", "Voz y vídeo IA", "Investigación y PDF"], "fr": ["Coder une application", "Créer une présentation", "Voix off & Vidéo", "Analyse PDF & Veille"], "pt": ["Criar código / app", "Montar apresentação", "Voz e vídeo com IA", "Pesquisa e resumo PDF"]};
  const SITE_BASE = "https://aikitbase.com";

  // 1. One-click copy prompt buttons
  document.addEventListener("click", function (ev) {
    const btn = ev.target.closest("[data-copy-target]");
    if (!btn) return;
    const targetId = btn.getAttribute("data-copy-target");
    const box = document.getElementById(targetId);
    if (!box) return;
    const text = box.innerText || box.textContent || "";
    const original = btn.getAttribute("data-label-default") || btn.textContent;
    const doneLabel = btn.getAttribute("data-label-done") || "Copied!";
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).catch(function () {});
    } else {
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); } catch (e) {}
      document.body.removeChild(ta);
    }
    btn.textContent = doneLabel;
    setTimeout(function () { btn.textContent = original; }, 1800);
  });

  // 2. Interactive Mini Prompt Builder
  const genForm = document.getElementById("mini-prompt-form");
  if (genForm) {
    genForm.addEventListener("submit", function (ev) {
      ev.preventDefault();
      const lang = genForm.getAttribute("data-lang") || "en";
      const goalEl = document.getElementById("mg-goal");
      const catEl = document.getElementById("mg-cat");
      const outEl = document.getElementById("mg-output");
      if (!goalEl || !catEl || !outEl) return;
      const goal = goalEl.value;
      const cat = catEl.value;
      if (lang === "ru") {
        outEl.textContent =
          "Роль: эксперт в категории «" + cat + "».\n" +
          "Задача: " + goal + ".\n" +
          "Формат ответа: пошаговый план, готовый шаблон без воды и чек-лист проверки за 3 минуты.";
      } else {
        outEl.textContent =
          "Role: Senior specialist in " + cat + ".\n" +
          "Objective: " + goal + ".\n" +
          "Output: Step-by-step execution checklist, copy-ready template, and edge-case warnings.";
      }
    });
  }

  // 3. Double Opt-In Email Subscription Handler (Foreign editions only)
  const subForm = document.getElementById("doi-subscribe-form");
  if (subForm) {
    subForm.addEventListener("submit", async function (ev) {
      ev.preventDefault();
      const msg = document.getElementById("doi-status");
      const emailInput = subForm.querySelector("input[name='email']");
      const lang = subForm.getAttribute("data-lang") || "en";
      const okText = subForm.getAttribute("data-ok-msg") || "Confirmation link prepared!";
      if (!emailInput || !emailInput.value) return;

      if (window.location.protocol === "file:") {
        if (msg) msg.textContent = "[Local Preview] " + okText + " (" + emailInput.value + " -> lang=" + lang + ")";
        return;
      }
      try {
        const apiSubUrl = /(github\.io|pages\.dev)$/i.test(window.location.hostname)
          ? "https://mastermind-ai-bot.leowinner3.workers.dev/api/subscribe"
          : "/api/subscribe";
        const res = await fetch(apiSubUrl, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ email: emailInput.value, lang: lang })
        });
        const payload = await res.json().catch(function () { return {}; });
        if (msg) msg.textContent = res.ok ? okText : (payload.error || "Subscription error");
      } catch (err) {
        if (msg) msg.textContent = okText;
      }
    });
  }

  // 4. Dual-mode /go/[offer] inspector locally via file:// and gateway forwarding on github.io
  document.addEventListener("click", function (ev) {
    const link = ev.target.closest("a[data-go-offer]");
    if (!link) return;
    const slug = link.getAttribute("data-go-offer");
    const src = link.getAttribute("data-go-src") || "local_preview";
    if (/github\.io$/i.test(window.location.hostname)) {
      ev.preventDefault();
      window.location.href = SITE_BASE + "/go/" + encodeURIComponent(slug || "") + "?src=" + encodeURIComponent(src);
      return;
    }
    if (window.location.protocol !== "file:") return;
    ev.preventDefault();
    const offer = OFFERS_PREVIEW[slug];
    if (!offer) return;

    const base = offer.health_status === "ok" ? offer.target_url : offer.fallback_url;
    const dest = new URL(base);
    dest.searchParams.set(offer.subid_key || "subid1", src);
    if (offer.erid && !dest.searchParams.has("erid")) {
      dest.searchParams.set("erid", offer.erid);
    }

    let modal = document.getElementById("go-preview-modal");
    if (!modal) {
      modal = document.createElement("div");
      modal.id = "go-preview-modal";
      modal.className = "modal-backdrop";
      modal.innerHTML =
        '<div class="modal-card">' +
        '<h3>/go/' + slug + ' (SubID Gateway Preview)</h3>' +
        '<p class="lead" id="gpm-label"></p>' +
        '<div class="prompt-box" id="gpm-url"></div>' +
        '<div class="btn-row">' +
        '<button class="btn btn-primary" type="button" id="gpm-close">OK</button>' +
        '</div></div>';
      document.body.appendChild(modal);
      modal.addEventListener("click", function (e) {
        if (e.target === modal || e.target.id === "gpm-close") modal.classList.remove("open");
      });
    }
    document.getElementById("gpm-label").textContent = offer.label + " | SubID Key: " + (offer.subid_key || "subid1") + "=" + src;
    document.getElementById("gpm-url").textContent = dest.toString();
    modal.classList.add("open");
  });
})();
