"""مولّد تلقائياً — مكتبة libhoney لـ APL.

مكتبة libhoney للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libhoney، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBHONEY_FUNCS = {
    "ليبهوني_أضف": "libhoney.add",
    "ليبهوني_أضف_ديناميك_فيلد": "libhoney.add_dynamic_field",
    "ليبهوني_أضف_فيلد": "libhoney.add_field",
    "ليبهوني_أغلق": "libhoney.close",
    "ليبهوني_بويلدير_بويلدير": "libhoney.builder.Builder",
    "ليبهوني_بويلدير_بويلدير_أضف": "libhoney.builder.Builder.add",
    "ليبهوني_بويلدير_بويلدير_أضف_ديناميك_فيلد": "libhoney.builder.Builder.add_dynamic_field",
    "ليبهوني_بويلدير_بويلدير_أضف_فيلد": "libhoney.builder.Builder.add_field",
    "ليبهوني_بويلدير_بويلدير_جديد_يفينت": "libhoney.builder.Builder.new_event",
    "ليبهوني_بويلدير_بويلدير_سيند_نو": "libhoney.builder.Builder.send_now",
    "ليبهوني_بويلدير_بويلدير_كلون": "libhoney.builder.Builder.clone",
    "ليبهوني_ترانسميسيون_ترانسميسيون": "libhoney.transmission.Transmission",
    "ليبهوني_ترانسميسيون_ترانسميسيون_أغلق": "libhoney.transmission.Transmission.close",
    "ليبهوني_ترانسميسيون_ترانسميسيون_بدء": "libhoney.transmission.Transmission.start",
    "ليبهوني_ترانسميسيون_ترانسميسيون_جلب_ريسبونس_كويوي": "libhoney.transmission.Transmission.get_response_queue",
    "ليبهوني_ترانسميسيون_ترانسميسيون_سجل": "libhoney.transmission.Transmission.log",
    "ليبهوني_ترانسميسيون_ترانسميسيون_سيند": "libhoney.transmission.Transmission.send",
    "ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون": "libhoney.transmission.TornadoTransmission",
    "ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_أغلق": "libhoney.transmission.TornadoTransmission.close",
    "ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_استثناء": "libhoney.transmission.TornadoTransmissionException",
    "ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_بدء": "libhoney.transmission.TornadoTransmission.start",
    "ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_جلب_ريسبونس_كويوي": "libhoney.transmission.TornadoTransmission.get_response_queue",
    "ليبهوني_ترانسميسيون_تورنادو_ترانسميسيون_سيند": "libhoney.transmission.TornadoTransmission.send",
    "ليبهوني_ترانسميسيون_جمّع_يفينتس_حسب_ديستيناتيون": "libhoney.transmission.group_events_by_destination",
    "ليبهوني_ترانسميسيون_ديستيناتيون": "libhoney.transmission.destination",
    "ليبهوني_ترانسميسيون_ملف_ترانسميسيون": "libhoney.transmission.FileTransmission",
    "ليبهوني_ترانسميسيون_ملف_ترانسميسيون_أغلق": "libhoney.transmission.FileTransmission.close",
    "ليبهوني_ترانسميسيون_ملف_ترانسميسيون_بدء": "libhoney.transmission.FileTransmission.start",
    "ليبهوني_ترانسميسيون_ملف_ترانسميسيون_جلب_ريسبونس_كويوي": "libhoney.transmission.FileTransmission.get_response_queue",
    "ليبهوني_ترانسميسيون_ملف_ترانسميسيون_سيند": "libhoney.transmission.FileTransmission.send",
    "ليبهوني_ترانسميسيون_ملف_ترانسميسيون_فلوش": "libhoney.transmission.FileTransmission.flush",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_سيند": "libhoney.test_tornado.TestTornadoTransmissionSend",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_سيند_تيست_سيند": "libhoney.test_tornado.TestTornadoTransmissionSend.test_send",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_سيند_خطأ": "libhoney.test_tornado.TestTornadoTransmissionSendError",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_سيند_خطأ_تيست_سيند": "libhoney.test_tornado.TestTornadoTransmissionSendError.test_send",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_كويوي_وفيرفلو": "libhoney.test_tornado.TestTornadoTransmissionQueueOverflow",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_كويوي_وفيرفلو_تيست_سيند": "libhoney.test_tornado.TestTornadoTransmissionQueueOverflow.test_send",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_ينيت": "libhoney.test_tornado.TestTornadoTransmissionInit",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_ينيت_تيست_ارجس": "libhoney.test_tornado.TestTornadoTransmissionInit.test_args",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_ينيت_تيست_ديفاولتس": "libhoney.test_tornado.TestTornadoTransmissionInit.test_defaults",
    "ليبهوني_تيست_تورنادو_تيست_تورنادو_ترانسميسيون_ينيت_تيست_وسير_اجينت_اديتيون": "libhoney.test_tornado.TestTornadoTransmissionInit.test_user_agent_addition",
    "ليبهوني_تيست_كلينت_تيست_كلينت": "libhoney.test_client.TestClient",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تير_دون": "libhoney.test_client.TestClient.tearDown",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أضف": "libhoney.test_client.TestClient.test_add",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أضف_ديناميك_فيلد": "libhoney.test_client.TestClient.test_add_dynamic_field",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أضف_فيلد": "libhoney.test_client.TestClient.test_add_field",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أغلق": "libhoney.test_client.TestClient.test_close",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_أغلق_نوب_يف_نوت_ينيت": "libhoney.test_client.TestClient.test_close_noop_if_not_init",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_جديد_بويلدير": "libhoney.test_client.TestClient.test_new_builder",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_جديد_يفينت": "libhoney.test_client.TestClient.test_new_event",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_سيند": "libhoney.test_client.TestClient.test_send",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_سيند_جلوبال": "libhoney.test_client.TestClient.test_send_global",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_سيند_دروبيد_ريسبونس": "libhoney.test_client.TestClient.test_send_dropped_response",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_كسميت_وفيريد": "libhoney.test_client.TestClient.test_xmit_override",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_كلاسيك_كونفيجوراتيون_مفتاح": "libhoney.test_client.TestClient.test_is_classic_with_classic_configuration_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_كلاسيك_ينجيست_مفتاح": "libhoney.test_client.TestClient.test_is_classic_with_classic_ingest_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_كونفيجوراتيون_مفتاح": "libhoney.test_client.TestClient.test_is_classic_with_configuration_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_يمبتي_مفتاح": "libhoney.test_client.TestClient.test_is_classic_with_empty_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_هل_كلاسيك_ويث_ينجيست_مفتاح": "libhoney.test_client.TestClient.test_is_classic_with_ingest_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت": "libhoney.test_client.TestClient.test_init",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_تريتس_كلاسيك_ينجيست_مفتاح_اس_كلاسيك_مفتاح": "libhoney.test_client.TestClient.test_init_treats_classic_ingest_key_as_classic_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_تريتس_ينجيست_مفتاح_اس_نون_كلاسيك_مفتاح": "libhoney.test_client.TestClient.test_init_treats_ingest_key_as_non_classic_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_تريمس_داتاسيت_ويث_نون_كلاسيك_مفتاح": "libhoney.test_client.TestClient.test_init_trims_dataset_with_non_classic_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_دويس_نوت_تريم_داتاسيت_ويث_كلاسيك_مفتاح": "libhoney.test_client.TestClient.test_init_does_not_trim_dataset_with_classic_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_افتراضي_ابي_هوست": "libhoney.test_client.TestClient.test_init_sets_default_api_host",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_افتراضي_داتاسيت_ويث_نون_كلاسيك_مفتاح": "libhoney.test_client.TestClient.test_init_sets_default_dataset_with_non_classic_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_نو_افتراضي_داتاسيت_يف_كلاسيك_مفتاح": "libhoney.test_client.TestClient.test_init_sets_no_default_dataset_if_classic_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_نو_افتراضي_داتاسيت_يف_ميسينج_مفتاح": "libhoney.test_client.TestClient.test_init_sets_no_default_dataset_if_missing_key",
    "ليبهوني_تيست_كلينت_تيست_كلينت_تيست_ينيت_سيتس_نو_افتراضي_مفتاح_يف_ميسينج": "libhoney.test_client.TestClient.test_init_sets_no_default_key_if_missing",
    "ليبهوني_تيست_كلينت_تيست_كلينت_ضبط_وب": "libhoney.test_client.TestClient.setUp",
    "ليبهوني_تيست_كلينت_تيست_كلينت_فلوش": "libhoney.test_client.TestClientFlush",
    "ليبهوني_تيست_كلينت_تيست_كلينت_فلوش_تيست_فلوش": "libhoney.test_client.TestClientFlush.test_flush",
    "ليبهوني_تيست_كلينت_عينة_دين_فن": "libhoney.test_client.sample_dyn_fn",
    "ليبهوني_تيست_ليبهوني_تيست_بويلدير": "libhoney.test_libhoney.TestBuilder",
    "ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_أضف": "libhoney.test_libhoney.TestBuilder.test_add",
    "ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_أضف_ديناميك_فيلد": "libhoney.test_libhoney.TestBuilder.test_add_dynamic_field",
    "ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_أضف_فيلد": "libhoney.test_libhoney.TestBuilder.test_add_field",
    "ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_جديد_بويلدير": "libhoney.test_libhoney.TestBuilder.test_new_builder",
    "ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_جديد_يفينت": "libhoney.test_libhoney.TestBuilder.test_new_event",
    "ليبهوني_تيست_ليبهوني_تيست_بويلدير_تيست_كلون_بويلدير": "libhoney.test_libhoney.TestBuilder.test_clone_builder",
    "ليبهوني_تيست_ليبهوني_تيست_بويلدير_ضبط_وب": "libhoney.test_libhoney.TestBuilder.setUp",
    "ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب": "libhoney.test_libhoney.TestGlobalScope",
    "ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أضف": "libhoney.test_libhoney.TestGlobalScope.test_add",
    "ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أضف_ديناميك_فيلد": "libhoney.test_libhoney.TestGlobalScope.test_add_dynamic_field",
    "ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أضف_فيلد": "libhoney.test_libhoney.TestGlobalScope.test_add_field",
    "ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أغلق": "libhoney.test_libhoney.TestGlobalScope.test_close",
    "ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_أغلق_نوب_يف_نوت_ينيت": "libhoney.test_libhoney.TestGlobalScope.test_close_noop_if_not_init",
    "ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_تيست_ينيت": "libhoney.test_libhoney.TestGlobalScope.test_init",
    "ليبهوني_تيست_ليبهوني_تيست_جلوبال_سكوب_ضبط_وب": "libhoney.test_libhoney.TestGlobalScope.setUp",
    "ليبهوني_تيست_ليبهوني_تيست_فيلد_هولدير": "libhoney.test_libhoney.TestFieldHolder",
    "ليبهوني_تيست_ليبهوني_تيست_فيلد_هولدير_تيست_أضف_ديناميك_فيلد": "libhoney.test_libhoney.TestFieldHolder.test_add_dynamic_field",
    "ليبهوني_تيست_ليبهوني_تيست_فيلد_هولدير_تيست_أضف_فيلد": "libhoney.test_libhoney.TestFieldHolder.test_add_field",
    "ليبهوني_تيست_ليبهوني_تيست_فيلد_هولدير_ضبط_وب": "libhoney.test_libhoney.TestFieldHolder.setUp",
    "ليبهوني_تيست_ليبهوني_تيست_يفينت": "libhoney.test_libhoney.TestEvent",
    "ليبهوني_تيست_ليبهوني_تيست_يفينت_تيست_تيمير": "libhoney.test_libhoney.TestEvent.test_timer",
    "ليبهوني_تيست_ليبهوني_تيست_يفينت_تيست_سيند": "libhoney.test_libhoney.TestEvent.test_send",
    "ليبهوني_تيست_ليبهوني_تيست_يفينت_تيست_سيند_سامبلينج": "libhoney.test_libhoney.TestEvent.test_send_sampling",
    "ليبهوني_تيست_ليبهوني_تيست_يفينت_تيست_نص": "libhoney.test_libhoney.TestEvent.test_str",
    "ليبهوني_تيست_ليبهوني_تيست_يفينت_ضبط_وب": "libhoney.test_libhoney.TestEvent.setUp",
    "ليبهوني_تيست_ليبهوني_عينة_دين_فن": "libhoney.test_libhoney.sample_dyn_fn",
    "ليبهوني_تيست_ليبهوني_فاك_ترانسميتير": "libhoney.test_libhoney.FakeTransmitter",
    "ليبهوني_تيست_ليبهوني_فاك_ترانسميتير_أغلق": "libhoney.test_libhoney.FakeTransmitter.close",
    "ليبهوني_تيست_ليبهوني_فاك_ترانسميتير_بدء": "libhoney.test_libhoney.FakeTransmitter.start",
    "ليبهوني_تيست_ليبهوني_فاك_ترانسميتير_جلب_ريسبونس_كويوي": "libhoney.test_libhoney.FakeTransmitter.get_response_queue",
    "ليبهوني_جديد_يفينت": "libhoney.new_event",
    "ليبهوني_حالة_وارن_ونينيتياليزيد": "libhoney.state.warn_uninitialized",
    "ليبهوني_ريسبونسيس": "libhoney.responses",
    "ليبهوني_سيند_نو": "libhoney.send_now",
    "ليبهوني_فلوش": "libhoney.flush",
    "ليبهوني_فيلدس_فيلد_هولدير": "libhoney.fields.FieldHolder",
    "ليبهوني_فيلدس_فيلد_هولدير_أضف": "libhoney.fields.FieldHolder.add",
    "ليبهوني_فيلدس_فيلد_هولدير_أضف_ديناميك_فيلد": "libhoney.fields.FieldHolder.add_dynamic_field",
    "ليبهوني_فيلدس_فيلد_هولدير_أضف_فيلد": "libhoney.fields.FieldHolder.add_field",
    "ليبهوني_فيلدس_فيلد_هولدير_هل_يمبتي": "libhoney.fields.FieldHolder.is_empty",
    "ليبهوني_كلينت_كلينت": "libhoney.client.Client",
    "ليبهوني_كلينت_كلينت_أضف": "libhoney.client.Client.add",
    "ليبهوني_كلينت_كلينت_أضف_ديناميك_فيلد": "libhoney.client.Client.add_dynamic_field",
    "ليبهوني_كلينت_كلينت_أضف_فيلد": "libhoney.client.Client.add_field",
    "ليبهوني_كلينت_كلينت_أغلق": "libhoney.client.Client.close",
    "ليبهوني_كلينت_كلينت_جديد_بويلدير": "libhoney.client.Client.new_builder",
    "ليبهوني_كلينت_كلينت_جديد_يفينت": "libhoney.client.Client.new_event",
    "ليبهوني_كلينت_كلينت_ريسبونسيس": "libhoney.client.Client.responses",
    "ليبهوني_كلينت_كلينت_سجل": "libhoney.client.Client.log",
    "ليبهوني_كلينت_كلينت_سيند": "libhoney.client.Client.send",
    "ليبهوني_كلينت_كلينت_سيند_دروبيد_ريسبونس": "libhoney.client.Client.send_dropped_response",
    "ليبهوني_كلينت_كلينت_سيند_نو": "libhoney.client.Client.send_now",
    "ليبهوني_كلينت_كلينت_فلوش": "libhoney.client.Client.flush",
    "ليبهوني_كلينت_هل_كلاسيك_مفتاح": "libhoney.client.IsClassicKey",
    "ليبهوني_يرورس_سيند_خطأ": "libhoney.errors.SendError",
    "ليبهوني_يفينت_يفينت": "libhoney.event.Event",
    "ليبهوني_يفينت_يفينت_أضف": "libhoney.event.Event.add",
    "ليبهوني_يفينت_يفينت_أضف_فيلد": "libhoney.event.Event.add_field",
    "ليبهوني_يفينت_يفينت_أضف_ميتاداتا": "libhoney.event.Event.add_metadata",
    "ليبهوني_يفينت_يفينت_تيمير": "libhoney.event.Event.timer",
    "ليبهوني_يفينت_يفينت_سيند": "libhoney.event.Event.send",
    "ليبهوني_يفينت_يفينت_سيند_بريسامبليد": "libhoney.event.Event.send_presampled",
    "ليبهوني_يفينت_يفينت_فيلدس": "libhoney.event.Event.fields",
    "ليبهوني_ينتيرنال_جسون_افتراضي_هاندلير": "libhoney.internal.json_default_handler",
    "ليبهوني_ينيت": "libhoney.init",
}

LIBHONEY_CONSTS = {
    "ليبهوني_ترانسميسيون_فيرسيون": "libhoney.transmission.VERSION",
    "ليبهوني_حالة_وارنيد_ونينيتياليزيد": "libhoney.state.WARNED_UNINITIALIZED",
    "ليبهوني_فيرسيون_فيرسيون": "libhoney.version.VERSION",
}

IMPORT_MODULES = ['libhoney', 'libhoney.builder', 'libhoney.client', 'libhoney.errors', 'libhoney.event', 'libhoney.fields', 'libhoney.internal', 'libhoney.state', 'libhoney.test_client', 'libhoney.test_libhoney', 'libhoney.test_tornado', 'libhoney.transmission', 'libhoney.version']
IMPORT_CHECK = r"(?<![\w.])(?:libhoney)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBHONEY_HELP = [
    "# libhoney - مكتبة libhoney للغة APL",
]

_LIBHONEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libhoney_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBHONEY_CONSTS:
        return LIBHONEY_CONSTS[word]
    if word in LIBHONEY_FUNCS:
        return LIBHONEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBHONEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBHONEY_TOKEN.sub(_libhoney_replace, text)
