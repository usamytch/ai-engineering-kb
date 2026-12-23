# How we built Intelligent UI in ChatGPT

- [Первоисточник](https://openai.com/index/how-we-built-intelligent-ui), 2026-12-18.
- Прочитан полный текст публикации. Разбор имеет статус `ai-draft`. Эксперименты не воспроизводились.

## Original-language synopsis

The article describes server-side compilation of generated UI, sandboxed execution and native rendering across clients. The runtime keeps state as more output arrives. The authors report a substantial early CPU regression and later optimizations, without a full latency distribution.

## Мой вывод

При потоковой выдаче интерфейса я бы отдельно замеряла время до первой интерактивной кнопки и сохранность введённых данных после следующего фрагмента. Средняя загрузка сервера скроет оба сбоя.

## Опора в тексте

В сохранённом тексте см. блоки b00010-d16cc4a45e, b00011-b8094741d9, b00067-f747e8d532, b00073-5887f5a999, b00151-3e12ca14c4, b00166-24017690e5, b00173-2ea26c9a20, b00180-70c45bc0f7. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W52/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
