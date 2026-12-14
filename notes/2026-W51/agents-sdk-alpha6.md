# OpenAI Agents SDK v1.0.0-alpha.6

- [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6), 2026-12-09.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The preview adds per-agent providers, local ChatGPT sign-in, optional server-managed history, selective handoff history and Classic text-history import. The default turn limit becomes unlimited. Blocking hooks, local settings and new snapshot fields require compatible workers on resume and rollback.

## Мой вывод

Самое существенное изменение — max_turns=None по умолчанию: handoff делит лимит, native child agents в него не входят. Это не drop-in обновление alpha.5. Handoff messages сокращает контекст получателя, но не удаляет audit history. PreToolUse по умолчанию продолжает работу при сбое hook; обязательная проверка требует явного block. Server history исключает ряд guardrails и локальных функций, а rollback может потерять новые settings. Classic import переносит только завершённый текстовый разговор, не произвольное состояние tools. Новые режимы нужно оценивать отдельными контрактами.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
