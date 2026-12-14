# How much water and electricity does AI use?

- [Первоисточник](https://openai.com/index/how-much-water-and-electricity-does-ai-use), 2026-12-09.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

OpenAI estimates July resource consumption from sampled ChatGPT and Codex inference requests, including their multi-step work and serving overhead. Median electricity is 0.33 Wh, versus a 2.9 Wh mean and 2.7 Wh at the ninetieth percentile: a heavy tail makes the mean exceed that percentile. Direct cooling water and electricity-generation water have different boundaries. Independent medians must not be added. Training, API traffic and embodied infrastructure are excluded from headline numbers.

## Мой вывод

Для оценки стоимости длинных агентов важнее распределение запросов и среднее, чем эффектная медиана: редкие многочасовые задания меняют общий расход. Данные покрывают чуть больше четверти inference capacity за один месяц; косвенная вода и выбросы — только США. Это не полный экологический след компании и не оценка влияния конкретного дата-центра на местное водоснабжение. Пример амортизации pretraining отдельно показывает, почему inference-only нельзя называть полной стоимостью. Прочитана публикация с оговорками; связанный технический отчёт и исходные измерения отдельно не проверялись.

## Опора в тексте

Блоки сохранённого текста: b00013-9bc2b2d411, b00017-3955500b93, b00018-dbf4e776ff, b00020-ba9e8c2a3b, b00022-c8709609d6, b00024-d1832bfb1d, b00027-c8046b68ad, b00029-04dca8baf1, b00034-a1ab511c4d, b00036-ea7a7a9cba, b00047-2e2bf7247e, b00072-3e068916cb, b00074-527a17c9bf, b00078-ceceacad82, b00080-3b7cd0898b, b00082-7e04f27147, b00086-685d043ed9. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
