# How to build and maintain an agentic evaluation

- [Первоисточник](https://huggingface.co/blog/agentic-evals), 2026-11-23.
- Прочитан полный текст. Статус: `ai-draft`; эксперименты не воспроизводились.

## Original-language synopsis

A worked Raman-spectrum example separates the capability claim, task, environment, agent harness and verifier. The authors test the grader against an oracle, no-op and an invalid shortcut, then inspect traces and repeated-run reliability.

## Мой вывод

Лучший практический материал недели о том, как строить собственный eval. На восьми задачах pass@3 получился 7/8, а успех во всех трёх попытках — только 1/8: для автономной работы это разные продукты. Проверка одного итогового отношения пропускала решение без требуемого fit; проверяющий код пришлось усилить.

Для наших экспериментов полезны три привычки: сначала ломать grader заведомо неправильными решениями, фиксировать окружение вместе с моделью и читать успешные трассы. Восемь синтетических development-задач не дают широкого рейтинга моделей; часть уже насыщена. Открытость инфраструктуры и возможность оспорить оценку нужны даже при закрытых тестовых примерах.

## Опора в тексте

Блоки локального снимка: `b00032-8e3e5f6d68`, `b00033-c7e3e383a4`, `b00038-632b9c3590`, `b00039-eb29c3fb80`, `b00058-c19f5a32cb`, `b00061-91c8a30dec`, `b00127-470074b972`. Хеши сохранены в [реестре чтения](../../inbox/2026-W48/web-reading.json).
