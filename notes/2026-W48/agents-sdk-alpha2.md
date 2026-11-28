# Agents SDK v1.0.0-alpha.2

- [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.2), 2026-11-23.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The preview adds resumable conversation and approval state, supported native Codex approval recovery, tool hooks and opt-in text redaction. New checkpoint formats require upgrading readers first. Recovery depends on restored workspace, authorization policy and required hooks.

## Мой вывод

Самое существенное — перенос между воркерами включает историю и ожидающее
разрешение. При этом восстановление разрешено лишь для ограниченного случая
нативного вызова; после сбоя нужно сверить внешние эффекты. Отмена вызова также
не гарантирует остановку работы инструмента после срока очистки.

Я бы использовала релиз как список контрактов для собственного runtime:
единственный писатель состояния, атомарные условные записи, повторная проверка
доступности инструмента и сохранение одобренных аргументов. Сохранённая история
сама по себе этих свойств не даёт.

Redaction текста не покрывает бинарные данные и нативные операции Codex.
Содержимое результатов может попасть в tracing; настройки нужно проверять
отдельно. Это GitHub-only preview в самостоятельной линии релизов, а не
замена стабильной версии одним обновлением номера.

## Опора в тексте

Разделы Upgrading, Sessions and approvals, Tool execution, Redaction and
tracing. Хеш описания — в [реестре чтения](../../inbox/2026-W48/web-reading.json).
