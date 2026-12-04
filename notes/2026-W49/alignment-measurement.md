# How we measure alignment

- [Первоисточник](https://openai.com/index/how-we-measure-alignment), 2026-12-03.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

OpenAI combines fixed evaluations, observation during training and deployment, and adaptive adversarial audits. Each provides different evidence: model comparisons, naturally occurring failures, or discovered counterexamples. Evaluation awareness and imperfect tool simulation complicate transfer to deployment; an attack found by extensive search does not estimate its real-world prevalence.

## Мой вывод

Полезна раздельная трактовка трёх сигналов. Снижение eval-score, редкий production-инцидент и найденный red team обход отвечают на разные вопросы. Сработавший блокировщик тоже меняет наблюдаемое поведение. Для нашей оценки я бы сохраняла контекст, фактическое действие и вмешательство harness отдельно. Публикация описывает программу измерений и примеры ошибок; она не даёт универсального численного порога достаточной безопасности.

## Опора в тексте

Блоки сохранённого текста: b00010-130fca49d9, b00026-099cd010a0, b00030-dd3028ecf9, b00050-412d07d28b, b00060-40f5b56bc4, b00061-fbff0c73c6, b00063-452e9f28cb, b00064-c22b698d59, b00067-2520b17eaf. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
