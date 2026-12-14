# Can Your Agent's Memory Find the Answer? Introducing recall-eval

- [Первоисточник](https://huggingface.co/blog/recall-eval), 2026-12-09.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Recall-eval scores whether a memory tool returns messages containing the answer in coding-agent and chat histories. Hybrid retrieval, surrounding exchange turns and separate candidate pools address failures that reranking alone cannot recover. The published funes comparison is tuned on this benchmark and measures retrieved evidence, not downstream task completion.

## Мой вывод

Полезный образец для оценки нашей памяти: сохранять message-level provenance и показывать размер ответа рядом с recall. Сильный reranker не вернёт gold, которого нет в candidate pool; короткое решение часто понятно только вместе с соседними turns. Но funes настроен на этом наборе, а добавление окружения меняет единицу retrieval и объём контекста. Проверять на отложенных диалогах при одинаковом бюджете; found@8 ещё не доказывает правильное применение памяти агентом.

## Опора в тексте

Блоки сохранённого текста: b00007-68e00bccce, b00024-cf19a36f29, b00039-a8c98865c6, b00049-31a09ad792, b00056-e8851d8a2d, b00060-eb7f851848, b00061-b15a4a4ef9, b00063-ac0c97babd. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
