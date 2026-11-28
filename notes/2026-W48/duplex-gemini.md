# How Google Duplex evolved to also call businesses for you in Gemini

- [Первоисточник](https://research.google/blog/how-google-duplex-evolved-to-also-call-businesses-for-you-in-gemini), 2026-11-20.
- Прочитан полный текст. Статус: `ai-draft`; эксперименты не воспроизводились.

## Original-language synopsis

Google describes Duplex's transition from narrow recurrent models through hybrid pipelines to Gemini-based task descriptions. Real telephony still requires acoustic and cadence handling, pragmatic grounding and business-side controls.

## Мой вывод

Хорошая архитектурная история голосового агента: свободное описание задачи заменяет отдельные модели для вертикалей, но не отменяет обработку шума, очередности реплик и косвенных отказов. Важен дизайн для обоих участников звонка — раскрытие автоматизации, возможность отказаться и повторное использование уже полученных сведений.

Для наших задач интересны память о предыдущих контактах и проверка того, кому принадлежит реплика. Публикация описывает работающий продукт со слов производителя; численного сравнительного eval надёжности новой архитектуры здесь нет. Её стоит читать рядом с μ-Bench, который задаёт более явные критерии совместного успеха и границ пользователей.

## Опора в тексте

Блоки локального снимка: `b00018-2f22dcf61d`, `b00021-71e97b6072`, `b00023-a6776fdf79`, `b00024-c355b66133`, `b00027-981c7b7a79`, `b00028-598bcedf19`, `b00031-bd22f80600`, `b00032-33ed8d6cdf`, `b00034-b4ae1254e1`. Хеши сохранены в [реестре чтения](../../inbox/2026-W48/web-reading.json).
