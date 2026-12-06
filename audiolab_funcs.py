"""مولّد تلقائياً — مكتبة audiolab لـ APL.

مكتبة audiolab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية audiolab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUDIOLAB_FUNCS = {
    "اوديولاب_اف_بروسيسينج_افورمات": "audiolab.av.processing.aformat",
    "اوديولاب_اف_بروسيسينج_بويلد_صفّي_سلسلة": "audiolab.av.processing.build_filter_chain",
    "اوديولاب_اف_تيبينج_أساس_ينوم": "audiolab.av.typing.BaseEnum",
    "اوديولاب_اف_تيبينج_اوديو_فورمات_ينوم": "audiolab.av.typing.AudioFormatEnum",
    "اوديولاب_اف_تيبينج_اوديو_لياوت_ينوم": "audiolab.av.typing.AudioLayoutEnum",
    "اوديولاب_اف_تيبينج_كوديك_ينوم": "audiolab.av.typing.CodecEnum",
    "اوديولاب_اف_تيبينج_كونتينير_فورمات_ينوم": "audiolab.av.typing.ContainerFormatEnum",
    "اوديولاب_اف_جراف_جراف": "audiolab.av.graph.Graph",
    "اوديولاب_اف_جراف_جراف_بوش": "audiolab.av.graph.Graph.push",
    "اوديولاب_اف_جراف_جراف_بول": "audiolab.av.graph.Graph.pull",
    "اوديولاب_اف_صفّي_صفّي_ماناجير": "audiolab.av.filter.FilterManager",
    "اوديولاب_اف_فرام_إلى_نداري": "audiolab.av.frame.to_ndarray",
    "اوديولاب_اف_فرام_حشو": "audiolab.av.frame.pad",
    "اوديولاب_اف_فرام_سكويز_مونو": "audiolab.av.frame.squeeze_mono",
    "اوديولاب_اف_فرام_فروم_نداري": "audiolab.av.frame.from_ndarray",
    "اوديولاب_اف_فرام_قسّم_اوديو_فرام": "audiolab.av.frame.split_audio_frame",
    "اوديولاب_اف_فرام_كليب": "audiolab.av.frame.clip",
    "اوديولاب_اف_فورمات_اوديو_فورمات": "audiolab.av.format.AudioFormat",
    "اوديولاب_اف_فورمات_جلب_دتيب": "audiolab.av.format.get_dtype",
    "اوديولاب_اف_فورمات_جلب_فورمات": "audiolab.av.format.get_format",
    "اوديولاب_اف_فورمات_جلب_كوديكس": "audiolab.av.format.get_codecs",
    "اوديولاب_اف_كوديك_اوديو_ديكودير": "audiolab.av.codec.AudioDecoder",
    "اوديولاب_اف_كوديك_اوديو_ينكودير": "audiolab.av.codec.AudioEncoder",
    "اوديولاب_اف_كوديك_كوديك_كاتالوج": "audiolab.av.codec.CodecCatalog",
    "اوديولاب_اف_كونتينير_كونتينير_فورمات": "audiolab.av.container.ContainerFormat",
    "اوديولاب_اف_لياوت_اوديو_لياوت": "audiolab.av.layout.AudioLayout",
    "اوديولاب_اف_وتيلس_جلب_تيمبلات": "audiolab.av.utils.get_template",
    "اوديولاب_اف_وتيلس_جينيرات_نداري": "audiolab.av.utils.generate_ndarray",
    "اوديولاب_بيب_اوديو_بيب": "audiolab.pipe.AudioPipe",
    "اوديولاب_بيب_اوديو_بيب_أغلق": "audiolab.pipe.AudioPipe.close",
    "اوديولاب_بيب_اوديو_بيب_بوش": "audiolab.pipe.AudioPipe.push",
    "اوديولاب_بيب_اوديو_بيب_بول": "audiolab.pipe.AudioPipe.pull",
    "اوديولاب_بيب_اوديو_بيب_ريسيت": "audiolab.pipe.AudioPipe.reset",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند": "audiolab.reader.backend.backend.Backend",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند_أغلق": "audiolab.reader.backend.backend.Backend.close",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند_اسم": "audiolab.reader.backend.backend.Backend.name",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند_بيت_معدل": "audiolab.reader.backend.backend.Backend.bit_rate",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند_حجم": "audiolab.reader.backend.backend.Backend.size",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند_حمّل_اوديو": "audiolab.reader.backend.backend.Backend.load_audio",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند_لياوت": "audiolab.reader.backend.backend.Backend.layout",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند_ميتاداتا": "audiolab.reader.backend.backend.Backend.metadata",
    "اوديولاب_ريدير_باكيند_باكيند_باكيند_هل_بلانار": "audiolab.reader.backend.backend.Backend.is_planar",
    "اوديولاب_ريدير_باكيند_ريجيستري_افتح_باكيند": "audiolab.reader.backend.registry.open_backend",
    "اوديولاب_ريدير_باكيند_ريجيستري_ريسولف_باكيندس": "audiolab.reader.backend.registry.resolve_backends",
    "اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير": "audiolab.reader.stream_reader.StreamReader",
    "اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير_أغلق": "audiolab.reader.stream_reader.StreamReader.close",
    "اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير_بوش": "audiolab.reader.stream_reader.StreamReader.push",
    "اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير_بول": "audiolab.reader.stream_reader.StreamReader.pull",
    "اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير_ريسيت": "audiolab.reader.stream_reader.StreamReader.reset",
    "اوديولاب_ريدير_حمّل_اوديو": "audiolab.reader.load_audio",
    "اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة": "audiolab.reader.cache.AudioCache",
    "اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة_امسح": "audiolab.reader.cache.AudioCache.clear",
    "اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة_بوت": "audiolab.reader.cache.AudioCache.put",
    "اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة_جلب": "audiolab.reader.cache.AudioCache.get",
    "اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة_حجم_بايتات": "audiolab.reader.cache.AudioCache.size_bytes",
    "اوديولاب_ريدير_ريدير_ريدير": "audiolab.reader.reader.Reader",
    "اوديولاب_ريدير_ريدير_ريدير_أغلق": "audiolab.reader.reader.Reader.close",
    "اوديولاب_ريدير_ريدير_ريدير_بول": "audiolab.reader.reader.Reader.pull",
    "اوديولاب_ريدير_ريدير_ريدير_هل_باسثراوغ": "audiolab.reader.reader.Reader.is_passthrough",
    "اوديولاب_ريدير_ساورك_بريبار_ساورك": "audiolab.reader.source.prepare_source",
    "اوديولاب_ريدير_ساورك_حمّل_ورل": "audiolab.reader.source.load_url",
    "اوديولاب_ريدير_معلومات": "audiolab.reader.info",
    "اوديولاب_وريتير_باكيند_باكيند_باكيند": "audiolab.writer.backend.backend.Backend",
    "اوديولاب_وريتير_باكيند_باكيند_باكيند_أغلق": "audiolab.writer.backend.backend.Backend.close",
    "اوديولاب_وريتير_باكيند_باكيند_باكيند_بريبار_اوديو": "audiolab.writer.backend.backend.Backend.prepare_audio",
    "اوديولاب_وريتير_ساف_اوديو": "audiolab.writer.save_audio",
    "اوديولاب_وريتير_وريتير_وريتير": "audiolab.writer.writer.Writer",
    "اوديولاب_وريتير_وريتير_وريتير_أغلق": "audiolab.writer.writer.Writer.close",
    "اوديولاب_وريتير_وريتير_وريتير_اكتب": "audiolab.writer.writer.Writer.write",
    "اوديولاب_ينكود": "audiolab.encode",
}

AUDIOLAB_CONSTS = {
    "اوديولاب_اف_تيبينج_وينت32_MAX": "audiolab.av.typing.UINT32_MAX",
    "اوديولاب_اف_جراف_وينت32_MAX": "audiolab.av.graph.UINT32_MAX",
    "اوديولاب_بيب_افتراضي_MAX_بوفيريد_BYTES": "audiolab.pipe.DEFAULT_MAX_BUFFERED_BYTES",
    "اوديولاب_ريدير_افتراضي_READ_فراميس": "audiolab.reader.DEFAULT_READ_FRAMES",
    "اوديولاب_ريدير_باكيند_باكيند_فورسيد_ديكود_CHUNK_فراميس": "audiolab.reader.backend.backend.FORCED_DECODE_CHUNK_FRAMES",
    "اوديولاب_ريدير_باكيند_باكيند_وينت32_MAX": "audiolab.reader.backend.backend.UINT32_MAX",
    "اوديولاب_ريدير_ريدير_MAX_صفّي_CHUNK_BYTES": "audiolab.reader.reader.MAX_FILTER_CHUNK_BYTES",
    "اوديولاب_ريدير_ريدير_افتراضي_READ_فراميس": "audiolab.reader.reader.DEFAULT_READ_FRAMES",
    "اوديولاب_ريدير_ساورك_URL_COPY_CHUNK_BYTES": "audiolab.reader.source.URL_COPY_CHUNK_BYTES",
    "اوديولاب_ريدير_ساورك_URL_SPOOL_MAX_BYTES": "audiolab.reader.source.URL_SPOOL_MAX_BYTES",
    "اوديولاب_ريدير_ساورك_URL_ريكويست_مهلة": "audiolab.reader.source.URL_REQUEST_TIMEOUT",
}

IMPORT_MODULES = ['audiolab', 'audiolab.av.codec', 'audiolab.av.container', 'audiolab.av.filter', 'audiolab.av.format', 'audiolab.av.frame', 'audiolab.av.graph', 'audiolab.av.layout', 'audiolab.av.processing', 'audiolab.av.typing', 'audiolab.av.utils', 'audiolab.pipe', 'audiolab.reader', 'audiolab.reader.backend.backend', 'audiolab.reader.backend.pyav', 'audiolab.reader.backend.registry', 'audiolab.reader.backend.soundfile', 'audiolab.reader.backend.wave', 'audiolab.reader.cache', 'audiolab.reader.info', 'audiolab.reader.reader', 'audiolab.reader.source', 'audiolab.reader.stream_reader', 'audiolab.writer', 'audiolab.writer.backend.backend', 'audiolab.writer.backend.pyav', 'audiolab.writer.backend.soundfile', 'audiolab.writer.writer']
IMPORT_CHECK = r"(?<![\w.])(?:audiolab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUDIOLAB_HELP = [
    "# audiolab - مكتبة audiolab للغة APL",
]

_AUDIOLAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _audiolab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUDIOLAB_CONSTS:
        return AUDIOLAB_CONSTS[word]
    if word in AUDIOLAB_FUNCS:
        return AUDIOLAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUDIOLAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUDIOLAB_TOKEN.sub(_audiolab_replace, text)
