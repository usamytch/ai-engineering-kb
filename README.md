# AI Engineering Knowledge Base

Практическая база знаний о разработке приложений на foundation models. Структура вдохновлена книгой Chip Huyen *AI Engineering: Building Applications with Foundation Models*, но RAG и агенты вынесены в отдельные, расширенные направления.

**Последнее обновление inbox:** 2026-12-04. [Маршрут чтения и резюме важных работ](inbox/2026-W49/reading-guide.md), [локальный каталог с поиском](inbox/2026-W49/catalog.html), [покрытие источников](inbox/2026-W49/source-audit.md). Инженерные позиции обновляются отдельно от discovery и AI-разборов.

## Зачем эта база

- быстро понять, где новый подход находится на шкале от интересной статьи до production-практики;
- хранить не просто ссылки, а выводы, ограничения и проверяемые решения;
- связывать статьи, документацию, эксперименты, метрики и продуктовый эффект;
- не зависеть от конкретного провайдера или фреймворка;
- сохранять историю: что мы приняли, что отложили и почему.

## Карта

| Раздел | Главный вопрос |
| --- | --- |
| [00. Карта AI Engineering](knowledge/00-map.md) | Как части системы связаны друг с другом? |
| [01. Модели и интерфейсы](knowledge/01-models-and-interfaces.md) | Как выбирать модели и следить за изменениями API? |
| [02. Evaluation](knowledge/02-evaluation.md) | Как измерять качество до и после релиза? |
| [03. Context engineering и RAG](knowledge/03-context-and-rag.md) | Как доставлять модели нужные знания и проверять retrieval? |
| [04. Агенты](knowledge/04-agents.md) | Когда нужен агент, как устроить tools, memory и orchestration? |
| [05. Данные и adaptation](knowledge/05-data-and-adaptation.md) | Когда хватит prompting/RAG, а когда нужен finetuning? |
| [06. Production](knowledge/06-production.md) | Как контролировать latency, cost, reliability и observability? |
| [07. Safety и governance](knowledge/07-safety-and-governance.md) | Как ограничивать полномочия и защищать данные и инструменты? |
| [08. Product и adoption](knowledge/08-product-and-adoption.md) | Как переводить технологию из статьи в полезную функцию? |

Отдельно:

- [SOURCES.md](SOURCES.md) — проверенный реестр ключевых источников;
- [ADOPTION.md](ADOPTION.md) — текущие инженерные позиции по подходам;
- [PROCESS.md](PROCESS.md) — недельный и месячный цикл обновления;
- [inbox/](inbox/README.md) — автоматические находки, ещё не принятые в базу;
- [papers/](papers/README.md) — versioned metadata, analyses и deep summaries статей;
- [digests/](digests/README.md) — итоги закрытых недель;
- [notes/](notes/README.md) — карточки источников после исхода `note`;
- [reviews/](reviews/README.md) — adoption reviews после исхода `review`;
- [CHANGELOG.md](CHANGELOG.md) — история содержательных изменений.

## С чего начать

1. Прочитать [карту](knowledge/00-map.md), чтобы увидеть общий pipeline.
2. Для прикладной разработки — [RAG](knowledge/03-context-and-rag.md), затем [агенты](knowledge/04-agents.md).
3. Перед экспериментом посмотреть [evaluation](knowledge/02-evaluation.md) и [adoption radar](ADOPTION.md).
4. Новую статью сначала положить в inbox или оформить по [шаблону источника](templates/source-note.md). Не переносить вывод в основную базу без проверки первоисточника и применимости.

## Главный принцип

Усложнять систему только после измеренного failure mode:

```text
prompt + structured output
  → retrieval
  → hybrid retrieval + reranking
  → deterministic tool workflow
  → single agent with tools
  → multi-agent / agentic RAG
  → finetuning
```

Это не универсальный порядок внедрения, а безопасный default: каждый следующий уровень добавляет стоимость, nondeterminism и новые способы отказа.

## Еженедельный ритуал

Discovery обходит страницы arXiv по `lastUpdatedDate` до начала окна и все
страницы GitHub releases, после чего дедуплицирует версии и ссылки по истории.
Скрытого лимита в 10 статей больше нет. Обычный запуск охватывает 8 дней;
после перерыва начало периода нужно задать явно:

```bash
python3 -m aidb week-start --since 2026-10-16T13:47:13.261442+00:00 --week 2026-W47 \
  --cache-dir artifacts/discovery-2026-11-20
```

`manifest.json → discovery` содержит границы периода, число страниц по каждому
источнику и признак полноты. Любая ошибка, неизвестная полнота RSS или явный
`--limit-per-feed N` с обрезкой дают ненулевой exit code; полученная часть
сохраняется. `--limit-per-feed 0` (default) означает отсутствие ограничения.
Кэш используйте для возобновления того же сбора; для нового снимка задавайте
новую папку. Полнота относится к запросам из `watchlist.json`, а не ко всем
статьям по AI. Новая версия старой статьи включается по дате обновления.

Для инженерных RSS явно задан режим `dated-feed-snapshot`: полностью читается
доступная лента, проверяются даты и достижение начала периода. Это полнота
снимка ленты, а не гарантия полноты архива издателя или истории правок.
Anthropic Engineering читается по датированным карточкам с проверкой даты на
странице статьи; если видимая часть индекса не достигает начала периода,
сбор сообщает о неполноте. `lastmod` sitemap не используется как дата публикации.

Полный первичный анализ inbox не меняет ручные решения triage:

```bash
python3 scripts/screen_inbox.py --week 2026-W47 --workers 3
python3 scripts/read_selection.py --week 2026-W47 --resume --workers 3
python3 scripts/render_screening.py --week 2026-W47
```

`screening.jsonl` хранит отдельное заключение по каждой аннотации или описанию,
дословную опору и хеш входа. При возобновлении используются проверенные результаты;
невалидные записи исправляются отдельно. Полнотекстовые разборы задаются явной
selection и остаются `ai-draft`. Каталог строится только при полном покрытии
актуального manifest; в нём различаются первичный отбор и подробное чтение.
Полные тексты можно обрабатывать одновременно, но общий inbox обновляет один
координатор после проверки каждого результата.

Требуется Python 3.10+. Внешние Python-зависимости для основного pipeline не
нужны. PDF text fallback использует `pdftotext` или, при его отсутствии,
опциональный `pypdf` (`python3 -m pip install pypdf`). Обычно основным
источником служит arXiv HTML, затем безопасно разобранный TeX.

```bash
make week-start                 # inbox/2026-W34/{index.md,manifest.json}
# поставить d/w/n/r в index.md
make week-process PROVIDER=codex
make review                     # AI drafts, ожидающие человека
make paper-approve PAPER=2608.16889v1 REVIEWER=mesherin
make week-close
make check
```

Маркеры:

- `[d]` — сохранить drop в истории и больше не разбирать;
- `[w]` — оставить metadata/abstract в watchlist;
- `[n]` — скачать полную статью и сделать evidence-first deep summary;
- `[r]` — то же плюс TeX и scaffold adoption review;
- `[x]` — pipeline успешно применил решение.

`[n]`/`[r]` получают `[x]` только после full-text quality gate, structured LLM
output и проверки всех evidence-ссылок. При ошибке marker остаётся прежним, а
карточка получает поле `Error`, поэтому запуск можно безопасно повторить.
Summary целиком пишется на доминирующем языке самой статьи; AIDB не
переводит анализ под язык интерфейса, а evidence quotes всегда остаются дословными.

По умолчанию provider `codex` запускает отдельный `codex exec` в пустой
временной директории с read-only sandbox и строгой JSON Schema. Для unattended
запуска можно выбрать Responses API:

```bash
OPENAI_API_KEY=... make week-process PROVIDER=openai MODEL=gpt-5.6
```

Ключ читается только из `OPENAI_API_KEY`, не сохраняется и не выводится.
Выбор model можно переопределить одинаково для weekly и одиночной статьи.

Одну статью удобно прогнать отдельно:

```bash
make paper PAPER=2608.16889v1 PROVIDER=codex
make paper-status PAPER=2608.16889v1
```

Версия `vN` обязательна: `v2` никогда не перезаписывает `v1`. Полные
`article.html`, `paper.pdf`, `source.tar.gz`, `document.jsonl` и `document.md`
лежат в gitignored `.aidb/artifacts/`; Git хранит только metadata, provenance,
structured analysis и summary в `papers/arxiv/<id>/versions/vN/`.

Старые `inbox/YYYY-MM-DD.md` и `make triage` остаются совместимыми на время
миграции. Новые запуски используют папки ISO-недель.
