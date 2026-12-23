# langgraph-checkpoint==4.4.0

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/checkpoint%3D%3D4.4.0), 2026-12-14.
- Прочитано полное описание релиза. Разбор имеет статус `ai-draft`. Установка и поведение SDK не проверялись.

## Original-language synopsis

Version 4.4.0 adds transcript storage to the saver interface and lists TranscriptChannel. The checkpoint package drops Python 3.10 support.

## Мой вывод

При собственном хранилище я бы начала с восстановления переписки из контрольной точки и проверки дубликатов при повторной доставке. Нужно также учесть прекращение поддержки Python 3.10.

## Опора в тексте

Добавление TranscriptChannel отмечено в #10089, изменение поддержки Python — в #9983. Хеш описания — в [реестре чтения](../../inbox/2026-W52/web-reading.json).
