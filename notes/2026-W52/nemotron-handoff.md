# Fine-Tuning NVIDIA Nemotron 3.5 Decision for Model Handoff in Agents

- [Первоисточник](https://huggingface.co/blog/nvidia/nemotron-decide-handoff), 2026-12-17.
- Прочитан полный текст публикации. Разбор имеет статус `ai-draft`. Эксперименты не воспроизводились.

## Original-language synopsis

NVIDIA trains a classifier for a single handoff using labels from completed trajectories and only the prefix at inference. On DeepSWE 1.1 at threshold 0.9, actor API spend fell 39.0% while solve rate fell from 69.03% to 66.08%. The classifier score is not a calibrated probability of eventual success.

## Мой вывод

На DeepSWE экономия 39% на вызовах исполнителей сопровождалась снижением доли решений с 69,03% до 66,08%. Порог передачи выбирала бы по стоимости успешно завершённой задачи, включая работу маршрутизатора и повторные попытки.

## Опора в тексте

В сохранённом тексте см. блоки b00004-ecd71aa5c1, b00005-a8f6a92eb2, b00007-adfcaea23a, b00016-29dc15eae7, b00019-20433fdcdd, b00021-4e96a8f80b, b00025-fb79f5600c, b00031-6d5353ed63, b00034-f0d416c72c, b00036-6fb7657811, b00039-3ddf2a6587. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W52/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
