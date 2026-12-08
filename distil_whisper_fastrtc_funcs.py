"""مولّد تلقائياً — مكتبة distil_whisper_fastrtc لـ APL.

مكتبة distil_whisper_fastrtc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية distil_whisper_fastrtc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISTIL_WHISPER_FASTRTC_FUNCS = {
    "ديستيل_وهيسبير_فاسترتك_موديل_STT_موديل": "distil_whisper_fastrtc.model.STTModel",
    "ديستيل_وهيسبير_فاسترتك_موديل_STT_موديل_ست": "distil_whisper_fastrtc.model.STTModel.stt",
    "ديستيل_وهيسبير_فاسترتك_موديل_ديستيل_وهيسبير_STT": "distil_whisper_fastrtc.model.DistilWhisperSTT",
    "ديستيل_وهيسبير_فاسترتك_موديل_ديستيل_وهيسبير_STT_ست": "distil_whisper_fastrtc.model.DistilWhisperSTT.stt",
    "ديستيل_وهيسبير_فاسترتك_وتيلس_حمّل_اوديو": "distil_whisper_fastrtc.utils.load_audio",
    "ديستيل_وهيسبير_فاسترتك_وتيلس_ديتيكت_ديفيك": "distil_whisper_fastrtc.utils.detect_device",
}

DISTIL_WHISPER_FASTRTC_CONSTS = {
}

IMPORT_MODULES = ['distil_whisper_fastrtc', 'distil_whisper_fastrtc.model', 'distil_whisper_fastrtc.utils']
IMPORT_CHECK = r"(?<![\w.])(?:distil_whisper_fastrtc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISTIL_WHISPER_FASTRTC_HELP = [
    "# distil_whisper_fastrtc - مكتبة distil_whisper_fastrtc للغة APL",
]

_DISTIL_WHISPER_FASTRTC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _distil_whisper_fastrtc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISTIL_WHISPER_FASTRTC_CONSTS:
        return DISTIL_WHISPER_FASTRTC_CONSTS[word]
    if word in DISTIL_WHISPER_FASTRTC_FUNCS:
        return DISTIL_WHISPER_FASTRTC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISTIL_WHISPER_FASTRTC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISTIL_WHISPER_FASTRTC_TOKEN.sub(_distil_whisper_fastrtc_replace, text)
