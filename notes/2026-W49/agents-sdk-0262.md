# v0.26.2

- [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2), 2026-12-01.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The stable patch preserves explicit per-call tool decisions when approval defaults change. Saved runs use schema 1.26; older readers reject it, so rollback needs compatible workers. Handoff input guardrails are opt-in and must remain enabled on resume. The release also changes official Chat Completions token-limit handling.

## Мой вывод

Самое важное исправление недели: изменение default approval не должно оживлять уже отклонённый вызов. Совместимый публичный API не означает двустороннюю совместимость новых checkpoints: сначала обновляются readers, при rollback оставляются совместимые workers. Проверка destination input происходит после source tools и callbacks, поэтому не отменяет их эффектов. Оценка GREEN LIGHT в описании принадлежит авторам релиза; собственного интеграционного прогона здесь нет.

## Опора в тексте

Special thanks; Bug Fixes; Release readiness review: Saved runs and rollback, Handoff input guardrails, Chat Completions. Хеш описания — в [реестре чтения](../../inbox/2026-W49/web-reading.json).
