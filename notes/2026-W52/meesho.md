# How Meesho lets AI clear low-risk pull requests

- [Первоисточник](https://openai.com/business/customer-stories/meesho-code-review-codex), 2026-12-15.
- Прочитан полный текст публикации. Разбор имеет статус `ai-draft`. Эксперименты не воспроизводились.

## Original-language synopsis

Meesho uses a separate agent to trace proposed findings back to code and remove weak or repeated comments. One example catches a price-order test whose fixtures all have the same price. Automatic approval is limited to low-risk changes with resolved comments. The post does not report an overall detection rate.

## Мой вывод

У Meesho проверка сортировки проходила при любой перестановке, потому что цены совпадали. Взяла бы этот пример для ревью тестов памяти — подменить двух владельцев или поменять даты местами и убедиться, что тест падает.

## Опора в тексте

В сохранённом тексте см. блоки b00008-14598ac88c, b00009-4f7b0e945a, b00011-16d766a3c7, b00015-4d8c162bff, b00016-c1cffd11ff, b00019-2547951f63, b00020-75f8bf3be6, b00023-66a0abe66d. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W52/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
