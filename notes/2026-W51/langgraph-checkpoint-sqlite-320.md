# langgraph-checkpoint-sqlite==3.2.0

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/checkpointsqlite%3D%3D3.2.0), 2026-12-10.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

SQLite checkpoint storage replaces orjson with meteorjson and drops Python 3.10 support.

## Мой вывод

Важен совместный upgrade runtime и сериализации. Смена JSON-библиотеки сама по себе не доказывает ни несовместимость старых checkpoint, ни полную совместимость: нужны round-trip существующих значений и resume. Отдельной миграции данных в описании не заявлено.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
