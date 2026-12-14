# Accurate, robust transcription for real-world audio

- [Первоисточник](https://deepmind.google/blog/accurate-robust-transcription-for-real-world-audio), 2026-12-10.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Google introduces separate streaming and batch transcription models, reporting improvements in WER, entity recognition and noisy telephony. Batch input length, speaker separation and custom vocabulary have different limits. Published aggregate accuracy does not establish reliability on a specific voice-agent workflow.

## Мой вывод

Для голосового агента проверять сохранение сущностей и коды отдельно от WER, плюс задержку и поведение на коротких репликах. Восемь часов аудио и восемь speakers — разные обещания: diarization заявлена для записей короче 15 минут. 88/93 поддерживаемых языка также не равны 25 языкам приведённой оценки FLEURS. Custom vocabulary нужно тестировать и на отсутствующих терминах, чтобы biasing не дорисовывал желаемые сущности. Это разбор анонса, без собственного аудиобенчмарка.

## Опора в тексте

Блоки сохранённого текста: b00029-cb12afcd24, b00030-af3229b371, b00033-fcdebee6bc, b00034-87944613dd, b00036-791c16ce62, b00041-992815c81f, b00044-0c3b0e06e7, b00047-8f4cc6e12c. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
