# Voice Code Bench joins the Open ASR Leaderboard

- [Первоисточник](https://huggingface.co/blog/voice-code-bench), 2026-12-02.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Voice Code Bench adds critical-entity recoverability to ASR evaluation using human-recorded English workplace clips. Systems with similar word error rates can differ materially on identifiers and commands. Entity Match uses a pinned open-weight judge to credit unambiguous recovery, rather than requiring identical transcript formatting.

## Мой вывод

Очень прикладное дополнение к WER: ошибка в одном флаге команды может стоить больше нескольких пропущенных служебных слов. В публикации Whisper и Parakeet имеют близкий WER, но расходятся на 8,5 п.п. Entity Match. Проверка всё же модельная, а не детерминированное сравнение строк; результат касается 300 английских записей и не измеряет конечный tool-call успех. Я бы добавила отдельную метрику сохранения сущностей в голосовой цепочке до аргументов инструмента.

## Опора в тексте

Блоки сохранённого текста: b00004-12ff04d3ee, b00005-059f717112, b00006-22048e22b0, b00007-ac9db58e94. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
