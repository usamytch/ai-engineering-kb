# EVA-Bench Goes Multilingual: What English Scores Don't Tell You

- [Первоисточник](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual), 2026-12-02.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

EVA localizes the same enterprise tasks across nine languages and adds language-aware judge instructions. It distinguishes per-language performance, paired changes from English, and success in every language. English model rankings do not reliably transfer. Simulated callers, English-derived scenarios, unequal trial counts and uncertain judge reliability constrain interpretation.

## Мой вывод

Хороший шаблон для голосовой Памяти: проверять точные идентификаторы, род говорящего и перенос сущностей между языком разговора и API. Важна совместная успешность во всех языках, а не только средний балл. Русского в наборе нет; готовые оценки на него не переносятся. Локализация должна менять согласованно пользовательский запрос, базу tools и expected outcome, а рубрику нужно проверять носителями. Разница числа повторов — три для английского и один для остальных — требует осторожности.

## Опора в тексте

Блоки сохранённого текста: b00012-18c2c8b0ab, b00014-2aa97d79ef, b00016-49d956a746, b00033-68c4801566, b00034-7d8bdbf4dc, b00039-cefc265e4a, b00048-852bac7e82, b00051-d9b6981266, b00052-cdbc2b67d6, b00053-8087c4f5de, b00054-3125f2339b, b00055-8862c3a77f, b00056-9cf77cc284. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
