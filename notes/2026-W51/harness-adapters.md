# Harness Adapters for All, Now!

- [Первоисточник](https://huggingface.co/blog/harness-adapters-for-all), 2026-12-07.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Harness-specific LoRA training can shorten tool trajectories, but its apparent accuracy benefit depends on deadlines, reasoning effort and infrastructure correctness. The report documents verifier failures, silent context caps, checkpoint overfitting and negative controls. Some gains disappear against a cheaper untuned reasoning setting.

## Мой вывод

Одна из самых полезных инженерных публикаций пачки. Pi-адаптер обгоняет base при часовом лимите, но при четырёх часах pass rate сближается; экономия tokens остаётся. У Qwen4 сравнение xhigh с xhigh выглядит выигрышным, однако base на high/low сравнивается или лучше. Поэтому сначала сравнивать качество–стоимость по effort и времени, затем обучать adapter. Отдельно проверять инфраструктурные потери и знаменатель: цифры 70,8%/56,2% — решение хотя бы в одной из трёх попыток, не средний pass@1; cwe-bench lift остаётся в шуме.

## Опора в тексте

Блоки сохранённого текста: b00005-69dea7b90c, b00014-b120d7d0f7, b00016-d53692aad6, b00024-cfbc918226, b00030-51b6577621, b00032-347f5e1af9, b00037-d23c8de8b6, b00048-e6dbd66d83, b00054-859503baa1, b00058-ce91780aef, b00060-7e30e91dec, b00066-daf22dd0d8, b00078-3748c95f50, b00079-7b30a31c5c, b00089-2598700e0e, b00090-5b93828c48, b00093-52679e66d2. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
