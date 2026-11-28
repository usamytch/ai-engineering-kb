# Perplexity and Intelligence

- [Первоисточник](https://openai.com/index/perplexity-and-intelligence), 2026-11-22.
- Прочитан полный текст. Статус: `ai-draft`; эксперименты не воспроизводились.

## Original-language synopsis

Jakub Pachocki proposes shared progress and safety measures informed by pretraining loss. The disclosed series uses a fixed snapshot of OpenAI's internal codebase; the essay explicitly recognizes cross-lab comparability and post-training limitations.

## Мой вывод

Важный текст о том, как лаборатория предлагает измерять развитие базовых моделей. Я читаю его как позицию и набор исследовательских гипотез. Приведённые уровни loss нельзя переносить между датасетами, токенизаторами и лабораториями, а заявленные будущие пороги способностей не являются установленным законом.

Для нашей AIDB практический вывод скромнее: иметь устойчивые измерения базовой модели полезно, но они не заменяют проверку действий агента, памяти и восстановления после ошибок. Сам автор отмечает, что chain-of-thought может улучшать возможности без снижения perplexity. Предлагаемые ограничения темпа разработки здесь обсуждаются, а не описываются как уже принятый стандарт.

## Опора в тексте

Блоки локального снимка: `b00011-fd9ac137a1`, `b00018-8c4993fe74`, `b00020-fc6c2440fe`, `b00022-159051f8ae`, `b00024-f4be85c723`, `b00038-c43a8e752a`, `b00040-ad836f922f`. Хеши сохранены в [реестре чтения](../../inbox/2026-W48/web-reading.json).
