# v1.40.0

- [Release notes](https://github.com/google/adk-python/releases/tag/v1.40.0), 2026-12-18.
- Прочитано полное описание релиза. Разбор имеет статус `ai-draft`. Установка и поведение SDK не проверялись.

## Original-language synopsis

ADK 1.40.0 changes session deserialization and the in-memory SQLite StaticPool configuration to avoid unintended concurrent rollbacks. It also forwards session IDs to LiteLLM and updates Gemini model checks.

## Мой вывод

Для проектов на ветке 1.x отдельно проверила бы параллельную запись двух сессий в SQLite в памяти и восстановление старых сериализованных сессий. Обе проверки легко потерять при обычном тесте одного диалога.

## Опора в тексте

Изменения перечислены в разделах Security Hardening, Features и Bug Fixes. Хеш описания — в [реестре чтения](../../inbox/2026-W52/web-reading.json).
