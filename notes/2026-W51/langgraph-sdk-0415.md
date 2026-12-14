# langgraph-sdk==0.4.15

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/sdk%3D%3D0.4.15), 2026-12-10.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The SDK types gap stream events, documents stream_resumable, publishes integration progress on a named channel and removes Python 3.10 support.

## Мой вывод

Полезно различать восстановление подписки и восстановление выполнения. Gap event делает пропуск наблюдаемым, но сам по себе не восстанавливает потерянные данные или эффекты инструмента. Пакет требует проверки версии Python и обработки новых событий клиентом.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
