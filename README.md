Last updated: 2026-12-08

# مكتبة ulfblk_scheduling للغة APL

مكتبة ulfblk_scheduling للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ulfblk_scheduling`.

## التثبيت

```
عمار مكتبة تحميل ulfblk_scheduling
```

أو من داخل مشروعك:

```apl
استورد ulfblk_scheduling
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ulfblk_scheduling`، فلازم تكون متسطبة:

```
pip install ulfblk-scheduling
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 25، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ولفبلك_ستشيدولينج_إعداد_سيتينجس_ستشيدولينج_سيتينجس` | `ulfblk_scheduling.config.settings.SchedulingSettings` | دالة |
| `ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_إنشاء` | `ulfblk_scheduling.schemas.appointment.AppointmentCreate` | دالة |
| `ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_حدّث` | `ulfblk_scheduling.schemas.appointment.AppointmentUpdate` | دالة |
| `ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس` | `ulfblk_scheduling.schemas.appointment.AppointmentStatus` | دالة |
| `ولفبلك_ستشيدولينج_ستشيماس_سلوت_سلوت` | `ulfblk_scheduling.schemas.slot.Slot` | دالة |
| `ولفبلك_ستشيدولينج_ستشيماس_سلوت_وقت_مدى` | `ulfblk_scheduling.schemas.slot.TimeRange` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_ستشيدولير_إنشاء_ابوينتمينت` | `ulfblk_scheduling.services.scheduler.create_appointment` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_ستشيدولير_كانسيل_ابوينتمينت` | `ulfblk_scheduling.services.scheduler.cancel_appointment` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_ستشيدولير_كونفيرم_ابوينتمينت` | `ulfblk_scheduling.services.scheduler.confirm_appointment` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_ابوينتمينت_ليك` | `ulfblk_scheduling.services.slot_generator.AppointmentLike` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_افيلابيليتي_ليك` | `ulfblk_scheduling.services.slot_generator.AvailabilityLike` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_بلوكيد_سلوت_ليك` | `ulfblk_scheduling.services.slot_generator.BlockedSlotLike` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_جينيرات_سلوتس` | `ulfblk_scheduling.services.slot_generator.generate_slots` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_كونفليكت_تشيكير_تشيك_كونفليكتس` | `ulfblk_scheduling.services.conflict_checker.check_conflicts` | دالة |
| `ولفبلك_ستشيدولينج_سيرفيسيس_كونفليكت_تشيكير_هل_ويثين_ادفانك_ليميتس` | `ulfblk_scheduling.services.conflict_checker.is_within_advance_limits` | دالة |
| `ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين` | `ulfblk_scheduling.models.appointment.AppointmentMixin` | دالة |
| `ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين_كانسيل` | `ulfblk_scheduling.models.appointment.AppointmentMixin.cancel` | دالة |
| `ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين_كومبليت` | `ulfblk_scheduling.models.appointment.AppointmentMixin.complete` | دالة |
| `ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين_كونفيرم` | `ulfblk_scheduling.models.appointment.AppointmentMixin.confirm` | دالة |
| `ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين_مارك_نو_شو` | `ulfblk_scheduling.models.appointment.AppointmentMixin.mark_no_show` | دالة |
| `ولفبلك_ستشيدولينج_موديلس_افيلابيليتي_افيلابيليتي_ميكسين` | `ulfblk_scheduling.models.availability.AvailabilityMixin` | دالة |
| `ولفبلك_ستشيدولينج_موديلس_بلوكيد_سلوت_بلوكيد_سلوت_ميكسين` | `ulfblk_scheduling.models.blocked_slot.BlockedSlotMixin` | دالة |
| `ولفبلك_ستشيدولينج_يكسيبتيونس_ستشيدولينج_خطأ` | `ulfblk_scheduling.exceptions.SchedulingError` | دالة |
| `ولفبلك_ستشيدولينج_يكسيبتيونس_سلوت_ونافيلابل_خطأ` | `ulfblk_scheduling.exceptions.SlotUnavailableError` | دالة |
| `ولفبلك_ستشيدولينج_يكسيبتيونس_كونفليكت_خطأ` | `ulfblk_scheduling.exceptions.ConflictError` | دالة |
| `ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_NO_SHOW` | `ulfblk_scheduling.schemas.appointment.AppointmentStatus.NO_SHOW` | ثابت |
| `ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_بيندينج` | `ulfblk_scheduling.schemas.appointment.AppointmentStatus.PENDING` | ثابت |
| `ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_كانسيليد` | `ulfblk_scheduling.schemas.appointment.AppointmentStatus.CANCELLED` | ثابت |
| `ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_كومبليتيد` | `ulfblk_scheduling.schemas.appointment.AppointmentStatus.COMPLETED` | ثابت |
| `ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_كونفيرميد` | `ulfblk_scheduling.schemas.appointment.AppointmentStatus.CONFIRMED` | ثابت |
| `ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_TYPE_تشيكينج` | `ulfblk_scheduling.services.slot_generator.TYPE_CHECKING` | ثابت |
