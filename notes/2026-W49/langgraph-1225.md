# langgraph==1.2.25

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/1.2.25), 2026-12-01.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

LangGraph assigns message IDs before persisting add_messages and StateGraph input writes, and fixes live tool-event streaming when tools is the only requested stream mode. It also exposes tools in the public StreamMode type.

## Мой вывод

Небольшой, но содержательный runtime-релиз: идентичность сообщения должна появляться до сохранения, чтобы дальнейшие операции ссылались на устойчивую запись. Исправление streaming относится к наблюдаемости событий; оно не доказывает изменения семантики отмены или exactly-once выполнения tools. Это прочитанные release notes без установки SDK и проверки checkpoint-переходов.

## Опора в тексте

Changes since 1.2.24. Хеш описания — в [реестре чтения](../../inbox/2026-W49/web-reading.json).
