# Harness Engineering Through Configuration: What VAKRA Taught CUGA

- [Первоисточник](https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra), 2026-12-01.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

CUGA improves a fixed open model through sequential function calls, configurable tool shortlisting and a controlled answer stage. Reported gains come from VAKRA, with policy checks on its hardest capability. Initial scores partly use estimates; the attribution of gains to individual changes is not an ablation, and final scores come from single runs.

## Мой вывод

Практическая мысль: заранее написанная цепочка API-вызовов ломается, когда следующий аргумент зависит от ещё не прочитанного результата. Отдельный shortlist и дисциплина наблюдения помогают, но доли вклада 45/30/20% здесь оценены авторами, не измерены независимыми выключениями компонентов. Итоговый multihop сравнивается с 27,9% reference, а ранний sample — с 25,1%; это разные основания. Проверять перенос нужно на другой задаче и с повторами, включая стоимость и ошибки shortlister.

## Опора в тексте

Блоки сохранённого текста: b00013-9113a5fbd2, b00018-ce8dbb142c, b00019-54f4b065eb, b00020-523e180776, b00030-bc833b41fb, b00036-cb2f6c203f, b00037-c2fc183a9e, b00038-c6615e34f1, b00042-04a2b46800. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
