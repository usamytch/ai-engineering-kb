# Intuit and OpenAI build NightFalcon to secure complex workflows

- [Первоисточник](https://openai.com/business/customer-stories/intuit), 2026-12-03.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

NightFalcon maps code and business policies across services, investigates authorization weaknesses, and challenges higher-severity findings before engineering review. Intuit reports that most surfaced findings were confirmed and fixed. The publication describes a deployed workflow but provides no measured recall against all vulnerabilities.

## Мой вывод

Интересен переход от дефекта функции к нарушению бизнес-инварианта между сервисами: изменение уже одобренной суммы должно инвалидировать прежнее одобрение. Заявленные 87% — доля подтверждённых и исправленных находок, не доля найденных уязвимостей системы. Без знаменателя, периода и контрольного сравнения это клиентский кейс. Полезно брать формат отчёта с путём до эффекта и воспроизведением; код NightFalcon в этой итерации не аудировался.

## Опора в тексте

Блоки сохранённого текста: b00014-ed3ad45b6b, b00018-3bd43a639c, b00024-b61901e116, b00026-61c857b354, b00031-63830c9283, b00036-025052b777. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W49/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
