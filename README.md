Last updated: 2026-12-06

# مكتبة audiolab للغة APL

مكتبة audiolab للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `audiolab`.

## التثبيت

```
عمار مكتبة تحميل audiolab
```

أو من داخل مشروعك:

```apl
استورد audiolab
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `audiolab`، فلازم تكون متسطبة:

```
pip install audiolab
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 70، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوديولاب_اف_بروسيسينج_افورمات` | `audiolab.av.processing.aformat` | دالة |
| `اوديولاب_اف_بروسيسينج_بويلد_صفّي_سلسلة` | `audiolab.av.processing.build_filter_chain` | دالة |
| `اوديولاب_اف_تيبينج_أساس_ينوم` | `audiolab.av.typing.BaseEnum` | دالة |
| `اوديولاب_اف_تيبينج_اوديو_فورمات_ينوم` | `audiolab.av.typing.AudioFormatEnum` | دالة |
| `اوديولاب_اف_تيبينج_اوديو_لياوت_ينوم` | `audiolab.av.typing.AudioLayoutEnum` | دالة |
| `اوديولاب_اف_تيبينج_كوديك_ينوم` | `audiolab.av.typing.CodecEnum` | دالة |
| `اوديولاب_اف_تيبينج_كونتينير_فورمات_ينوم` | `audiolab.av.typing.ContainerFormatEnum` | دالة |
| `اوديولاب_اف_جراف_جراف` | `audiolab.av.graph.Graph` | دالة |
| `اوديولاب_اف_جراف_جراف_بوش` | `audiolab.av.graph.Graph.push` | دالة |
| `اوديولاب_اف_جراف_جراف_بول` | `audiolab.av.graph.Graph.pull` | دالة |
| `اوديولاب_اف_صفّي_صفّي_ماناجير` | `audiolab.av.filter.FilterManager` | دالة |
| `اوديولاب_اف_فرام_إلى_نداري` | `audiolab.av.frame.to_ndarray` | دالة |
| `اوديولاب_اف_فرام_حشو` | `audiolab.av.frame.pad` | دالة |
| `اوديولاب_اف_فرام_سكويز_مونو` | `audiolab.av.frame.squeeze_mono` | دالة |
| `اوديولاب_اف_فرام_فروم_نداري` | `audiolab.av.frame.from_ndarray` | دالة |
| `اوديولاب_اف_فرام_قسّم_اوديو_فرام` | `audiolab.av.frame.split_audio_frame` | دالة |
| `اوديولاب_اف_فرام_كليب` | `audiolab.av.frame.clip` | دالة |
| `اوديولاب_اف_فورمات_اوديو_فورمات` | `audiolab.av.format.AudioFormat` | دالة |
| `اوديولاب_اف_فورمات_جلب_دتيب` | `audiolab.av.format.get_dtype` | دالة |
| `اوديولاب_اف_فورمات_جلب_فورمات` | `audiolab.av.format.get_format` | دالة |
| `اوديولاب_اف_فورمات_جلب_كوديكس` | `audiolab.av.format.get_codecs` | دالة |
| `اوديولاب_اف_كوديك_اوديو_ديكودير` | `audiolab.av.codec.AudioDecoder` | دالة |
| `اوديولاب_اف_كوديك_اوديو_ينكودير` | `audiolab.av.codec.AudioEncoder` | دالة |
| `اوديولاب_اف_كوديك_كوديك_كاتالوج` | `audiolab.av.codec.CodecCatalog` | دالة |
| `اوديولاب_اف_كونتينير_كونتينير_فورمات` | `audiolab.av.container.ContainerFormat` | دالة |
| `اوديولاب_اف_لياوت_اوديو_لياوت` | `audiolab.av.layout.AudioLayout` | دالة |
| `اوديولاب_اف_وتيلس_جلب_تيمبلات` | `audiolab.av.utils.get_template` | دالة |
| `اوديولاب_اف_وتيلس_جينيرات_نداري` | `audiolab.av.utils.generate_ndarray` | دالة |
| `اوديولاب_بيب_اوديو_بيب` | `audiolab.pipe.AudioPipe` | دالة |
| `اوديولاب_بيب_اوديو_بيب_أغلق` | `audiolab.pipe.AudioPipe.close` | دالة |
| `اوديولاب_بيب_اوديو_بيب_بوش` | `audiolab.pipe.AudioPipe.push` | دالة |
| `اوديولاب_بيب_اوديو_بيب_بول` | `audiolab.pipe.AudioPipe.pull` | دالة |
| `اوديولاب_بيب_اوديو_بيب_ريسيت` | `audiolab.pipe.AudioPipe.reset` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند` | `audiolab.reader.backend.backend.Backend` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند_أغلق` | `audiolab.reader.backend.backend.Backend.close` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند_اسم` | `audiolab.reader.backend.backend.Backend.name` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند_بيت_معدل` | `audiolab.reader.backend.backend.Backend.bit_rate` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند_حجم` | `audiolab.reader.backend.backend.Backend.size` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند_حمّل_اوديو` | `audiolab.reader.backend.backend.Backend.load_audio` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند_لياوت` | `audiolab.reader.backend.backend.Backend.layout` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند_ميتاداتا` | `audiolab.reader.backend.backend.Backend.metadata` | دالة |
| `اوديولاب_ريدير_باكيند_باكيند_باكيند_هل_بلانار` | `audiolab.reader.backend.backend.Backend.is_planar` | دالة |
| `اوديولاب_ريدير_باكيند_ريجيستري_افتح_باكيند` | `audiolab.reader.backend.registry.open_backend` | دالة |
| `اوديولاب_ريدير_باكيند_ريجيستري_ريسولف_باكيندس` | `audiolab.reader.backend.registry.resolve_backends` | دالة |
| `اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير` | `audiolab.reader.stream_reader.StreamReader` | دالة |
| `اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير_أغلق` | `audiolab.reader.stream_reader.StreamReader.close` | دالة |
| `اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير_بوش` | `audiolab.reader.stream_reader.StreamReader.push` | دالة |
| `اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير_بول` | `audiolab.reader.stream_reader.StreamReader.pull` | دالة |
| `اوديولاب_ريدير_تدفق_ريدير_تدفق_ريدير_ريسيت` | `audiolab.reader.stream_reader.StreamReader.reset` | دالة |
| `اوديولاب_ريدير_حمّل_اوديو` | `audiolab.reader.load_audio` | دالة |
| `اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة` | `audiolab.reader.cache.AudioCache` | دالة |
| `اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة_امسح` | `audiolab.reader.cache.AudioCache.clear` | دالة |
| `اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة_بوت` | `audiolab.reader.cache.AudioCache.put` | دالة |
| `اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة_جلب` | `audiolab.reader.cache.AudioCache.get` | دالة |
| `اوديولاب_ريدير_ذاكرة_مؤقتة_اوديو_ذاكرة_مؤقتة_حجم_بايتات` | `audiolab.reader.cache.AudioCache.size_bytes` | دالة |
| `اوديولاب_ريدير_ريدير_ريدير` | `audiolab.reader.reader.Reader` | دالة |
| `اوديولاب_ريدير_ريدير_ريدير_أغلق` | `audiolab.reader.reader.Reader.close` | دالة |
| `اوديولاب_ريدير_ريدير_ريدير_بول` | `audiolab.reader.reader.Reader.pull` | دالة |
| `اوديولاب_ريدير_ريدير_ريدير_هل_باسثراوغ` | `audiolab.reader.reader.Reader.is_passthrough` | دالة |
| `اوديولاب_ريدير_ساورك_بريبار_ساورك` | `audiolab.reader.source.prepare_source` | دالة |
| `اوديولاب_ريدير_ساورك_حمّل_ورل` | `audiolab.reader.source.load_url` | دالة |
| `اوديولاب_ريدير_معلومات` | `audiolab.reader.info` | دالة |
| `اوديولاب_وريتير_باكيند_باكيند_باكيند` | `audiolab.writer.backend.backend.Backend` | دالة |
| `اوديولاب_وريتير_باكيند_باكيند_باكيند_أغلق` | `audiolab.writer.backend.backend.Backend.close` | دالة |
| `اوديولاب_وريتير_باكيند_باكيند_باكيند_بريبار_اوديو` | `audiolab.writer.backend.backend.Backend.prepare_audio` | دالة |
| `اوديولاب_وريتير_ساف_اوديو` | `audiolab.writer.save_audio` | دالة |
| `اوديولاب_وريتير_وريتير_وريتير` | `audiolab.writer.writer.Writer` | دالة |
| `اوديولاب_وريتير_وريتير_وريتير_أغلق` | `audiolab.writer.writer.Writer.close` | دالة |
| `اوديولاب_وريتير_وريتير_وريتير_اكتب` | `audiolab.writer.writer.Writer.write` | دالة |
| `اوديولاب_ينكود` | `audiolab.encode` | دالة |
| `اوديولاب_اف_تيبينج_وينت32_MAX` | `audiolab.av.typing.UINT32_MAX` | ثابت |
| `اوديولاب_اف_جراف_وينت32_MAX` | `audiolab.av.graph.UINT32_MAX` | ثابت |
| `اوديولاب_بيب_افتراضي_MAX_بوفيريد_BYTES` | `audiolab.pipe.DEFAULT_MAX_BUFFERED_BYTES` | ثابت |
| `اوديولاب_ريدير_افتراضي_READ_فراميس` | `audiolab.reader.DEFAULT_READ_FRAMES` | ثابت |
| `اوديولاب_ريدير_باكيند_باكيند_فورسيد_ديكود_CHUNK_فراميس` | `audiolab.reader.backend.backend.FORCED_DECODE_CHUNK_FRAMES` | ثابت |
| `اوديولاب_ريدير_باكيند_باكيند_وينت32_MAX` | `audiolab.reader.backend.backend.UINT32_MAX` | ثابت |
| `اوديولاب_ريدير_ريدير_MAX_صفّي_CHUNK_BYTES` | `audiolab.reader.reader.MAX_FILTER_CHUNK_BYTES` | ثابت |
| `اوديولاب_ريدير_ريدير_افتراضي_READ_فراميس` | `audiolab.reader.reader.DEFAULT_READ_FRAMES` | ثابت |
| `اوديولاب_ريدير_ساورك_URL_COPY_CHUNK_BYTES` | `audiolab.reader.source.URL_COPY_CHUNK_BYTES` | ثابت |
| `اوديولاب_ريدير_ساورك_URL_SPOOL_MAX_BYTES` | `audiolab.reader.source.URL_SPOOL_MAX_BYTES` | ثابت |
| `اوديولاب_ريدير_ساورك_URL_ريكويست_مهلة` | `audiolab.reader.source.URL_REQUEST_TIMEOUT` | ثابت |
