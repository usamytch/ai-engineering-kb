# Embedding-free topic discovery in Google Shopping

- [Первоисточник](https://research.google/blog/embedding-free-topic-discovery-in-google-shopping), 2026-12-22.
- Прочитан полный текст публикации. Разбор имеет статус `ai-draft`. Эксперименты не воспроизводились.

## Original-language synopsis

Google Shopping builds a taxonomy by aggregating keywords, perturbing and thresholding the counts, then using an LLM to organize the remaining terms. Smaller classifiers assign queries to the taxonomy. The post describes production use but does not show a matched comparison against embedding clustering at the same privacy budget.

## Мой вывод

Словарь тем можно строить отдельно от массовой классификации. Проверила бы на сезонных покупках, сколько редких намерений исчезает при отсечении частот и как меняется ошибка распределения при одинаковом бюджете приватности.

## Опора в тексте

В сохранённом тексте см. блоки b00011-497cc89d04, b00012-ba6e5b576d, b00013-3850f90922, b00024-bc77a51393, b00027-20cc571c20, b00028-865277dd78, b00029-c463bb5bef, b00043-8bc390df39, b00055-f18d228d04, b00056-3e57994e33. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W52/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
