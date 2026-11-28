# OpenAI Agents SDK 0.26.0

- [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v0.26.0), 2026-11-24.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The stable release tightens Docker storage privileges and local-image approval,
preserves redacted handoff history and stops queued tools after an input
guardrail rejection. It also changes Realtime tracing requirements and MCP
metadata precedence.

## Мой вывод

Релиз важен для пользователей существующего SDK: несмотря на minor-номер,
описание прямо перечисляет изменения совместимости для Docker storage,
пользовательского tracing и локальных изображений. Для хранилища предлагается
монтаж на хосте с явным разрешением пути и новым manifest сессии.

Наиболее полезное различие — остановить ещё не начатые tools и проверить ввод
до запуска любого инструмента. Для второго нужен последовательный guardrail;
отклонение ввода после старта не отменяет уже совершённые эффекты.

Я бы проверила перед обновлением свои сценарии handoff, сохранённую историю,
приоритет MCP metadata и границы доступа к файлам. Релизные записи подтверждают
заявленные изменения, но не доказывают корректность конкретного приложения.
Версии 1.0 alpha относятся к другой линии и требуют отдельной оценки миграции.

## Опора в тексте

Разделы Key Changes и Highlights. Хеш описания — в
[реестре чтения](../../inbox/2026-W48/web-reading.json).
