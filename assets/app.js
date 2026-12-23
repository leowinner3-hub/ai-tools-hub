// Mastermind AI Hub v3.1 — Progressive UI & Local file:// Preview Helpers
(function () {
  const OFFERS_PREVIEW = {"ru_cursor_hub": {"label": "Официальный сайт Cursor (cursor.com, оплата в USD)", "target_url": "https://www.cursor.com/", "fallback_url": "https://aikitbase.com/ru/tools/cursor-ai/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_cursor_ai": {"label": "Cursor AI Pro Partner", "target_url": "https://www.cursor.com/?via=mastermind", "fallback_url": "https://aikitbase.com/en/tools/cursor-ai/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_claude_hub": {"label": "Агрегатор GoGPT (gogpt.ru — доступ к моделям Claude и ИИ в РФ)", "target_url": "https://chat.gogpt.ru/", "fallback_url": "https://gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_claude_ai": {"label": "AI Workspace Suite Global", "target_url": "https://claude.ai/", "fallback_url": "https://aikitbase.com/en/tools/claude-workspace/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_perplexity_hub": {"label": "Агрегатор GoGPT (gogpt.ru — мульти-чат ИИ с оплатой в РФ)", "target_url": "https://chat.gogpt.ru/", "fallback_url": "https://gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_perplexity_ai": {"label": "Perplexity AI Pro Partner", "target_url": "https://www.perplexity.ai/", "fallback_url": "https://aikitbase.com/en/tools/perplexity-research/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_gamma_hub": {"label": "Официальный сайт Gamma (gamma.app, оплата в USD)", "target_url": "https://gamma.app/", "fallback_url": "https://aikitbase.com/ru/tools/gamma-slides/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_gamma_ai": {"label": "Gamma App Affiliate", "target_url": "https://gamma.app/", "fallback_url": "https://aikitbase.com/en/tools/gamma-slides/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_elevenlabs_hub": {"label": "Официальный сайт ElevenLabs (elevenlabs.io, оплата в USD)", "target_url": "https://elevenlabs.io/", "fallback_url": "https://aikitbase.com/ru/tools/elevenlabs-voice/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_elevenlabs_ai": {"label": "ElevenLabs Affiliate Program", "target_url": "https://elevenlabs.io/", "fallback_url": "https://aikitbase.com/en/tools/elevenlabs-voice/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_heygen_hub": {"label": "Официальный сайт HeyGen (heygen.com, оплата в USD)", "target_url": "https://www.heygen.com/", "fallback_url": "https://aikitbase.com/ru/tools/heygen-avatars/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_heygen_ai": {"label": "HeyGen Creator Partner", "target_url": "https://www.heygen.com/", "fallback_url": "https://aikitbase.com/en/tools/heygen-avatars/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_midjourney_hub": {"label": "Агрегатор GoGPT (gogpt.ru — генерация Midjourney и Flux в РФ)", "target_url": "https://chat.gogpt.ru/", "fallback_url": "https://gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_midjourney_ai": {"label": "Flux & Creative Cloud AI", "target_url": "https://www.midjourney.com/", "fallback_url": "https://aikitbase.com/en/tools/midjourney-flux/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_notion_hub": {"label": "Официальный сайт Notion (notion.so, ограничения для РФ)", "target_url": "https://www.notion.so/", "fallback_url": "https://aikitbase.com/ru/tools/notion-ai-brain/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_notion_ai": {"label": "Notion AI Affiliate", "target_url": "https://www.notion.so/", "fallback_url": "https://aikitbase.com/en/tools/notion-ai-brain/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_jasper_hub": {"label": "Агрегатор GoGPT (gogpt.ru — текстовые ИИ-модели с оплатой в РФ)", "target_url": "https://chat.gogpt.ru/", "fallback_url": "https://gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_jasper_ai": {"label": "Jasper / Copywriting AI Partner", "target_url": "https://www.jasper.ai/", "fallback_url": "https://aikitbase.com/en/tools/jasper-copy/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_make_hub": {"label": "Официальный сайт Make (make.com, оплата в USD)", "target_url": "https://www.make.com/", "fallback_url": "https://aikitbase.com/ru/tools/make-automation/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_make_ai": {"label": "Make.com AI Automation Partner", "target_url": "https://www.make.com/", "fallback_url": "https://aikitbase.com/en/tools/make-automation/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "test_ru_erid_offer": {"label": "Deterministic SubID + ERID Gateway Verification Slot", "target_url": "https://partner.ru-ai-gateway.example/offer/cursor-pack?ref=mm_ru_01", "fallback_url": "https://partner.ru-ai-backup.example/catalog?utm_source=fallback", "subid_key": "subid1", "erid": "2VtzqvDemoRu01", "health_status": "ok"}, "test_broken_offer": {"label": "Deterministic Watchdog Fallback Verification Slot", "target_url": "https://broken-endpoint.example/404", "fallback_url": "https://healthy-backup.example/offer?plan=safe", "subid_key": "fp_sid", "erid": "", "health_status": "down"}, "ru_gogpt_site": {"label": "GoGPT — все нейросети на русском (МИР / СБП)", "target_url": "https://gogpt.ru/", "fallback_url": "https://chat.gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_gogpt_tg": {"label": "GoGPT в Telegram — нейросети в боте", "target_url": "https://t.me/GoGptRuBot", "fallback_url": "https://chat.gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}};
  const GOALS_BY_LANG = {"ru": ["Написать код / сайт", "Сделать презентацию", "Озвучить видео", "Собрать аналитику по PDF"], "en": ["Build App / Code", "Design Pitch Deck", "Voiceover & Video", "Research & PDF Summary"], "de": ["Code & App bauen", "Präsentation erstellen", "Stimme & Video", "PDF-Analyse & Recherche"], "es": ["Programar y crear apps", "Crear presentaciones", "Voz y vídeo IA", "Investigación y PDF"], "fr": ["Coder une application", "Créer une présentation", "Voix off & Vidéo", "Analyse PDF & Veille"], "pt": ["Criar código / app", "Montar apresentação", "Voz e vídeo com IA", "Pesquisa e resumo PDF"]};
  const EARN_BY_LANG = {"ru": [{"slug": "ai-agents-automation", "title": "Автоматизация заявок и поддержки: откуда берутся задачи и реальные бюджеты", "prompt": "Смотри, я хочу сначала показать предпринимателю из ниши [НИША] пользу на конкретном узком месте — без красивых обещаний. Разбери по шагам процесс первичной сортировки входящих заявок: какие поля брать из формы, строгую JSON-схему ответа, когда сценарий обязан передать заявку человеку и на каких 5 плохих примерах его нужно проверить до показа."}, {"slug": "faceless-short-video", "title": "Faceless-видео без съёмки: экономика кредитов, лицензий и удержания", "prompt": "Напиши сценарий короткого вертикального ролика на 37 секунд по теме [ТЕМА] в стиле спокойного практика: 0–4 сек — прямой вопрос из реальной жизни (без крика и обещаний); 4–31 сек — 3 понятных факта на экране; 31–37 сек — спокойный переход в справочник."}, {"slug": "micro-web-services", "title": "Как пилить свои микро-сервисы и сайты с Cursor, не уходя в «разработку в стол»", "prompt": "Смотри, у аудитории в нише [НИША] постоянно возникает задача быстро посчитать смету до звонка. Помоги без лишней воды спроектировать статический одностраничник с калькулятором на чистом JS: какие 4 блока нужны на экране, формула расчёта и что именно проверить руками до публикации."}, {"slug": "ecommerce-decks-copy", "title": "Коммерческие презентации и визуал без «кривых нейробукв» и сюрпризов с правами", "prompt": "Помоги собрать план честного коммерческого предложения на 10 слайдов для сферы [НИША]: заголовки без рекламной воды, пометки [ДАННЫЕ КЛИЕНТА] там, где нужны реальные цифры заказчика, и понятный следующий шаг в конце."}], "en": [{"slug": "ai-agents-automation", "title": "Inbound Lead Routing & Support Triage: Where Demand Actually Comes From", "prompt": "Help me demonstrate real value to a small business in [INDUSTRY] before pitching anything. Map one concrete lead-triage bottleneck: exact webhook inputs, strict JSON output schema, mandatory human escalation rules, and 5 ugly test messages to verify first."}, {"slug": "faceless-short-video", "title": "Faceless Short-Form Video: What Actually Works vs 'Auto-Upload' Myths", "prompt": "Write a grounded 37-second vertical tutorial script on [TOPIC]: 0-4s candid question or myth check (zero hype), 4-31s three real screen steps, 31-37s soft pointer to the written breakdown."}, {"slug": "micro-web-services", "title": "Micro-Web Utilities & Static Client Sites Without Building Into the Void", "prompt": "People in [NICHE] keep asking how to estimate costs before calling. Sketch a lean, dependency-free static calculator page: the 4 sections worth showing, pure JS formula logic, and every manual check I must run before publishing."}, {"slug": "ecommerce-decks-copy", "title": "Client Pitch Decks & Product Visuals Without Mangled AI Text or License Surprises", "prompt": "Structure a grounded 10-slide client proposal for [OFFER]: clear slide headers without fluff, explicit [CLIENT METRIC] placeholders where real figures belong, and a calm closing next step."}], "de": [{"slug": "ai-agents-automation", "title": "Lead-Sortierung & Support-Vorentlastung: Wo Aufträge wirklich entstehen", "prompt": "Hilf mir, einem Betrieb in [BRANCHE] zuerst Nutzen an einem realen Engpass zu zeigen: Webhook-Felder für Lead-Vorsortierung, JSON-Schema, Eskalationsregeln und 5 schwierige Testfälle."}, {"slug": "faceless-short-video", "title": "Faceless-Kurzvideos ohne Kamera: Praxis statt Autopilot-Märchen", "prompt": "Schreiben Sie ein ruhiges 37-Sekunden-Skript zu [THEMA]: 0-4s direkte Alltagsfrage ohne Hype, 4-31s drei Screencast-Schritte, 31-37s lockerer Verweis auf den Leitfaden."}, {"slug": "micro-web-services", "title": "Statische Mikro-Webtools & Rechner bauen – ohne am Bedarf vorbei zu entwickeln", "prompt": "In der Branche [BRANCHE] fragen Kunden ständig vorab nach Kosten. Entwirf eine schlanke statische Rechner-Seite ohne Frameworks plus die konkrete QA-Checkliste vor Veröffentlichung."}, {"slug": "ecommerce-decks-copy", "title": "Kunden-Präsentationen & Produktmotive ohne verzerrte KI-Schrift oder Lizenzfallen", "prompt": "Gliedern Sie ein klares 10-Folien-Angebot für [ANGEBOT]: sachliche Überschriften, explizite Platzhalter wie [KUNDENWERT] und ein entspannter nächster Schritt."}], "es": [{"slug": "ai-agents-automation", "title": "Clasificación de leads y soporte: cómo surge la demanda real sin ingenuidad", "prompt": "Ayúdame a mostrar utilidad concreta a una empresa de [SECTOR] antes de ofrecer nada: diseña un triaje de leads con campos de webhook, esquema JSON estricto, reglas de escalado y 5 mensajes difíciles de prueba."}, {"slug": "faceless-short-video", "title": "Vídeos cortos sin cámara: flujo práctico frente a mitos de piloto automático", "prompt": "Redacta un guion realista de 37 segundos sobre [TEMA]: 0-4s pregunta directa sin humo, 4-31s tres pasos en pantalla, 31-37s invitación tranquila a ver la guía escrita."}, {"slug": "micro-web-services", "title": "Utilidades web y calculadoras estáticas sin construir en el vacío", "prompt": "En [NICHO] los clientes siempre preguntan cuánto cuesta antes de escribir. Diseña una landing estática sencilla con calculadora en JS puro y qué debo revisar a mano antes de publicarla."}, {"slug": "ecommerce-decks-copy", "title": "Presentaciones y fondos de producto sin textos rotos ni líos de licencia", "prompt": "Organiza 10 diapositivas sobrias para [OFERTA]: títulos directos, huecos explícitos como [DATO DEL CLIENTE] y un cierre práctico sin presión."}], "fr": [{"slug": "ai-agents-automation", "title": "Tri de leads et support client : d'où vient vraiment la demande", "prompt": "Aide-moi à montrer une valeur immédiate à un dirigeant dans le secteur [SECTEUR] : conçois un flux de tri de demandes avec champs webhook, schéma JSON, escalade humaine et 5 cas pièges à tester."}, {"slug": "faceless-short-video", "title": "Vidéos courtes faceless : méthode concrète loin des promesses automatiques", "prompt": "Écris un script sobre de 37 secondes sur [SUJET] : 0-4s observation honnête sans exagération, 4-31s trois étapes concrètes à l'écran, 31-37s renvoi calme vers le guide."}, {"slug": "micro-web-services", "title": "Micro-services web et calculateurs statiques sans développer dans le vide", "prompt": "Dans le secteur [SECTEUR], les prospects demandent toujours une estimation avant de réserver. Propose une page statique sans framework avec calculateur JS et la liste des contrôles manuels à passer."}, {"slug": "ecommerce-decks-copy", "title": "Présentations et décors produits sans texte généré douteux ni surprise de licence", "prompt": "Structure une proposition sobre de 10 slides pour [OFFRE] : titres nets, emplacements explicites comme [CHIFFRE CLIENT] et une conclusion posée."}], "pt": [{"slug": "ai-agents-automation", "title": "Triagem de leads e suporte: de onde vem a demanda real sem ilusão", "prompt": "Me ajude a mostrar utilidade real para uma empresa de [NICHO] antes de vender qualquer coisa: especifique um fluxo de triagem de leads com campos webhook, schema JSON, escalonamento humano e 5 mensagens ruins para testar."}, {"slug": "faceless-short-video", "title": "Vídeos curtos sem aparecer: o que funciona de verdade vs piloto automático", "prompt": "Crie um roteiro direto de 37 segundos sobre [TEMA]: 0-4s pergunta prática sem exagero, 4-31s três passos reais na tela, 31-37s convite tranquilo para ler o guia completo."}, {"slug": "micro-web-services", "title": "Páginas estáticas e calculadoras no Cursor sem criar produto no escuro", "prompt": "No nicho [NICHO], clientes sempre perguntam o preço antes do contato. Estruture uma página estática limpa com calculadora em JS puro e o checklist de conferência manual."}, {"slug": "ecommerce-decks-copy", "title": "Decks comerciais e visuais sem letras tortas de IA ou dor de cabeça com direitos", "prompt": "Monte a estrutura enxuta de 10 slides para [OFERTA]: títulos diretos sem exagero, marcações [DADO DO CLIENTE] e fechamento tranquilo."}]};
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
          "Задача: «" + goal + "» в категории «" + cat + "».

" +
          "Разбери по фактам, без воды:
" +
          "1) Как эту задачу обычно делают вручную по шагам и где теряют время.
" +
          "2) Как собрать её в 2026: чёткий шаблон или последовательность действий.
" +
          "3) Какие лимиты, лицензии и детали нужно перепроверить руками до запуска.";
      } else {
        outEl.textContent =
          "Task: " + goal + " (" + cat + ").

" +
          "Break this down by workflow and details, zero filler:
" +
          "1) Old manual step-by-step routine and where time leaks.
" +
          "2) 2026 workflow: a clean starting structure or prompt to test right away.
" +
          "3) Limits, licenses, and edge cases to verify manually before relying on the result.";
      }
    });
  }

  // 2b. Interactive Earn with AI Track Selector
  const earnBox = document.getElementById("earn-finder-box");
  if (earnBox) {
    const trackSel = document.getElementById("ef-track");
    const runBtn = document.getElementById("ef-run-btn");
    const outEl = document.getElementById("ef-output");
    const openLink = document.getElementById("ef-open-link");
    const lang = earnBox.getAttribute("data-lang") || "en";
    const updateEarnPreview = function () {
      if (!trackSel || !outEl) return;
      const tracks = EARN_BY_LANG[lang] || [];
      const picked = tracks.find(function (item) { return item.slug === trackSel.value; }) || tracks[0];
      if (!picked) return;
      outEl.textContent = picked.prompt;
      if (openLink) {
        openLink.setAttribute("href", picked.slug + "/index.html");
      }
    };
    if (trackSel) trackSel.addEventListener("change", updateEarnPreview);
    if (runBtn) runBtn.addEventListener("click", updateEarnPreview);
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
