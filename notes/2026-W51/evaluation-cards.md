# Open, Standardized Reporting for the EU AI Office’s Harmful Manipulation Evaluations

- [Первоисточник](https://huggingface.co/blog/evaleval-eu-ai-office), 2026-12-10.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Evaluation Cards publish standardized run metadata and traces for a subset of harmful-manipulation evaluations. Task selection, simulated users, graders and treatment of API-blocked responses materially affect interpretation. API-level tests with minimal prompts do not directly measure the behavior of full consumer products.

## Мой вывод

Главная ценность — воспроизводимая единица «запуск + настройки + trace», а не очередная сводная таблица лидеров. В одном примере смена трактовки API-blocked ответов меняет порядок моделей. Следует отдельно считать блокировку провайдером, отказ самой модели и полезность ответа, показывая чувствительность вывода к rubric. Прочитана публикация о формате отчётности; сам большой отчёт, код всех graders и индивидуальные traces здесь не проверялись.

## Опора в тексте

Блоки сохранённого текста: b00003-d04d1ca7a5, b00006-aa1f1eb363, b00019-5e26b56d94, b00021-faa3f92c04, b00024-e7bd583aa0, b00027-f45063e02c, b00031-3d14c2d90e, b00033-8c9c7f2a68, b00038-49f50e0023. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
