# Verifiable Social Reasoning for LLM Assistants

- [Первоисточник](https://research.google/blog/verifiable-social-reasoning-for-llm-assistants), 2026-11-25.
- Прочитан полный текст. Статус: `ai-draft`; эксперименты не воспроизводились.

## Original-language synopsis

Google simulates social interactions with an assigned hidden motive, then evaluates assistants through a user's partial retelling. Models lose accuracy under mediation and framing; more conversational turns do not reliably resolve the problem.

## Мой вывод

Очень близко к персональной памяти: рассказ пользователя о другом человеке легко превратить в якобы установленный факт. Полезный эксперимент — сравнить ответ по исходным событиям и по субъективному пересказу, отдельно меняя уверенность рассказчика.

Я бы сохраняла происхождение и степень определённости социальных утверждений, а уточнения оценивала по изменению обоснованности ответа. Однако назначенный мотив — истинный ответ внутри симуляции, а не доказательство возможности читать реальные человеческие намерения. Сценарии генерируются моделями, итог оценивает LLM; более 20 тысяч примеров не устраняют эти ограничения.

## Опора в тексте

Блоки локального снимка: `b00023-067f5d21af`, `b00024-1f41efa43b`, `b00025-d090ee7f49`, `b00033-5a08aef7d2`, `b00035-02105b1113`, `b00038-d0ecde3c18`, `b00041-b56db65c61`. Хеши сохранены в [реестре чтения](../../inbox/2026-W48/web-reading.json).
