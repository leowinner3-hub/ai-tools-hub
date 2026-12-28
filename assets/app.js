// AIKitBase v4 — Interactive Catalog Search, Stack Estimator & Gateway Helpers
(function () {
  const OFFERS_PREVIEW = {"global_submagic_ai": {"label": "Submagic — AI Short Video Captions & Editing", "gateway": "out", "target_url": "https://www.submagic.co/", "fallback_url": "https://aikitbase.com/en/tools/submagic/", "subid_key": "via", "affiliate_program_url": "https://www.submagic.co/affiliate", "commission": "30% lifetime recurring", "network": "FirstPromoter", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "global_synthesia_ai": {"label": "Synthesia — Business AI Video & Avatars", "gateway": "out", "target_url": "https://www.synthesia.io/", "fallback_url": "https://aikitbase.com/en/tools/synthesia/", "subid_key": "utm_content", "affiliate_program_url": "https://www.synthesia.io/", "commission": "25% recurring (12 mo, Starter/Creator)", "network": "Direct", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "global_n8n_ai": {"label": "n8n — AI Workflow & Agent Automation", "gateway": "out", "target_url": "https://n8n.io/", "fallback_url": "https://aikitbase.com/en/tools/n8n/", "subid_key": "utm_content", "affiliate_program_url": "https://n8n.io/", "commission": "30% recurring (12 mo)", "network": "Direct", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "global_getresponse_ai": {"label": "GetResponse — AI Email Marketing & Funnels", "gateway": "out", "target_url": "https://www.getresponse.com/", "fallback_url": "https://aikitbase.com/en/tools/getresponse/", "subid_key": "utm_content", "affiliate_program_url": "https://www.getresponse.com/affiliate-programs", "commission": "40-60% recurring (12 mo)", "network": "PartnerStack", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "global_beehiiv_ai": {"label": "beehiiv — Creator Newsletter & Monetization", "gateway": "out", "target_url": "https://www.beehiiv.com/", "fallback_url": "https://aikitbase.com/en/tools/beehiiv/", "subid_key": "utm_content", "affiliate_program_url": "https://www.beehiiv.com/partners", "commission": "up to 50-60% recurring (12 mo)", "network": "Direct", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "global_manychat_ai": {"label": "Manychat — Instagram/TikTok DM Automation", "gateway": "out", "target_url": "https://manychat.com/", "fallback_url": "https://aikitbase.com/en/tools/manychat/", "subid_key": "utm_content", "affiliate_program_url": "https://manychat.com/", "commission": "30-50% recurring (12 mo)", "network": "Direct", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "global_customgpt_ai": {"label": "CustomGPT.ai — B2B AI Support Agents", "gateway": "out", "target_url": "https://customgpt.ai/", "fallback_url": "https://aikitbase.com/en/tools/customgpt/", "subid_key": "utm_content", "affiliate_program_url": "https://customgpt.ai/partners/", "commission": "15-20% recurring (24 mo)", "network": "Direct", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "ru_timeweb_cloud": {"label": "Timeweb Cloud — VDS/VPS под n8n и AI-ботов (РФ)", "gateway": "out", "target_url": "https://timeweb.cloud/", "fallback_url": "https://aikitbase.com/ru/tools/timeweb-cloud/", "subid_key": "utm_content", "affiliate_program_url": "https://timeweb.cloud/partners", "commission": "up to 40% hosting / 20% VDS lifetime", "network": "Direct", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "ru_bothelp_ru": {"label": "BotHelp — Чат-боты и автоворонки для Telegram и ВК", "gateway": "out", "target_url": "https://bothelp.io/ru", "fallback_url": "https://aikitbase.com/ru/tools/bothelp/", "subid_key": "utm_content", "affiliate_program_url": "https://bothelp.io/ru/partners", "commission": "up to 35% recurring", "network": "Direct", "erid": "", "health_status": "ok", "status": "pending_owner_affiliate_link"}, "global_elevenlabs_ai": {"label": "ElevenLabs Affiliate Program", "gateway": "go", "target_url": "https://elevenlabs.io/", "fallback_url": "https://aikitbase.com/en/tools/elevenlabs-voice/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_elevenlabs_hub": {"label": "ElevenLabs (оплата в USD)", "gateway": "go", "target_url": "https://elevenlabs.io/", "fallback_url": "https://aikitbase.com/ru/tools/elevenlabs-voice/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_cursor_ai": {"label": "Cursor AI Pro Partner", "gateway": "go", "target_url": "https://www.cursor.com/?via=mastermind", "fallback_url": "https://aikitbase.com/en/tools/cursor-ai/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_cursor_hub": {"label": "Cursor (оплата в USD)", "gateway": "go", "target_url": "https://www.cursor.com/", "fallback_url": "https://aikitbase.com/ru/tools/cursor-ai/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_make_ai": {"label": "Make.com AI Automation Partner", "gateway": "go", "target_url": "https://www.make.com/", "fallback_url": "https://aikitbase.com/en/tools/make-automation/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_make_hub": {"label": "Make (оплата в USD)", "gateway": "go", "target_url": "https://www.make.com/", "fallback_url": "https://aikitbase.com/ru/tools/make-automation/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_gamma_ai": {"label": "Gamma App Affiliate", "gateway": "go", "target_url": "https://gamma.app/", "fallback_url": "https://aikitbase.com/en/tools/gamma-slides/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_gamma_hub": {"label": "Gamma (оплата в USD)", "gateway": "go", "target_url": "https://gamma.app/", "fallback_url": "https://aikitbase.com/ru/tools/gamma-slides/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_jasper_ai": {"label": "Jasper / Copywriting AI Partner", "gateway": "go", "target_url": "https://www.jasper.ai/", "fallback_url": "https://aikitbase.com/en/tools/jasper-copy/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_jasper_hub": {"label": "GoGPT — текстовые ИИ-модели в РФ", "gateway": "go", "target_url": "https://chat.gogpt.ru/", "fallback_url": "https://gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_heygen_ai": {"label": "HeyGen Creator Partner (Tier-2)", "gateway": "go", "target_url": "https://www.heygen.com/", "fallback_url": "https://aikitbase.com/en/tools/heygen-avatars/", "subid_key": "fp_sid", "erid": "", "health_status": "ok"}, "ru_heygen_hub": {"label": "HeyGen (оплата в USD)", "gateway": "go", "target_url": "https://www.heygen.com/", "fallback_url": "https://aikitbase.com/ru/tools/heygen-avatars/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_claude_ai": {"label": "Claude AI Workspace", "gateway": "go", "target_url": "https://claude.ai/", "fallback_url": "https://aikitbase.com/en/tools/claude-workspace/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_claude_hub": {"label": "GoGPT — доступ к Claude в РФ", "gateway": "go", "target_url": "https://chat.gogpt.ru/", "fallback_url": "https://gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_perplexity_ai": {"label": "Perplexity AI", "gateway": "go", "target_url": "https://www.perplexity.ai/", "fallback_url": "https://aikitbase.com/en/tools/perplexity-research/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_perplexity_hub": {"label": "GoGPT — мульти-чат ИИ в РФ", "gateway": "go", "target_url": "https://chat.gogpt.ru/", "fallback_url": "https://gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_midjourney_ai": {"label": "Midjourney Official", "gateway": "go", "target_url": "https://www.midjourney.com/", "fallback_url": "https://aikitbase.com/en/tools/midjourney-flux/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_midjourney_hub": {"label": "GoGPT — генерация изображений в РФ", "gateway": "go", "target_url": "https://chat.gogpt.ru/", "fallback_url": "https://gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "global_notion_ai": {"label": "Notion AI", "gateway": "go", "target_url": "https://www.notion.so/", "fallback_url": "https://aikitbase.com/en/tools/notion-ai-brain/", "subid_key": "subId1", "erid": "", "health_status": "ok"}, "ru_notion_hub": {"label": "Notion (ограничения для РФ)", "gateway": "go", "target_url": "https://www.notion.so/", "fallback_url": "https://aikitbase.com/ru/tools/notion-ai-brain/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_gogpt_site": {"label": "GoGPT — все нейросети на русском (МИР / СБП)", "gateway": "go", "target_url": "https://gogpt.ru/", "fallback_url": "https://chat.gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}, "ru_gogpt_tg": {"label": "GoGPT в Telegram — нейросети в боте", "gateway": "go", "target_url": "https://t.me/GoGptRuBot", "fallback_url": "https://chat.gogpt.ru/", "subid_key": "subid1", "erid": "", "health_status": "ok"}};
  const EARN_BY_LANG = {"ru": [{"slug": "ai-agents-automation", "title": "Автоматизация заявок и поддержки: откуда берутся задачи и реальные бюджеты", "prompt": "Смотри, я хочу сначала показать предпринимателю из ниши [НИША] пользу на конкретном узком месте — без красивых обещаний. Разбери по шагам процесс первичной сортировки входящих заявок: какие поля брать из формы, строгую JSON-схему ответа, когда сценарий обязан передать заявку человеку и на каких 5 плохих примерах его нужно проверить до показа."}, {"slug": "faceless-short-video", "title": "Faceless-видео без съёмки: экономика кредитов, лицензий и удержания", "prompt": "Напиши сценарий короткого вертикального ролика на 37 секунд по теме [ТЕМА] в стиле спокойного практика: 0–4 сек — прямой вопрос из реальной жизни (без крика и обещаний); 4–31 сек — 3 понятных факта на экране; 31–37 сек — спокойный переход в справочник."}, {"slug": "micro-web-services", "title": "Как пилить свои микро-сервисы и сайты с Cursor, не уходя в «разработку в стол»", "prompt": "Смотри, у аудитории в нише [НИША] постоянно возникает задача быстро посчитать смету до звонка. Помоги без лишней воды спроектировать статический одностраничник с калькулятором на чистом JS: какие 4 блока нужны на экране, формула расчёта и что именно проверить руками до публикации."}, {"slug": "ecommerce-decks-copy", "title": "Коммерческие презентации и визуал без «кривых нейробукв» и сюрпризов с правами", "prompt": "Помоги собрать план честного коммерческого предложения на 10 слайдов для сферы [НИША]: заголовки без рекламной воды, пометки [ДАННЫЕ КЛИЕНТА] там, где нужны реальные цифры заказчика, и понятный следующий шаг в конце."}], "en": [{"slug": "ai-agents-automation", "title": "Inbound Lead Routing & Support Triage: Where Demand Actually Comes From", "prompt": "Help me demonstrate real value to a small business in [INDUSTRY] before pitching anything. Map one concrete lead-triage bottleneck: exact webhook inputs, strict JSON output schema, mandatory human escalation rules, and 5 ugly test messages to verify first."}, {"slug": "faceless-short-video", "title": "Faceless Short-Form Video: What Actually Works vs 'Auto-Upload' Myths", "prompt": "Write a grounded 37-second vertical tutorial script on [TOPIC]: 0-4s candid question or myth check (zero hype), 4-31s three real screen steps, 31-37s soft pointer to the written breakdown."}, {"slug": "micro-web-services", "title": "Micro-Web Utilities & Static Client Sites Without Building Into the Void", "prompt": "People in [NICHE] keep asking how to estimate costs before calling. Sketch a lean, dependency-free static calculator page: the 4 sections worth showing, pure JS formula logic, and every manual check I must run before publishing."}, {"slug": "ecommerce-decks-copy", "title": "Client Pitch Decks & Product Visuals Without Mangled AI Text or License Surprises", "prompt": "Structure a grounded 10-slide client proposal for [OFFER]: clear slide headers without fluff, explicit [CLIENT METRIC] placeholders where real figures belong, and a calm closing next step."}], "de": [{"slug": "ai-agents-automation", "title": "Lead-Sortierung & Support-Vorentlastung: Wo Aufträge wirklich entstehen", "prompt": "Hilf mir, einem Betrieb in [BRANCHE] zuerst Nutzen an einem realen Engpass zu zeigen: Webhook-Felder für Lead-Vorsortierung, JSON-Schema, Eskalationsregeln und 5 schwierige Testfälle."}, {"slug": "faceless-short-video", "title": "Faceless-Kurzvideos ohne Kamera: Praxis statt Autopilot-Märchen", "prompt": "Schreiben Sie ein ruhiges 37-Sekunden-Skript zu [THEMA]: 0-4s direkte Alltagsfrage ohne Hype, 4-31s drei Screencast-Schritte, 31-37s lockerer Verweis auf den Leitfaden."}, {"slug": "micro-web-services", "title": "Statische Mikro-Webtools & Rechner bauen – ohne am Bedarf vorbei zu entwickeln", "prompt": "In der Branche [BRANCHE] fragen Kunden ständig vorab nach Kosten. Entwirf eine schlanke statische Rechner-Seite ohne Frameworks plus die konkrete QA-Checkliste vor Veröffentlichung."}, {"slug": "ecommerce-decks-copy", "title": "Kunden-Präsentationen & Produktmotive ohne verzerrte KI-Schrift oder Lizenzfallen", "prompt": "Gliedern Sie ein klares 10-Folien-Angebot für [ANGEBOT]: sachliche Überschriften, explizite Platzhalter wie [KUNDENWERT] und ein entspannter nächster Schritt."}], "es": [{"slug": "ai-agents-automation", "title": "Clasificación de leads y soporte: cómo surge la demanda real sin ingenuidad", "prompt": "Ayúdame a mostrar utilidad concreta a una empresa de [SECTOR] antes de ofrecer nada: diseña un triaje de leads con campos de webhook, esquema JSON estricto, reglas de escalado y 5 mensajes difíciles de prueba."}, {"slug": "faceless-short-video", "title": "Vídeos cortos sin cámara: flujo práctico frente a mitos de piloto automático", "prompt": "Redacta un guion realista de 37 segundos sobre [TEMA]: 0-4s pregunta directa sin humo, 4-31s tres pasos en pantalla, 31-37s invitación tranquila a ver la guía escrita."}, {"slug": "micro-web-services", "title": "Utilidades web y calculadoras estáticas sin construir en el vacío", "prompt": "En [NICHO] los clientes siempre preguntan cuánto cuesta antes de escribir. Diseña una landing estática sencilla con calculadora en JS puro y qué debo revisar a mano antes de publicarla."}, {"slug": "ecommerce-decks-copy", "title": "Presentaciones y fondos de producto sin textos rotos ni líos de licencia", "prompt": "Organiza 10 diapositivas sobrias para [OFERTA]: títulos directos, huecos explícitos como [DATO DEL CLIENTE] y un cierre práctico sin presión."}], "fr": [{"slug": "ai-agents-automation", "title": "Tri de leads et support client : d'où vient vraiment la demande", "prompt": "Aide-moi à montrer une valeur immédiate à un dirigeant dans le secteur [SECTEUR] : conçois un flux de tri de demandes avec champs webhook, schéma JSON, escalade humaine et 5 cas pièges à tester."}, {"slug": "faceless-short-video", "title": "Vidéos courtes faceless : méthode concrète loin des promesses automatiques", "prompt": "Écris un script sobre de 37 secondes sur [SUJET] : 0-4s observation honnête sans exagération, 4-31s trois étapes concrètes à l'écran, 31-37s renvoi calme vers le guide."}, {"slug": "micro-web-services", "title": "Micro-services web et calculateurs statiques sans développer dans le vide", "prompt": "Dans le secteur [SECTEUR], les prospects demandent toujours une estimation avant de réserver. Propose une page statique sans framework avec calculateur JS et la liste des contrôles manuels à passer."}, {"slug": "ecommerce-decks-copy", "title": "Présentations et décors produits sans texte généré douteux ni surprise de licence", "prompt": "Structure une proposition sobre de 10 slides pour [OFFRE] : titres nets, emplacements explicites comme [CHIFFRE CLIENT] et une conclusion posée."}], "pt": [{"slug": "ai-agents-automation", "title": "Triagem de leads e suporte: de onde vem a demanda real sem ilusão", "prompt": "Me ajude a mostrar utilidade real para uma empresa de [NICHO] antes de vender qualquer coisa: especifique um fluxo de triagem de leads com campos webhook, schema JSON, escalonamento humano e 5 mensagens ruins para testar."}, {"slug": "faceless-short-video", "title": "Vídeos curtos sem aparecer: o que funciona de verdade vs piloto automático", "prompt": "Crie um roteiro direto de 37 segundos sobre [TEMA]: 0-4s pergunta prática sem exagero, 4-31s três passos reais na tela, 31-37s convite tranquilo para ler o guia completo."}, {"slug": "micro-web-services", "title": "Páginas estáticas e calculadoras no Cursor sem criar produto no escuro", "prompt": "No nicho [NICHO], clientes sempre perguntam o preço antes do contato. Estruture uma página estática limpa com calculadora em JS puro e o checklist de conferência manual."}, {"slug": "ecommerce-decks-copy", "title": "Decks comerciais e visuais sem letras tortas de IA ou dor de cabeça com direitos", "prompt": "Monte a estrutura enxuta de 10 slides para [OFERTA]: títulos diretos sem exagero, marcações [DADO DO CLIENTE] e fechamento tranquilo."}]};
  const STACKS = {"faceless-shorts-stack": {"est": "$25–$54", "tools": [{"slug": "elevenlabs-voice", "name": "ElevenLabs", "price": "$6/mo", "price_ru": "$6/мес", "role": {"en": "Commercial voiceover & dubbing", "ru": "Коммерческая озвучка и дубляж"}}, {"slug": "submagic", "name": "Submagic", "price": "Check site", "price_ru": "На сайте (USD)", "role": {"en": "Auto captions, B-roll & pacing", "ru": "Динамические субтитры и B-roll"}}, {"slug": "synthesia", "name": "Synthesia", "price": "~$29/mo", "price_ru": "~$29/мес", "role": {"en": "Optional 3–5s presenter hook", "ru": "Опционально: бизнес-аватар"}}]}, "self-hosted-n8n-automation": {"est": "$5–$10", "tools": [{"slug": "n8n", "name": "n8n", "price": "$0", "price_ru": "$0", "role": {"en": "Self-hosted workflow engine (free)", "ru": "Бесплатный движок сценариев n8n"}}, {"slug": "timeweb-cloud", "name": "Timeweb Cloud", "price": "RUB VDS", "price_ru": "RUB VDS", "role": {"en": "Always-on VDS server (RU / RUB)", "ru": "Круглосуточный VDS (оплата в ₽)"}}, {"slug": "make-automation", "name": "Make", "price": "$0–$12/mo", "price_ru": "$0–$12/мес", "role": {"en": "Optional no-ops cloud backup", "ru": "Опционально: облачный Make"}}]}, "ai-customer-support-agent": {"est": "$99+", "tools": [{"slug": "customgpt", "name": "CustomGPT.ai", "price": "Check site", "price_ru": "На сайте (USD)", "role": {"en": "Grounded RAG knowledge-base agent", "ru": "ИИ-агент строго по документам"}}, {"slug": "n8n", "name": "n8n", "price": "$0 self-host", "price_ru": "$0 свой VDS", "role": {"en": "Ticket routing & Telegram escalation", "ru": "Маршрутизация и эскалация в Telegram"}}]}, "creator-auto-funnel": {"est": "$15–$58", "tools": [{"slug": "manychat", "name": "Manychat", "price": "$0–$15/mo", "price_ru": "$0–$15/мес", "role": {"en": "Global IG/TikTok DM trigger", "ru": "Global IG/TikTok триггер"}}, {"slug": "bothelp", "name": "BotHelp", "price": "1 999 ₽/мес", "price_ru": "1 999 ₽/мес", "role": {"en": "RU Telegram & VK funnel", "ru": "RU Telegram и ВК автоворонка"}}, {"slug": "beehiiv", "name": "beehiiv", "price": "$0 / Paid", "price_ru": "$0 / Paid", "role": {"en": "Creator newsletter asset", "ru": "Global email-рассылка"}}, {"slug": "getresponse", "name": "GetResponse", "price": "Check site", "price_ru": "На сайте (USD)", "role": {"en": "Automated ecommerce emails", "ru": "Автоворонки и лендинги"}}]}};
  const SITE_BASE = "https://aikitbase.com";

  // 1. Copy prompt buttons
  document.addEventListener("click", function (ev) {
    const btn = ev.target.closest("[data-copy-target]");
    if (!btn) return;
    const box = document.getElementById(btn.getAttribute("data-copy-target"));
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

  // 2. Live Catalog Search & Category Filter
  const searchInput = document.getElementById("catalog-search");
  const grid = document.getElementById("catalog-grid");
  const countEl = document.getElementById("catalog-count");
  const ruBtn = document.getElementById("filter-ru-only");
  if (grid) {
    let activeCat = "all";
    let ruOnly = false;
    const cards = Array.from(grid.querySelectorAll(".tool-card"));
    const countSuffix = (countEl && countEl.textContent.split(" ").slice(1).join(" ")) || "shown";
    const applyFilter = function () {
      const q = ((searchInput && searchInput.value) || "").trim().toLowerCase();
      let shown = 0;
      cards.forEach(function (card) {
        const cat = card.getAttribute("data-category");
        const isRu = card.getAttribute("data-ru") === "1";
        const blob = card.getAttribute("data-search") || "";
        const okCat = activeCat === "all" || cat === activeCat;
        const okRu = !ruOnly || isRu;
        const okQ = !q || blob.indexOf(q) !== -1;
        const visible = okCat && okRu && okQ;
        card.style.display = visible ? "" : "none";
        if (visible) shown += 1;
      });
      if (countEl) countEl.textContent = shown + " " + countSuffix;
    };
    if (searchInput) searchInput.addEventListener("input", applyFilter);
    document.querySelectorAll("[data-cat-filter]").forEach(function (pill) {
      pill.addEventListener("click", function () {
        activeCat = pill.getAttribute("data-cat-filter") || "all";
        document.querySelectorAll("[data-cat-filter]").forEach(function (x) { x.classList.remove("active"); });
        pill.classList.add("active");
        applyFilter();
      });
    });
    if (ruBtn) {
      ruBtn.addEventListener("click", function () {
        ruOnly = !ruOnly;
        ruBtn.classList.toggle("active", ruOnly);
        applyFilter();
      });
    }
  }

  // 3. Interactive Stack & Cost Estimator
  const est = document.getElementById("stack-estimator");
  if (est) {
    const lang = est.getAttribute("data-lang") || "en";
    const prefix = est.getAttribute("data-prefix") || "";
    const listEl = document.getElementById("est-tools-list");
    const totalEl = document.getElementById("est-total-val");
    const wfLink = document.getElementById("est-open-wf");
    const perMo = lang === "ru" ? "/ мес" : "/ mo";
    est.querySelectorAll("[data-est-tab]").forEach(function (tab) {
      tab.addEventListener("click", function () {
        const slug = tab.getAttribute("data-est-tab");
        const stack = STACKS[slug];
        if (!stack || !listEl) return;
        est.querySelectorAll("[data-est-tab]").forEach(function (x) { x.classList.remove("active"); });
        tab.classList.add("active");
        listEl.innerHTML = stack.tools.map(function (t) {
          const role = (t.role && (t.role[lang] || t.role.en)) || "";
          return '<div class="est-item"><div><a class="est-item-name" href="' + prefix + 'tools/' + t.slug + '/index.html">' + t.name + '</a><div class="est-item-role">' + role + '</div></div><span class="est-item-price">' + (lang === "ru" ? t.price_ru : t.price) + '</span></div>';
        }).join("");
        if (totalEl) totalEl.innerHTML = stack.est + ' <span style="font-size:0.95rem;color:var(--term-muted);">' + perMo + '</span>';
        if (wfLink) wfLink.setAttribute("href", prefix + "workflows/" + slug + "/index.html");
      });
    });
  }

  // 3b. Recurring Affiliate Table Market Filter
  const affTable = document.getElementById("affiliate-table");
  if (affTable) {
    document.querySelectorAll("[data-aff-filter]").forEach(function (pill) {
      pill.addEventListener("click", function () {
        const mode = pill.getAttribute("data-aff-filter") || "all";
        document.querySelectorAll("[data-aff-filter]").forEach(function (x) { x.classList.remove("active"); });
        pill.classList.add("active");
        affTable.querySelectorAll(".aff-row").forEach(function (row) {
          const m = row.getAttribute("data-aff-market");
          row.style.display = (mode === "all" || m === mode) ? "" : "none";
        });
      });
    });
  }

  // 4. Interactive Earn with AI Track Selector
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
      if (openLink) openLink.setAttribute("href", picked.slug + "/index.html");
    };
    if (trackSel) trackSel.addEventListener("change", updateEarnPreview);
    if (runBtn) runBtn.addEventListener("click", updateEarnPreview);
  }

  // 5. Double Opt-In Email Subscription Handler (Non-RU editions only)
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

  // 6. Dual-mode /go/[offer] forwarding on github.io and local preview modal
  document.addEventListener("click", function (ev) {
    const link = ev.target.closest("a[data-go-offer]");
    if (!link) return;
    const slug = link.getAttribute("data-go-offer");
    const src = link.getAttribute("data-go-src") || "local_preview";
    const offer = OFFERS_PREVIEW[slug];
    if (!offer) return;
    if (/github\.io$/i.test(window.location.hostname) && offer.gateway === "go") {
      ev.preventDefault();
      window.location.href = SITE_BASE + "/go/" + encodeURIComponent(slug) + "?src=" + encodeURIComponent(src);
      return;
    }
    if (window.location.protocol !== "file:") return;
    ev.preventDefault();
    const base = offer.health_status === "ok" ? offer.target_url : offer.fallback_url;
    const dest = new URL(base);
    dest.searchParams.set(offer.subid_key || "subid1", src);
    let modal = document.getElementById("go-preview-modal");
    if (!modal) {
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
      modal.addEventListener("click", function (e) {
        if (e.target === modal || e.target.id === "gpm-close") modal.classList.remove("open");
      });
    }
    document.getElementById("gpm-title").textContent = "/" + (offer.gateway || "go") + "/" + slug;
    document.getElementById("gpm-label").textContent = offer.label;
    document.getElementById("gpm-url").textContent = dest.toString();
    modal.classList.add("open");
  });
})();
