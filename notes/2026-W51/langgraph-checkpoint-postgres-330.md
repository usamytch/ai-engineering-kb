# langgraph-checkpoint-postgres==3.3.0

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/checkpointpostgres%3D%3D3.3.0), 2026-12-10.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

Postgres checkpoint storage replaces orjson with meteorjson and drops Python 3.10 support.

## Мой вывод

Релиз стоит учитывать вместе с обновлением core/SDK. Проверять нужно чтение уже сохранённого состояния и новые записи обоими наборами workers, если возможен rolling upgrade. В описании нет доказательства изменения транзакционной модели хранения.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
