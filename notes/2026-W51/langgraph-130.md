# langgraph==1.3.0

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0), 2026-12-08.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

LangGraph derives missing message IDs from the run ID, optimizes message streaming, forwards cancellation through v3 streams and drops Python 3.10.

## Мой вывод

Устойчивые IDs и отсутствие лишнего worker у sync stream важнее косметического номера версии. Forward cancel — доставка сигнала, не доказательство отмены всех побочных эффектов. Для сравнения производительности нужны одни и те же длинные сессии и режимы streaming; цифр в описании нет.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
