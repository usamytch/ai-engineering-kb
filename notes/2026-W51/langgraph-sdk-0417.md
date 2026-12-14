# langgraph-sdk==0.4.17

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/sdk%3D%3D0.4.17), 2026-12-12.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The SDK deprecates client.threads.stream() and updates a dependency lock to remove orjson.

## Мой вывод

Небольшой релиз совместимости. Deprecation требует инвентаризации потребителей stream, но не означает, что доставленные события можно считать журналом exactly-once. Описание не содержит измерения производительности или надёжности.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
