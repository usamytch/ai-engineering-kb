# langgraph-cli==0.5.1

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.1), 2026-12-11.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The CLI raises the in-memory API requirement and honors the selected agent server type for image and push destinations on data planes.

## Мой вывод

При выкладке важен фактический тип сервера в собранном образе: раньше флаг мог не учитываться в отдельных путях. Это исправление CLI и зависимости inmem, а не изменение алгоритма агента. Образы и deploy здесь не запускались.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
