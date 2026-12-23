# SmolSwarm: learning to collaborate through self-distillation

- [Первоисточник](https://huggingface.co/blog/smolswarm), 2026-12-17.
- Прочитан полный текст публикации. Разбор имеет статус `ai-draft`. Эксперименты не воспроизводились.

## Original-language synopsis

SmolSwarm trains on successful collaborations with loss restricted to each agent’s own messages. On AoPS Bench the authors report 76.0% for four tuned agents versus 74.6% for sixteen base agents, with far fewer output tokens. The evaluation is confined to competition mathematics.

## Мой вывод

Самый переносимый приём SmolSwarm — показывать сообщения коллег в контексте, а ошибку обучения считать только на собственных ответах агента. Для проверки переноса на поиск я бы сохранила общий бюджет команды и меняла число участников.

## Опора в тексте

В сохранённом тексте см. блоки b00006-2a1eb81c4d, b00008-946b1d4f67, b00009-d349654746, b00010-857b65ff59, b00071-0e37ba86c7, b00079-808d93e77b, b00083-e8cde38a6b, b00088-79056447ee, b00089-c5cab94479. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W52/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
