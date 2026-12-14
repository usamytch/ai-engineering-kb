# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

- [Первоисточник](https://openai.com/business/customer-stories/mozilla-firefox-security), 2026-12-11.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Mozilla combines agent-generated vulnerability hypotheses with deterministic reproducers, a second validity check and human patch review. The case study reports 146 bugs in a three-week run and describes feedback-driven refinement of the workflow. Broader annual productivity figures cover the entire security program.

## Мой вывод

Здесь полезнее процесс верификации, чем большое число найденных багов: воспроизводимый сбой, проверка, что агент сам его не внёс, затем анализ причины и независимое ревью патча. 146 находок не дают recall и не показывают цену поиска; фраза о низком false-positive rate не заменяет численный аудит. Рост примерно в восемь раз относится ко всей программе Mozilla за год, поэтому его нельзя приписать одной модели или трёхнедельному запуску.

## Опора в тексте

Блоки сохранённого текста: b00016-0d839fdf98, b00017-dbc4006d2b, b00020-521d9b72ab, b00021-2cdc954185, b00022-41075072a6, b00024-f17cb0375a, b00025-503477a7b5, b00029-929d7ebee4. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
