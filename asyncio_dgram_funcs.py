"""مولّد تلقائياً — مكتبة asyncio_dgram لـ APL.

مكتبة asyncio_dgram للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asyncio_dgram، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNCIO_DGRAM_FUNCS = {
    "اسينسيو_دجرام_يو_بروتوكول": "asyncio_dgram.aio.Protocol",
    "اسينسيو_دجرام_يو_بروتوكول_باوس_وريتينج": "asyncio_dgram.aio.Protocol.pause_writing",
    "اسينسيو_دجرام_يو_بروتوكول_خطأ_ريسيفيد": "asyncio_dgram.aio.Protocol.error_received",
    "اسينسيو_دجرام_يو_بروتوكول_داتاجرام_ريسيفيد": "asyncio_dgram.aio.Protocol.datagram_received",
    "اسينسيو_دجرام_يو_بروتوكول_ريسوم_وريتينج": "asyncio_dgram.aio.Protocol.resume_writing",
    "اسينسيو_دجرام_يو_بروتوكول_كونيكتيون_لوست": "asyncio_dgram.aio.Protocol.connection_lost",
    "اسينسيو_دجرام_يو_بروتوكول_كونيكتيون_ماد": "asyncio_dgram.aio.Protocol.connection_made",
    "اسينسيو_دجرام_يو_بيند": "asyncio_dgram.aio.bind",
    "اسينسيو_دجرام_يو_ترانسبورت_كلوسيد": "asyncio_dgram.aio.TransportClosed",
    "اسينسيو_دجرام_يو_داتاجرام_تدفق": "asyncio_dgram.aio.DatagramStream",
    "اسينسيو_دجرام_يو_داتاجرام_تدفق_أغلق": "asyncio_dgram.aio.DatagramStream.close",
    "اسينسيو_دجرام_يو_داتاجرام_تدفق_ريكف": "asyncio_dgram.aio.DatagramStream.recv",
    "اسينسيو_دجرام_يو_داتاجرام_سيرفير": "asyncio_dgram.aio.DatagramServer",
    "اسينسيو_دجرام_يو_داتاجرام_سيرفير_سيند": "asyncio_dgram.aio.DatagramServer.send",
    "اسينسيو_دجرام_يو_داتاجرام_كلينت": "asyncio_dgram.aio.DatagramClient",
    "اسينسيو_دجرام_يو_داتاجرام_كلينت_سيند": "asyncio_dgram.aio.DatagramClient.send",
    "اسينسيو_دجرام_يو_فروم_سوكيت": "asyncio_dgram.aio.from_socket",
    "اسينسيو_دجرام_يو_كونيكت": "asyncio_dgram.aio.connect",
}

ASYNCIO_DGRAM_CONSTS = {
}

IMPORT_MODULES = ['asyncio_dgram', 'asyncio_dgram.aio']
IMPORT_CHECK = r"(?<![\w.])(?:asyncio_dgram)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNCIO_DGRAM_HELP = [
    "# asyncio_dgram - مكتبة asyncio_dgram للغة APL",
]

_ASYNCIO_DGRAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asyncio_dgram_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNCIO_DGRAM_CONSTS:
        return ASYNCIO_DGRAM_CONSTS[word]
    if word in ASYNCIO_DGRAM_FUNCS:
        return ASYNCIO_DGRAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNCIO_DGRAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNCIO_DGRAM_TOKEN.sub(_asyncio_dgram_replace, text)
