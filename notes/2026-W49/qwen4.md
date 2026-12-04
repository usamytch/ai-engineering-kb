# Welcome Qwen 4: Cutting-edge intelligence on-device

- [Первоисточник](https://huggingface.co/blog/qwen4), 2026-12-04.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Qwen4 combines a recurrent DeltaNet path, sparse token attention and a large n-gram embedding table. Active parameters are a compute measure, not the complete weight footprint. The post supplies inference and adapter-training recipes. Its small cyber experiment improves at an intermediate checkpoint and then regresses despite rising training reward.

## Мой вывод

Для локального запуска важнее полный объём весов и размещение PLE, чем число активных параметров в названии: вместе с таблицей это около 56B. Особенно полезен маленький отрицательный результат обучения: на тех же 12 held-out задачах base проходит 4, checkpoint-50 — 6, checkpoint-100 — 3. Это повод сохранять независимую оценку и ранние checkpoints, а не доказательство общего улучшения безопасности. Ускорение MTP измерено на конкретном M5 с Q4; на наше железо его переносить нельзя.

## Опора в тексте

Блоки сохранённого текста: b00004-dc85524bed, b00013-240a0bd9f7, b00014-febaf94cee, b00043-fa67669157, b00047-1403ae04d3, b00067-dac9121258. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
