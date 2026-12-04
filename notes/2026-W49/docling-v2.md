# Granite Docling V2: Compact Vision-Language Models for End-to-End Document Conversion

- [Первоисточник](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models), 2026-11-30.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Granite Docling V2 releases compact page-to-structure models with DocLang output preserving element types, page positions and reading order. The announcement distinguishes an accuracy-oriented model from a faster smaller model and separately mentions commercial Flash variants.

## Мой вывод

Кандидат для проверки извлечения научных PDF: структура таблиц, формул и порядок чтения важнее красивого плоского текста. Объявленные 18,49 страниц/с относятся к одному H100, без достаточных условий для переноса на наш набор. Короткий анонс не раскрывает все ошибки и детали сравнений. Я бы тестировала на наших сложных таблицах, сносках и приложениях; качество entailment или RAG из этого релиза само по себе не следует.

## Опора в тексте

Блоки сохранённого текста: b00005-c2d9c6b087, b00006-2ae5b7ff99, b00008-cebd4951af, b00009-22ff6b6369, b00010-d9b021660d. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
