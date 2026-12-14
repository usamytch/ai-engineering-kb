# v0.27.0

- [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0), 2026-12-09.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The stable SDK adds optional tool call IDs, waits for parallel input guardrails before subsequent model turns, preserves pending child approvals and hardens MCP cleanup, stored history and sandbox restoration.

## Мой вывод

Первый model request и обычные tools всё ещё могут стартовать параллельно с input guardrail; для проверки до первого запроса нужен последовательный режим. Восстановление после частичного отказа должно сохранять отдельное решение для каждого child call. Новые call IDs передаются opt-in tracing callback даже при выключенном sensitive span content и не входят в dataclass asdict. Оценка готовности в релизе принадлежит авторам, собственного интеграционного прогона нет.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
