# langgraph==1.3.4

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/1.3.4), 2026-12-16.
- Прочитано полное описание релиза. Разбор имеет статус `ai-draft`. Установка и поведение SDK не проверялись.

## Original-language synopsis

The release marks step_timeout on invoke() and stream() as deprecated. It does not list a removal date.

## Мой вывод

Нашла бы места, где тайм-аут шага передают прямо в invoke или stream. В регрессионной проверке нужно различать превышение времени одного шага и отмену всего графа.

## Опора в тексте

Предупреждение отмечено в #10205. Хеш описания — в [реестре чтения](../../inbox/2026-W52/web-reading.json).
