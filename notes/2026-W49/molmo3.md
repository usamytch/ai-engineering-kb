# Molmo 3: Bringing 3D understanding and grounding to an open vision-language model

- [Первоисточник](https://huggingface.co/blog/allenai/molmo3), 2026-12-03.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Molmo 3 adds native pointing, segmentation and geometric prediction to open multimodal models. Training mixes geometric verification, human annotations and two-dimensional examples whose unavailable geometry is masked out of the loss. Improvements are strongest on geometry and spatially demanding tasks; specialist segmentation and some long-video results retain advantages or show regressions.

## Мой вывод

Интересен способ готовить проверяемое обучение: геометрические ответы вычисляются из сцены, а отсутствующая 3D-разметка не подменяется выдуманной истиной. У модели есть отказ от grounding, но качество отказа зависит от задачи: SAM 3 остаётся сильнее на SACo/Gold. Роботические результаты здесь преимущественно из симуляторов, не доказательство надёжности физического робота. Взяла бы подход к разметке и отдельную оценку отсутствующего объекта; общий тезис о превосходстве над закрытыми моделями слишком широк.

## Опора в тексте

Блоки сохранённого текста: b00012-b97aafddc1, b00015-2ea0a2ca02, b00020-f5cb08238a, b00024-8c97afd31f, b00030-ab296476fc, b00032-013b700238, b00040-ca583af719, b00048-4799a497b3, b00051-cef3097dc2, b00052-cb57d8aa34, b00054-6b699eb996. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
