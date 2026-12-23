# langgraph==1.3.6

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/1.3.6), 2026-12-22.
- Прочитано полное описание релиза. Разбор имеет статус `ai-draft`. Установка и поведение SDK не проверялись.

## Original-language synopsis

LangGraph 1.3.6 lets each TranscriptChannel entry supply search text and preserves thread messages when changing to or from that channel.

## Мой вывод

Для уже начатой беседы проверила бы переход на TranscriptChannel и обратно. Должны сохраниться порядок, число реплик и результаты поиска по старым сообщениям.

## Опора в тексте

Сохранение сообщений описано в #10221, настройка текста для поиска — в #10282. Хеш описания — в [реестре чтения](../../inbox/2026-W52/web-reading.json).
