# langgraph-prebuilt==1.2.0

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/prebuilt%3D%3D1.2.0), 2026-12-18.
- Прочитано полное описание релиза. Разбор имеет статус `ai-draft`. Установка и поведение SDK не проверялись.

## Original-language synopsis

ToolNode now names the tool call in the configuration used to run a tool. The release also lists removal of Python 3.10 support.

## Мой вывод

Имя вызова в конфигурации ToolNode пригодится при разборе нескольких одновременных инструментов. Для повторов одного инструмента всё ещё нужен идентификатор конкретного вызова.

## Опора в тексте

Изменение ToolNode отмечено в #10192. Хеш описания — в [реестре чтения](../../inbox/2026-W52/web-reading.json).
