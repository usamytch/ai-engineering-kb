# SPECTER3: Embeddings for scientific search and patent retrieval

- [Первоисточник](https://huggingface.co/blog/allenai/specter3), 2026-12-08.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

SPECTER3 specializes modern embedders for scientific papers and patents using task instructions, long inputs, filtered relevance data and reranker distillation. The release distinguishes short-list ranking from full-pool retrieval and documents distillation regressions on some trained tasks. Compression and late interaction introduce different quality and index-cost tradeoffs.

## Мой вывод

Для AIDB и научного поиска это предметный кандидат: длинные документы, запросы из реального использования и отдельный контроль новых задач. Сравнивать прежде всего с исходным Harrier: Recall@100 растёт с 79,6% до 82,4%, а не только с более старым SPECTER2. Метки отрицательных примеров очищаются моделью, поэтому независимая человеческая проверка relevance всё ещё нужна. Близкие ranking scores late interaction и single-vector не означают одинаковой цены индекса; улучшение retrieval не доказывает правильность ответа исследовательского агента.

## Опора в тексте

Блоки сохранённого текста: b00014-3e98b1abaa, b00016-9741dd04a6, b00020-92494d5a0a, b00024-daf869973b, b00026-c27e37cf01, b00029-85265774db, b00033-94a7f71c07, b00034-a49a7eb5dd, b00035-164910e504, b00040-ed8b88d27c. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
