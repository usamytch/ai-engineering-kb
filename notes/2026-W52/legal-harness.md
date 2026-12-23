# A Better Harness Can Unlock Smaller Models

- [Первоисточник](https://huggingface.co/blog/adaptionlabs/a-better-harness-can-unlock-smaller-models), 2026-12-17.
- Прочитан полный текст публикации. Разбор имеет статус `ai-draft`. Эксперименты не воспроизводились.

## Original-language synopsis

Adaption reports that changes to tool errors, file reads, compaction and deliverable checks raised criterion pass rate from 67.10% to 85.92% for Qwen3.6-27B on 140 held-out Harvey LAB tasks. Post-training then raised it to 88.03%. Token comparisons use a smaller subset.

## Мой вывод

На 140 отложенных юридических задачах доля выполненных критериев выросла с 67,10% до 85,92% без смены весов. Сначала проверила бы ошибки чтения файлов, потерю состояния и наличие готового результата. Такая метрика не равна доле полностью решённых задач.

## Опора в тексте

В сохранённом тексте см. блоки b00004-3d67187b75, b00008-c344fdb934, b00011-b56f6addd4, b00014-63069b01ee, b00015-d20f87dba9, b00021-e7bbb860b0, b00024-479c279072, b00025-f648d5a5a2. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W52/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
