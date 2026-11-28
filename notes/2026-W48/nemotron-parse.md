# Building on Nemotron 3.5 Parse: Open Data, Fine-Tuning, and Faster Inference

- [Первоисточник](https://huggingface.co/blog/nvidia/building-on-nemotron-35-parse-open-data-fine-tunin), 2026-11-26.
- Прочитан полный текст. Статус: `ai-draft`; эксперименты не воспроизводились.

## Original-language synopsis

NVIDIA releases synthetic chart, table and multilingual OCR data plus an SFT/RLVR recipe. Matched development checkpoints show fewer repetitive and unfinished outputs; speculative decoding accelerates single-pass parsing with gains dependent on concurrency.

## Мой вывод

Полезно для качества входа в RAG: правильный ответ невозможен, если парсер перепутал строки таблицы или не закончил документ. В сопоставленном эксперименте число страниц с признаком зацикливания снизилось со 126 до 29, а достигших лимита вывода — со 185 до 35.

Ускорение DFlash2 меняется с 7,62× при одном запросе до 1,52× при concurrency 512. Эти числа относятся к single-pass на H200; повторный разбор областей добавляет работу. Для меня это кандидат на проверку на наших PDF, с отдельными метриками содержания, структуры и завершённости. Успех адаптации на стоматологических формах измерен на том же синтетическом генераторе и не доказывает перенос на реальные документы.

## Опора в тексте

Блоки локального снимка: `b00019-cb8c4e3b59`, `b00023-62357bd26c`, `b00029-7966abd6fa`, `b00030-1cefcd4e5c`, `b00039-6ed18db006`, `b00044-9a556ca03c`, `b00045-96e87da594`. Хеши сохранены в [реестре чтения](../../inbox/2026-W48/web-reading.json).
