# Agents That Wake Up: How CUGA Listens, Acts and Reports Back

- [Первоисточник](https://huggingface.co/blog/ibm-research/cuga-agents-that-wake-up), 2026-12-09.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

CUGA separates event handling, deterministic polling and channel routing from the model loop. The demo combines read-only GitHub tools with scheduled and event-driven reports. The current unit of automation is one trigger and one agent turn; durable multi-step work is described as future development.

## Мой вывод

Полезна граница ответственности: runtime проверяет событие, хранит dedup-state и выбирает адрес доставки; модель формулирует ответ. Отсутствие LLM-вызова при пустом poll экономит ресурсы. Однако пример с токеном одного человека не доказывает enterprise-изоляцию, а обещание «не выполнить шаг дважды» относится к будущей многошаговой системе. Для применения отдельно проверить retry, потерю доставки, срок жизни credentials и идемпотентность внешних эффектов.

## Опора в тексте

Блоки сохранённого текста: b00018-e781c3bc4c, b00026-cd25640c0d, b00027-2af5be8d87, b00030-6da92bf2b5, b00034-332d1ab3b5, b00036-5ca56a736d, b00052-feaa5b835c, b00053-1625fbe7f2. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
