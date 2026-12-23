# Gemini Decision 2: A frontier decision model

- [Первоисточник](https://deepmind.google/blog/gemini-decision-2-a-frontier-decision-model), 2026-12-15.
- Прочитан полный текст публикации. Разбор имеет статус `ai-draft`. Эксперименты не воспроизводились.

## Original-language synopsis

Gemini Decision 2 returns scores for multiple questions over a shared input. Google illustrates throughput with 2,330 decisions on a video in 9.7 seconds. A batch throughput demo does not predict the response time or calibration of an individual production decision.

## Мой вывод

Несколько фиксированных проверок над одним документом удобно считать вместе. Оценила бы калибровку каждого решения и задержку на длинных документах. В демонстрации подсчёта автомобилей цена ошибки совсем другая, чем у запроса на удаление данных.

## Опора в тексте

В сохранённом тексте см. блоки b00008-ff930395ec, b00020-bf22c78fec, b00022-52e37bf554, b00024-83724ef3f4, b00025-16ce58a4f2, b00030-02fc73686e, b00033-fe58a78d80, b00035-6e6b9c757b, b00047-2f75f6beda. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W52/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
