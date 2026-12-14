# langgraph==1.3.3

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/1.3.3), 2026-12-12.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The patch stops asynchronous runs after a failed save, allows concurrent TranscriptChannel runs to finish, and projects only finalized AI messages. It deprecates v3 event streaming.

## Мой вывод

Самое важное — ошибка сохранения теперь останавливает async run: нельзя продолжать как будто состояние надёжно записано. Это не обещание атомарности уже выполненных tools. Для обновления стоит проверить отказ checkpoint storage, два одновременных run и подписчиков устаревающего stream.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
