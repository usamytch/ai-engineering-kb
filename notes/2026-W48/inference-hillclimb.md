# Hill-climbing Inkling 2 Mini inference on one RTX PRO 6000

- [Первоисточник](https://huggingface.co/blog/inkling-2-mini-inference-hillclimb), 2026-11-25.
- Прочитан полный текст. Статус: `ai-draft`; эксперименты не воспроизводились.

## Original-language synopsis

An agent optimizes Inkling 2 Mini serving on one RTX PRO 6000 using candidate runs bracketed by controls. Engine changes and speculative decoding improve throughput; logs retain regressions, warmup problems and compatibility failures.

## Мой вывод

Здесь ценнее метод измерения, чем победивший набор флагов: control → candidate → control, журнал неудач, прогрев и фиксация образа. Авторские замеры дают 136 → 190,6 токена/с для одного пользователя и примерно 570 → 716 суммарно для восьми.

Я бы повторила именно экспериментальную дисциплину. Один GPU, шесть prompts и короткие ответы не покрывают production-нагрузку. Шесть совпадений greedy-вывода и несколько needle-проб — ограниченные проверки, а не гарантия всех режимов. Указанный потолок пропускной способности является расчётной моделью; выбранный предел контекста около 262K также нельзя путать с заявленным миллионным окном модели.

## Опора в тексте

Блоки локального снимка: `b00009-9586514409`, `b00012-2cdb60a781`, `b00020-fd5337ff04`, `b00026-e0a085f6da`, `b00027-4adc019d3d`, `b00039-15025e7569`, `b00043-50a91ff77e`. Хеши сохранены в [реестре чтения](../../inbox/2026-W48/web-reading.json).
