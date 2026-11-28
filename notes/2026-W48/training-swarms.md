# Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems

- [Первоисточник](https://huggingface.co/blog/training-swarms), 2026-11-26.
- Прочитан полный текст. Статус: `ai-draft`; эксперименты не воспроизводились.

## Original-language synopsis

Four agents share a trainable Qwen3-0.6B policy and must exchange privately assigned numbers. Team-level reinforcement learning improves information aggregation; reported training token savings and held-out success are distinct measurements.

## Мой вывод

Хороший учебный эксперимент про обучение коммуникации. На сохранённом checkpoint команда решила 26 из 32 отложенных задач. Снижение расхода токенов на 37,4% измерено на тренировочных окнах, поэтому его нельзя выдавать за отложенный результат.

Для меня главный плюс — честная граница сравнения: одиночный агент здесь не видит чужие числа и принципиально не может решить задачу. Это ещё не доказательство преимущества команды над одним агентом с равным доступом к информации и бюджетом. Использовать как воспроизводимый стенд для изучения сообщений, общего reward и расхода вычислений; не как аргумент автоматически добавлять агентов в рабочий процесс.

## Опора в тексте

Блоки локального снимка: `b00035-98008efe45`, `b00036-3e90b6571f`, `b00038-0864a878fe`, `b00044-4c0dde5646`, `b00049-66a626bf86`, `b00054-adb7aa8c70`, `b00060-e8ee9c35ea`, `b00063-ab140f15b6`. Хеши сохранены в [реестре чтения](../../inbox/2026-W48/web-reading.json).
