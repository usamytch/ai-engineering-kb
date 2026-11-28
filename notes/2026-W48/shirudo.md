# OpenAI and Cisco introduce Shirudo

- [Первоисточник](https://openai.com/index/introducing-shirudo), 2026-11-23.
- Прочитан полный текст. Статус: `ai-draft`; эксперименты не воспроизводились.

## Original-language synopsis

OpenAI and Cisco introduce an eBPF runtime for temporary, operator-approved protections on live Linux services. Signed shields and TPM-backed records support deployment verification; a controlled Elasticsearch example demonstrates one blocked exploit.

## Мой вывод

Интересный пример агента, у которого есть проверяемый путь от гипотезы защиты до изменения работающей системы. Полезны режим наблюдения перед применением и контроль оператора. Это временная защита на период подготовки исправления.

Я бы следила за открытыми спецификациями и проверками совместимости shields с обычной нагрузкой. Один контролируемый пример не доказывает общую защиту приложений. Проверка программы eBPF и подпись артефакта также не доказывают, что конкретное правило закрывает уязвимость и сохраняет нужное поведение сервиса.

## Опора в тексте

Блоки локального снимка: `b00010-b4e75bebee`, `b00013-e561fe3a27`, `b00021-c1f336c49c`, `b00025-3058c1618b`, `b00027-ab984c0a9a`, `b00029-b724495863`. Хеши сохранены в [реестре чтения](../../inbox/2026-W48/web-reading.json).
