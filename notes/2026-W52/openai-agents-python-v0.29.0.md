# v0.29.0

- [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0), 2026-12-21.
- Прочитано полное описание релиза. Разбор имеет статус `ai-draft`. Установка и поведение SDK не проверялись.

## Original-language synopsis

The SDK adds an optional A2A executor and cooperative cancellation for non-streaming runs. The release review notes that older workers cannot resume runs written with RunState schema 1.28. This matters when workers from multiple releases share a queue.

## Мой вывод

Важное ограничение для поэтапного обновления — старый обработчик не возобновит запуск со схемой 1.28. До перехода проверила бы возобновление и откат на сохранённом состоянии с незавершённым подтверждением.

## Опора в тексте

Основание находится в разделе Release readiness review и в блоке Key Changes, где указаны RunState schema 1.28 и optional A2A executor. Хеш описания — в [реестре чтения](../../inbox/2026-W52/web-reading.json).
