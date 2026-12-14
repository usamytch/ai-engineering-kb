# langgraph==1.3.2

- [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/1.3.2), 2026-12-10.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The release introduces TranscriptChannel, updates versions even on unchanged writes, makes subgraph drains resumable and changes JSON dependencies.

## Мой вывод

Содержательная часть — версии состояния и корректный resume subgraph. Сам факт отсутствия изменения payload не всегда означает отсутствие нового события. Перед переносом существующих checkpoint нужны сценарии повторного чтения и незавершённых drains; release notes не заменяют проверки сохранённых данных.

## Опора в тексте

Полное описание релиза; перечисленные изменения и ограничения. Связанные PR отдельно не аудировались. Хеш описания — в [реестре чтения](../../inbox/2026-W51/web-reading.json).
