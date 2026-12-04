# Accurate scientific data curation and citation verification with Google Antigravity

- [Первоисточник](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity), 2026-12-01.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Antigravity introduces dataset curation with source coordinates and separate checks for reference existence and claim support. It evaluates extraction against expert-curated fields and distinguishes claim identification from verification. Open-access retrieval and human inspection remain part of the workflow; API cost estimates exclude harness pricing.

## Мой вывод

Самое полезное для AIDB — разделение существования ссылки, точности извлечённого значения и смысловой поддержки утверждения. Совпадение цитаты с PDF не доказывает правильность её интерпретации. Средний F1 извлечения 0,65 оставляет существенный объём пропусков и ошибок; 95,1% precision проверки claims относится к отдельному этапу, а не ко всему пайплайну. Это разбор публикации о продукте: whitepaper, приложения и сами инструменты отдельно не воспроизводились. Формат provenance с координатами стоит взять как ориентир.

## Опора в тексте

Блоки сохранённого текста: b00016-95fcf0d0e5, b00019-4a272cabfc, b00023-d2790b2fac, b00026-30ab347531, b00063-cb131bf47a, b00064-b3600a99b4, b00070-b6e113d88f, b00071-59fd1ecd99, b00073-f5adf5cd62, b00075-6ee6ca77f9, b00076-65b7769122, b00101-5017bda017. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
