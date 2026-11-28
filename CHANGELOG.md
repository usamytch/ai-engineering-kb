# Changelog

Все заметные изменения содержания фиксируются здесь. Автоматически сгенерированный inbox сам по себе не считается изменением позиции базы.

## 2026-11-28

- Обновлён inbox за 20–28 ноября: 1 139 уникальных версий и URL, включая 760 новых работ arXiv, 350 обновлений, 24 публикации и 5 релизов. Все 14 источников пройдены без лимита; границы полноты зафиксированы в [аудите](inbox/2026-W48/source-audit.md).
- Каждая запись получила первичный анализ. Добавлены 24 полнотекстовых научных разбора, 11 заметок по публикациям и 2 по release notes; [маршрут чтения](inbox/2026-W48/reading-guide.md) содержит мои выжимки, ограничения и предложения экспериментов.
- Сверена v2 Compaction-Friendly с прочитанной ранее v1: отдельно отмечены новые проверки нарушений и отсутствие установленной причинной связи. Прежняя версия сохранена.
- [Каталог](inbox/2026-W48/catalog.html) разделяет новые работы, ревизии и глубину чтения. Все разборы — `ai-draft`; инженерные позиции и пользовательские правила не менялись.

## 2026-11-20

- Восстановлен inbox за 16 октября — 20 ноября: 6 393 разные версии и URL, включая 4 328 впервые опубликованных работ arXiv и 1 843 обновления прежних работ. Один известный релиз не повторяется в triage.
- Добавлены Hugging Face, Google Research, DeepMind, OpenAI и Anthropic Engineering. [Аудит источников](inbox/2026-W47/source-audit.md) фиксирует даты, пагинацию и ограничения снимков лент.
- Каждая запись получила первичный анализ аннотации или описания. Подготовлены 41 полнотекстовый разбор научных работ, 12 заметок по инженерным публикациям и [резюме с маршрутом чтения](inbox/2026-W47/reading-guide.md). Статус — `ai-draft`; инженерные позиции автоматически не менялись.
- Добавлен [локальный каталог](inbox/2026-W47/catalog.html) с поиском, тематическими фильтрами и разделением новых работ, обновлений и глубины чтения.
- Исправлены обработка RSS CDATA и gzip-ответов. Анализ всего inbox возобновляется по проверенным результатам; независимое чтение статей сохраняет последовательное обновление общего inbox.

## 2026-10-16

- Исправлено ограниченное discovery: полная пагинация arXiv по дате обновления и GitHub releases, явное начало периода, отсутствие скрытого лимита, отчёт покрытия и ошибка при неполном обходе.
- Дедупликация учитывает старые плоские inbox и versioned papers; повторное обновление сохраняет разборы текущего inbox.
- Восстановлена очередь за 16 сентября — 16 октября и подготовлен [маршрут чтения](inbox/2026-W42/reading-guide.md) по памяти, compaction, мультимодальному RAG и качеству оценки. Выводы не перенесены в adoption radar автоматически.
- Добавлен последовательный разбор явной selection с сохранением каждого результата; улучшены диагностика цитат и проверка чисел в конце предложения. Все AI-разборы требуют отдельного human approval.

## 2026-08-19

- Inbox переведён на папки ISO-недель: `index.md`, `manifest.json`, `closeout.json`; повторный discovery сохраняет ручные marker-решения.
- Добавлены canonical modern/legacy arXiv IDs и жёсткое version pinning: разные `/abs`, `/pdf`, `/html`, `/src` формы сходятся к одной версии, а `v2` не перезаписывает `v1`.
- Реализована загрузка именно статей: HTML + PDF, TeX для review или fallback; raw artifacts кэшируются локально в `.aidb/` с URL/MIME/size/SHA-256 provenance.
- Добавлены semantic HTML extraction, безопасный static TeX parser без компиляции и optional `pdftotext` fallback; abstract/error pages не проходят full-text quality gate.
- Добавлен evidence-first deep summary через изолированный `codex exec` или OpenAI Responses API: строгая JSON Schema, exact-quote/block-ID validation, numeric grounding и deterministic Markdown render.
- Добавлены команды полного ритуала: `week-start`, `week-status`, `week-process`, `review`, `paper-approve`, `week-close`, а также низкоуровневые `paper fetch/extract/summarize/process/status`.
- AI summaries имеют статус `ai-draft` до явного human approval; partial failure не ставит `[x]` и остаётся resumable.

## 2026-08-04

- Добавлен `make triage`: безопасная обработка `drop/watch/note/review`, dry-run и scaffolds для source notes и adoption reviews.
- Triage-исход указывается коротким маркером в checkbox: `[d]` (drop), `[w]` (watch), `[n]` (note), `[r]` (review); ошибочная разметка останавливает обработку с явной ошибкой.
- Checkbox — единственный ручной ввод: поле `Triage` добавляется автоматически после обработки, а в необработанной записи отвергается.
- Каждый inbox содержит краткую легенду допустимых checkbox-маркеров.

## 2026-08-01

- Создана исходная taxonomy по мотивам *AI Engineering* Chip Huyen.
- RAG и агенты выделены в самостоятельные расширенные разделы.
- Добавлены source registry, adoption radar и процесс weekly discovery / monthly synthesis.
- Добавлен seed snapshot: MCP specification 2026-07-28, A2A 1.0, ADK 2.0, текущие agent/RAG материалы и benchmarks.
- Добавлены локальные проверки и scheduled discovery workflow для будущего GitHub-репозитория.
- Добавлен LangGraph adoption snapshot: OSS-метрики, production cases, роль в agentic RAG и статус `Trial`.
