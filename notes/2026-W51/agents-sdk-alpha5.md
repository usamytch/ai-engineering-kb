# OpenAI Agents SDK v1.0.0-alpha.5

- [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5), 2026-12-07.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The preview adds opt-in inheritance of executor environment variables, typed outputs, handoffs, guardrails, steering and pending approval restoration.

## Мой вывод

inherit_env=all расширяет доступ команд к окружению executor; настройки Python-клиента не переносятся автоматически на отдельный executor. Это осознанное изменение границы доступа, которое нужно восстановить и при resume. Default core остаётся ограниченным, stdio MCP настраивается отдельно. Stable и alpha используют одно имя пакета, поэтому это отдельная линия совместимости, не автоматический upgrade stable.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
