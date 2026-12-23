# Granite Switch 4.1.2: Augmenting Frontier Models with Granite Switch

- [Первоисточник](https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2), 2026-12-17.
- Прочитан полный текст публикации. Разбор имеет статус `ai-draft`. Эксперименты не воспроизводились.

## Original-language synopsis

The authors train Granite Switch Decision adapters to rank alternatives and estimate probabilities. In an AskIBM comparison on 1,000 unseen turns the composed 8B model agreed with Claude on 85% of routes. Reported median routing latency fell from 8.5 to 3.65 seconds. This is an agreement test, not a task-success measure.

## Мой вывод

В AskIBM небольшая модель совпала с Claude в 85% решений о маршруте. Нужна ручная разбивка расхождений по цене ошибки. Совпадение с учителем не гарантирует, что пользователь попал к нужному обработчику.

## Опора в тексте

В сохранённом тексте см. блоки b00003-0526ae3962, b00007-cb3c97c616, b00008-fdaba89a1e, b00012-f5e635b723, b00017-37020636b4, b00019-b714f609cc, b00021-b7927c8cd3, b00022-9538b1a79b. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W52/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
