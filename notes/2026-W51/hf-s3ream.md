# Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets

- [Первоисточник](https://huggingface.co/blog/hf-s3ream), 2026-12-11.
- Прочитан полный текст публикации. Статус: `ai-draft`; эксперименты не воспроизведены.

## Original-language synopsis

hf-s3ream plans an S3 listing once, distributes ranges across cloud jobs and adjusts concurrency to measured storage throughput. Restarts can skip destination objects of matching size. The reported petabyte transfer demonstrates throughput on one workload, while small-object registration and shared-storage variation remain bottlenecks. Verification compares names and sizes, not content checksums. Jobs pricing excludes source transfer, requests and destination storage.

## Мой вывод

Полезна инженерная часть: ограничивать параллелизм по фактической пропускной способности и учитывать число файлов, а не только байты. Но это не резервная копия S3 со всей семантикой: версии, metadata и tags не переносятся, удаления не синхронизируются. Однократный listing и сравнение размера не защищают от перезаписи источника тем же размером; для изменяемой базы нужны отдельные snapshot и контроль содержимого. Цена меньше доллара за TiB относится к Jobs, а egress может стать основной статьёй расходов. Общий HF token у copier имеет лишние права; однопроцессный режим уменьшает необходимый доступ.

## Опора в тексте

Блоки сохранённого текста: b00009-10738524f4, b00017-7bc222b482, b00025-e6b629f931, b00048-ef81611c11, b00050-f19a3e847b, b00062-a925c962c5, b00069-7b88a881e9, b00076-db3362583d, b00079-fce55c8be0, b00082-6578849b37, b00088-415890eb07, b00089-a994d6f68c, b00090-bf77ff33fe, b00093-990f2669a9, b00096-9caf2e3ee6, b00098-5bdb8c1a1a. Хеши источника и извлечённого документа — в [реестре чтения](../../inbox/2026-W51/web-reading.json). Связанные отчёты, код, видео и графические приложения отдельно не проверялись.
