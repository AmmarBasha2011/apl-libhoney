# مكتبة libhoney للغة APL

مكتبة libhoney للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libhoney`.

## التثبيت

```
عمار مكتبة تحميل libhoney
```

أو من داخل مشروعك:

```apl
استورد libhoney
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libhoney`، فلازم تكون متسطبة:

```
pip install libhoney
```

## الكلمات اللي بتضيفها

**142 عنصراً عربياً** (الدوال: 139، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبهوني_أضف` | `libhoney.add` | دالة |
| `ليبهوني_أضف_ديناميك_فيلد` | `libhoney.add_dynamic_field` | دالة |
| `ليبهوني_أضف_فيلد` | `libhoney.add_field` | دالة |
| `ليبهوني_أغلق` | `libhoney.close` | دالة |
| `ليبهوني_بويلدير_بويلدير` | `libhoney.builder.Builder` | دالة |
| `ليبهوني_بويلدير_بويلدير_أضف` | `libhoney.builder.Builder.add` | دالة |
| `ليبهوني_بويلدير_بويلدير_أضف_ديناميك_فيلد` | `libhoney.builder.Builder.add_dynamic_field` | دالة |
| `ليبهوني_بويلدير_بويلدير_أضف_فيلد` | `libhoney.builder.Builder.add_field` | دالة |
| `ليبهوني_بويلدير_بويلدير_جديد_يفينت` | `libhoney.builder.Builder.new_event` | دالة |
| `ليبهوني_بويلدير_بويلدير_سيند_نو` | `libhoney.builder.Builder.send_now` | دالة |
| `ليبهوني_بويلدير_بويلدير_كلون` | `libhoney.builder.Builder.clone` | دالة |
| `ليبهوني_ترانسميسيون_ترانسميسيون` | `libhoney.transmission.Transmission` | دالة |
| `ليبهوني_ترانسميسيون_ترانسميسيون_أغلق` | `libhoney.transmission.Transmission.close` | دالة |
| `ليبهوني_ترانسميسيون_ترانسميسيون_بدء` | `libhoney.transmission.Transmission.start` | دالة |
| `ليبهوني_ترانسميسيون_ترانسميسيون_جلب_ريسبونس_كويوي` | `libhoney.transmission.Transmission.get_response_queue` | دالة |
| `ليبهوني_ترانسميسيون_ترانسميسيون_سجل` | `libhoney.transmission.Transmission.log` | دالة |
| `ليبهوني_ترانسميسيون_ترانسميسيون_سيند` | `libhoney.transmission.Transmission.send` | دالة |
| `ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون` | `libhoney.transmission.TornadoTransmission` | دالة |
| `ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_أغلق` | `libhoney.transmission.TornadoTransmission.close` | دالة |
| `ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_استثناء` | `libhoney.transmission.TornadoTransmissionException` | دالة |
| `ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_بدء` | `libhoney.transmission.TornadoTransmission.start` | دالة |
| `ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_جلب_ريسبونس_كويوي` | `libhoney.transmission.TornadoTransmission.get_response_queue` | دالة |
| `ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_سيند` | `libhoney.transmission.TornadoTransmission.send` | دالة |
| `ليبهوني_ترانسميسيون_جمّع_يفينتس_حسب_ديستيناتيون` | `libhoney.transmission.group_events_by_destination` | دالة |
| `ليبهوني_ترانسميسيون_ديستيناتيون` | `libhoney.transmission.destination` | دالة |
| `ليبهوني_ترانسميسيون_ملف_ترانسميسيون` | `libhoney.transmission.FileTransmission` | دالة |
| `ليبهوني_ترانسميسيون_ملف_ترانسميسيون_أغلق` | `libhoney.transmission.FileTransmission.close` | دالة |
| `ليبهوني_ترانسميسيون_ملف_ترانسميسيون_بدء` | `libhoney.transmission.FileTransmission.start` | دالة |
| `ليبهوني_ترانسميسيون_ملف_ترانسميسيون_جلب_ريسبونس_كويوي` | `libhoney.transmission.FileTransmission.get_response_queue` | دالة |
| `ليبهوني_ترانسميسيون_ملف_ترانسميسيون_سيند` | `libhoney.transmission.FileTransmission.send` | دالة |
| `ليبهوني_ترانسميسيون_ملف_ترانسميسيون_فلوش` | `libhoney.transmission.FileTransmission.flush` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_سيند` | `libhoney.test_tornado.TestTornadoTransmissionSend` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_سيند_تيست_سيند` | `libhoney.test_tornado.TestTornadoTransmissionSend.test_send` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_سيند_خطأ` | `libhoney.test_tornado.TestTornadoTransmissionSendError` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_سيند_خطأ_تيست_سيند` | `libhoney.test_tornado.TestTornadoTransmissionSendError.test_send` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_كويوي_وفيرفلو` | `libhoney.test_tornado.TestTornadoTransmissionQueueOverflow` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_كويوي_وفيرفلو_تيست_سيند` | `libhoney.test_tornado.TestTornadoTransmissionQueueOverflow.test_send` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_ينيت` | `libhoney.test_tornado.TestTornadoTransmissionInit` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_ينيت_تيست_ارجس` | `libhoney.test_tornado.TestTornadoTransmissionInit.test_args` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_ينيت_تيست_ديفاولتس` | `libhoney.test_tornado.TestTornadoTransmissionInit.test_defaults` | دالة |
| `ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_ينيت_تيست_وسير_اجينت_اديتيون` | `libhoney.test_tornado.TestTornadoTransmissionInit.test_user_agent_addition` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت` | `libhoney.test_client.TestClient` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تير_دون` | `libhoney.test_client.TestClient.tearDown` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أضف` | `libhoney.test_client.TestClient.test_add` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أضف_ديناميك_فيلد` | `libhoney.test_client.TestClient.test_add_dynamic_field` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أضف_فيلد` | `libhoney.test_client.TestClient.test_add_field` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أغلق` | `libhoney.test_client.TestClient.test_close` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أغلق_نوب_يف_نوت_ينيت` | `libhoney.test_client.TestClient.test_close_noop_if_not_init` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_جديد_بويلدير` | `libhoney.test_client.TestClient.test_new_builder` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_جديد_يفينت` | `libhoney.test_client.TestClient.test_new_event` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_سيند` | `libhoney.test_client.TestClient.test_send` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_سيند_جلوبال` | `libhoney.test_client.TestClient.test_send_global` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_سيند_دروبيد_ريسبونس` | `libhoney.test_client.TestClient.test_send_dropped_response` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_كسميت_وفيريد` | `libhoney.test_client.TestClient.test_xmit_override` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_كلاسيك_كونفيجوراتيون_مفتاح` | `libhoney.test_client.TestClient.test_is_classic_with_classic_configuration_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_كلاسيك_ينجيست_مفتاح` | `libhoney.test_client.TestClient.test_is_classic_with_classic_ingest_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_كونفيجوراتيون_مفتاح` | `libhoney.test_client.TestClient.test_is_classic_with_configuration_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_يمبتي_مفتاح` | `libhoney.test_client.TestClient.test_is_classic_with_empty_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_ينجيست_مفتاح` | `libhoney.test_client.TestClient.test_is_classic_with_ingest_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت` | `libhoney.test_client.TestClient.test_init` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_تريتس_كلاسيك_ينجيست_مفتاح_اس_كلاسيك_مفتاح` | `libhoney.test_client.TestClient.test_init_treats_classic_ingest_key_as_classic_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_تريتس_ينجيست_مفتاح_اس_نون_كلاسيك_مفتاح` | `libhoney.test_client.TestClient.test_init_treats_ingest_key_as_non_classic_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_تريمس_داتاسيت_ويث_نون_كلاسيك_مفتاح` | `libhoney.test_client.TestClient.test_init_trims_dataset_with_non_classic_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_دويس_نوت_تريم_داتاسيت_ويث_كلاسيك_مفتاح` | `libhoney.test_client.TestClient.test_init_does_not_trim_dataset_with_classic_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_افتراضي_ابي_هوست` | `libhoney.test_client.TestClient.test_init_sets_default_api_host` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_افتراضي_داتاسيت_ويث_نون_كلاسيك_مفتاح` | `libhoney.test_client.TestClient.test_init_sets_default_dataset_with_non_classic_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_نو_افتراضي_داتاسيت_يف_كلاسيك_مفتاح` | `libhoney.test_client.TestClient.test_init_sets_no_default_dataset_if_classic_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_نو_افتراضي_داتاسيت_يف_ميسينج_مفتاح` | `libhoney.test_client.TestClient.test_init_sets_no_default_dataset_if_missing_key` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_نو_افتراضي_مفتاح_يف_ميسينج` | `libhoney.test_client.TestClient.test_init_sets_no_default_key_if_missing` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_ضبط_وب` | `libhoney.test_client.TestClient.setUp` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_فلوش` | `libhoney.test_client.TestClientFlush` | دالة |
| `ليبهوني_تيست_كلينت_تيست_كلينت_فلوش_تيست_فلوش` | `libhoney.test_client.TestClientFlush.test_flush` | دالة |
| `ليبهوني_تيست_كلينت_عينة_دين_فن` | `libhoney.test_client.sample_dyn_fn` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_بويلدير` | `libhoney.test_libhoney.TestBuilder` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_أضف` | `libhoney.test_libhoney.TestBuilder.test_add` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_أضف_ديناميك_فيلد` | `libhoney.test_libhoney.TestBuilder.test_add_dynamic_field` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_أضف_فيلد` | `libhoney.test_libhoney.TestBuilder.test_add_field` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_جديد_بويلدير` | `libhoney.test_libhoney.TestBuilder.test_new_builder` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_جديد_يفينت` | `libhoney.test_libhoney.TestBuilder.test_new_event` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_كلون_بويلدير` | `libhoney.test_libhoney.TestBuilder.test_clone_builder` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_بويلدير_ضبط_وب` | `libhoney.test_libhoney.TestBuilder.setUp` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب` | `libhoney.test_libhoney.TestGlobalScope` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أضف` | `libhoney.test_libhoney.TestGlobalScope.test_add` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أضف_ديناميك_فيلد` | `libhoney.test_libhoney.TestGlobalScope.test_add_dynamic_field` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أضف_فيلد` | `libhoney.test_libhoney.TestGlobalScope.test_add_field` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أغلق` | `libhoney.test_libhoney.TestGlobalScope.test_close` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أغلق_نوب_يف_نوت_ينيت` | `libhoney.test_libhoney.TestGlobalScope.test_close_noop_if_not_init` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_ينيت` | `libhoney.test_libhoney.TestGlobalScope.test_init` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_ضبط_وب` | `libhoney.test_libhoney.TestGlobalScope.setUp` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_فيلد_هولدير` | `libhoney.test_libhoney.TestFieldHolder` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_فيلد_هولدير_تيست_أضف_ديناميك_فيلد` | `libhoney.test_libhoney.TestFieldHolder.test_add_dynamic_field` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_فيلد_هولدير_تيست_أضف_فيلد` | `libhoney.test_libhoney.TestFieldHolder.test_add_field` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_فيلد_هولدير_ضبط_وب` | `libhoney.test_libhoney.TestFieldHolder.setUp` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_يفينت` | `libhoney.test_libhoney.TestEvent` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_يفينت_تيست_تيمير` | `libhoney.test_libhoney.TestEvent.test_timer` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_يفينت_تيست_سيند` | `libhoney.test_libhoney.TestEvent.test_send` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_يفينت_تيست_سيند_سامبلينج` | `libhoney.test_libhoney.TestEvent.test_send_sampling` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_يفينت_تيست_نص` | `libhoney.test_libhoney.TestEvent.test_str` | دالة |
| `ليبهوني_تيست_ليبهوني_تيست_يفينت_ضبط_وب` | `libhoney.test_libhoney.TestEvent.setUp` | دالة |
| `ليبهوني_تيست_ليبهوني_عينة_دين_فن` | `libhoney.test_libhoney.sample_dyn_fn` | دالة |
| `ليبهوني_تيست_ليبهوني_فاك_ترانسميتير` | `libhoney.test_libhoney.FakeTransmitter` | دالة |
| `ليبهوني_تيست_ليبهوني_فاك_ترانسميتير_أغلق` | `libhoney.test_libhoney.FakeTransmitter.close` | دالة |
| `ليبهوني_تيست_ليبهوني_فاك_ترانسميتير_بدء` | `libhoney.test_libhoney.FakeTransmitter.start` | دالة |
| `ليبهوني_تيست_ليبهوني_فاك_ترانسميتير_جلب_ريسبونس_كويوي` | `libhoney.test_libhoney.FakeTransmitter.get_response_queue` | دالة |
| `ليبهوني_جديد_يفينت` | `libhoney.new_event` | دالة |
| `ليبهوني_حالة_وارن_ونينيتياليزيد` | `libhoney.state.warn_uninitialized` | دالة |
| `ليبهوني_ريسبونسيس` | `libhoney.responses` | دالة |
| `ليبهوني_سيند_نو` | `libhoney.send_now` | دالة |
| `ليبهوني_فلوش` | `libhoney.flush` | دالة |
| `ليبهوني_فيلدس_فيلد_هولدير` | `libhoney.fields.FieldHolder` | دالة |
| `ليبهوني_فيلدس_فيلد_هولدير_أضف` | `libhoney.fields.FieldHolder.add` | دالة |
| `ليبهوني_فيلدس_فيلد_هولدير_أضف_ديناميك_فيلد` | `libhoney.fields.FieldHolder.add_dynamic_field` | دالة |
| `ليبهوني_فيلدس_فيلد_هولدير_أضف_فيلد` | `libhoney.fields.FieldHolder.add_field` | دالة |
| `ليبهوني_فيلدس_فيلد_هولدير_هل_يمبتي` | `libhoney.fields.FieldHolder.is_empty` | دالة |
| `ليبهوني_كلينت_كلينت` | `libhoney.client.Client` | دالة |
| `ليبهوني_كلينت_كلينت_أضف` | `libhoney.client.Client.add` | دالة |
| `ليبهوني_كلينت_كلينت_أضف_ديناميك_فيلد` | `libhoney.client.Client.add_dynamic_field` | دالة |
| `ليبهوني_كلينت_كلينت_أضف_فيلد` | `libhoney.client.Client.add_field` | دالة |
| `ليبهوني_كلينت_كلينت_أغلق` | `libhoney.client.Client.close` | دالة |
| `ليبهوني_كلينت_كلينت_جديد_بويلدير` | `libhoney.client.Client.new_builder` | دالة |
| `ليبهوني_كلينت_كلينت_جديد_يفينت` | `libhoney.client.Client.new_event` | دالة |
| `ليبهوني_كلينت_كلينت_ريسبونسيس` | `libhoney.client.Client.responses` | دالة |
| `ليبهوني_كلينت_كلينت_سجل` | `libhoney.client.Client.log` | دالة |
| `ليبهوني_كلينت_كلينت_سيند` | `libhoney.client.Client.send` | دالة |
| `ليبهوني_كلينت_كلينت_سيند_دروبيد_ريسبونس` | `libhoney.client.Client.send_dropped_response` | دالة |
| `ليبهوني_كلينت_كلينت_سيند_نو` | `libhoney.client.Client.send_now` | دالة |
| `ليبهوني_كلينت_كلينت_فلوش` | `libhoney.client.Client.flush` | دالة |
| `ليبهوني_كلينت_هل_كلاسيك_مفتاح` | `libhoney.client.IsClassicKey` | دالة |
| `ليبهوني_يرورس_سيند_خطأ` | `libhoney.errors.SendError` | دالة |
| `ليبهوني_يفينت_يفينت` | `libhoney.event.Event` | دالة |
| `ليبهوني_يفينت_يفينت_أضف` | `libhoney.event.Event.add` | دالة |
| `ليبهوني_يفينت_يفينت_أضف_فيلد` | `libhoney.event.Event.add_field` | دالة |
| `ليبهوني_يفينت_يفينت_أضف_ميتاداتا` | `libhoney.event.Event.add_metadata` | دالة |
| `ليبهوني_يفينت_يفينت_تيمير` | `libhoney.event.Event.timer` | دالة |
| `ليبهوني_يفينت_يفينت_سيند` | `libhoney.event.Event.send` | دالة |
| `ليبهوني_يفينت_يفينت_سيند_بريسامبليد` | `libhoney.event.Event.send_presampled` | دالة |
| `ليبهوني_يفينت_يفينت_فيلدس` | `libhoney.event.Event.fields` | دالة |
| `ليبهوني_ينتيرنال_جسون_افتراضي_هاندلير` | `libhoney.internal.json_default_handler` | دالة |
| `ليبهوني_ينيت` | `libhoney.init` | دالة |
| `ليبهوني_ترانسميسيون_فيرسيون` | `libhoney.transmission.VERSION` | ثابت |
| `ليبهوني_حالة_وارنيد_ونينيتياليزيد` | `libhoney.state.WARNED_UNINITIALIZED` | ثابت |
| `ليبهوني_فيرسيون_فيرسيون` | `libhoney.version.VERSION` | ثابت |
