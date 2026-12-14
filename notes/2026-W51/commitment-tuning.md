# Commitment tuning: Training reasoning models without annotated rationales

- [Первоисточник](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales), 2026-12-04.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Commitment tuning changes per-example gradient amplification between reward maximization and marginal answer likelihood. GARL learns from input-output pairs without annotated rationales. Intermediate commitment escapes cold start while resisting one tested label-corruption scheme; thresholds vary by model and task.

## Мой вывод

Интересен способ отделить слабый обучающий сигнал от нехватки reasoning traces. q=1 здесь соответствует marginal likelihood со скрытой траекторией, а не обычному SFT по готовой цепочке. Основные сравнения используют pass@16 и majority@16, поэтому их нельзя переносить на single-shot accuracy. Роботика и управление пока мотивация: эксперименты ограничены текстовым QA, большинство крупных конфигураций проверено одним запуском; устойчивость к случайной подмене ответов не означает устойчивости к произвольной ошибке reward.

## Опора в тексте

Блоки сохранённого текста: b00019-0810904616, b00020-ec28bbdae0, b00022-14d7af9150, b00033-4200905f4b, b00036-da33530f5c, b00042-cb3fc882cb, b00045-c95825b995, b00046-24d96048c6, b00052-9a165f9d80, b00054-3bb521601f. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
