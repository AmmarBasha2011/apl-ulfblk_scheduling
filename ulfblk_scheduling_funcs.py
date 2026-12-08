"""مولّد تلقائياً — مكتبة ulfblk_scheduling لـ APL.

مكتبة ulfblk_scheduling للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ulfblk_scheduling، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ULFBLK_SCHEDULING_FUNCS = {
    "ولفبلك_ستشيدولينج_إعداد_سيتينجس_ستشيدولينج_سيتينجس": "ulfblk_scheduling.config.settings.SchedulingSettings",
    "ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_إنشاء": "ulfblk_scheduling.schemas.appointment.AppointmentCreate",
    "ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_حدّث": "ulfblk_scheduling.schemas.appointment.AppointmentUpdate",
    "ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس": "ulfblk_scheduling.schemas.appointment.AppointmentStatus",
    "ولفبلك_ستشيدولينج_ستشيماس_سلوت_سلوت": "ulfblk_scheduling.schemas.slot.Slot",
    "ولفبلك_ستشيدولينج_ستشيماس_سلوت_وقت_مدى": "ulfblk_scheduling.schemas.slot.TimeRange",
    "ولفبلك_ستشيدولينج_سيرفيسيس_ستشيدولير_إنشاء_ابوينتمينت": "ulfblk_scheduling.services.scheduler.create_appointment",
    "ولفبلك_ستشيدولينج_سيرفيسيس_ستشيدولير_كانسيل_ابوينتمينت": "ulfblk_scheduling.services.scheduler.cancel_appointment",
    "ولفبلك_ستشيدولينج_سيرفيسيس_ستشيدولير_كونفيرم_ابوينتمينت": "ulfblk_scheduling.services.scheduler.confirm_appointment",
    "ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_ابوينتمينت_ليك": "ulfblk_scheduling.services.slot_generator.AppointmentLike",
    "ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_افيلابيليتي_ليك": "ulfblk_scheduling.services.slot_generator.AvailabilityLike",
    "ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_بلوكيد_سلوت_ليك": "ulfblk_scheduling.services.slot_generator.BlockedSlotLike",
    "ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_جينيرات_سلوتس": "ulfblk_scheduling.services.slot_generator.generate_slots",
    "ولفبلك_ستشيدولينج_سيرفيسيس_كونفليكت_تشيكير_تشيك_كونفليكتس": "ulfblk_scheduling.services.conflict_checker.check_conflicts",
    "ولفبلك_ستشيدولينج_سيرفيسيس_كونفليكت_تشيكير_هل_ويثين_ادفانك_ليميتس": "ulfblk_scheduling.services.conflict_checker.is_within_advance_limits",
    "ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين": "ulfblk_scheduling.models.appointment.AppointmentMixin",
    "ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين_كانسيل": "ulfblk_scheduling.models.appointment.AppointmentMixin.cancel",
    "ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين_كومبليت": "ulfblk_scheduling.models.appointment.AppointmentMixin.complete",
    "ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين_كونفيرم": "ulfblk_scheduling.models.appointment.AppointmentMixin.confirm",
    "ولفبلك_ستشيدولينج_موديلس_ابوينتمينت_ابوينتمينت_ميكسين_مارك_نو_شو": "ulfblk_scheduling.models.appointment.AppointmentMixin.mark_no_show",
    "ولفبلك_ستشيدولينج_موديلس_افيلابيليتي_افيلابيليتي_ميكسين": "ulfblk_scheduling.models.availability.AvailabilityMixin",
    "ولفبلك_ستشيدولينج_موديلس_بلوكيد_سلوت_بلوكيد_سلوت_ميكسين": "ulfblk_scheduling.models.blocked_slot.BlockedSlotMixin",
    "ولفبلك_ستشيدولينج_يكسيبتيونس_ستشيدولينج_خطأ": "ulfblk_scheduling.exceptions.SchedulingError",
    "ولفبلك_ستشيدولينج_يكسيبتيونس_سلوت_ونافيلابل_خطأ": "ulfblk_scheduling.exceptions.SlotUnavailableError",
    "ولفبلك_ستشيدولينج_يكسيبتيونس_كونفليكت_خطأ": "ulfblk_scheduling.exceptions.ConflictError",
}

ULFBLK_SCHEDULING_CONSTS = {
    "ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_NO_SHOW": "ulfblk_scheduling.schemas.appointment.AppointmentStatus.NO_SHOW",
    "ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_بيندينج": "ulfblk_scheduling.schemas.appointment.AppointmentStatus.PENDING",
    "ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_كانسيليد": "ulfblk_scheduling.schemas.appointment.AppointmentStatus.CANCELLED",
    "ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_كومبليتيد": "ulfblk_scheduling.schemas.appointment.AppointmentStatus.COMPLETED",
    "ولفبلك_ستشيدولينج_ستشيماس_ابوينتمينت_ابوينتمينت_ستاتوس_كونفيرميد": "ulfblk_scheduling.schemas.appointment.AppointmentStatus.CONFIRMED",
    "ولفبلك_ستشيدولينج_سيرفيسيس_سلوت_جينيراتور_TYPE_تشيكينج": "ulfblk_scheduling.services.slot_generator.TYPE_CHECKING",
}

IMPORT_MODULES = ['ulfblk_scheduling', 'ulfblk_scheduling.config.settings', 'ulfblk_scheduling.exceptions', 'ulfblk_scheduling.models.appointment', 'ulfblk_scheduling.models.availability', 'ulfblk_scheduling.models.blocked_slot', 'ulfblk_scheduling.schemas.appointment', 'ulfblk_scheduling.schemas.slot', 'ulfblk_scheduling.services.conflict_checker', 'ulfblk_scheduling.services.scheduler', 'ulfblk_scheduling.services.slot_generator']
IMPORT_CHECK = r"(?<![\w.])(?:ulfblk_scheduling)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ULFBLK_SCHEDULING_HELP = [
    "# ulfblk_scheduling - مكتبة ulfblk_scheduling للغة APL",
]

_ULFBLK_SCHEDULING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ulfblk_scheduling_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ULFBLK_SCHEDULING_CONSTS:
        return ULFBLK_SCHEDULING_CONSTS[word]
    if word in ULFBLK_SCHEDULING_FUNCS:
        return ULFBLK_SCHEDULING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ULFBLK_SCHEDULING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ULFBLK_SCHEDULING_TOKEN.sub(_ulfblk_scheduling_replace, text)
