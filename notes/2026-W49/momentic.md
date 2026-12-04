# Momentic builds software tests that adapt as products change

- [Первоисточник](https://openai.com/business/customer-stories/momentic), 2026-12-02.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

Momentic describes agents that plan tests, operate interfaces, categorize failures and adapt tests to intended product changes. Bug reports include reproduction evidence. A public benchmark comparison uses four open-source applications under a common brief and time limit; usage totals are operational scale metrics rather than correctness measurements.

## Мой вывод

Главный вопрос к self-healing тестам — кто устанавливает, что изменение ожидаемое. Автоматически починенный locator полезен; автоматически ослабленная проверка способна скрыть регрессию. Приведённые 4,6× найденных багов ограничены четырьмя приложениями и выбранными setups. Я бы разделяла изменение способа действия и изменение ожидаемого результата, сохраняла историю обеих правок и заново воспроизводила баг. Это описание продукта, не независимый аудит качества.

## Опора в тексте

Блоки сохранённого текста: b00023-d3525bda7b, b00028-5b53da7c8f, b00029-292f8509bd, b00030-f69b3da5dd, b00037-acc54088ee, b00038-f36d2fb26a, b00039-e66a33b79b, b00042-616988139e. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
