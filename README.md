Last updated: 2026-12-08

# مكتبة cinecli للغة APL

مكتبة cinecli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cinecli`.

## التثبيت

```
عمار مكتبة تحميل cinecli
```

أو من داخل مشروعك:

```apl
استورد cinecli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cinecli`، فلازم تكون متسطبة:

```
pip install cinecli
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 13، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سينيكلي_إعداد_حمّل_إعداد` | `cinecli.config.load_config` | دالة |
| `سينيكلي_ابي_جلب_موفي_ديتيلس` | `cinecli.api.get_movie_details` | دالة |
| `سينيكلي_ابي_سيرتش_موفيس` | `cinecli.api.search_movies` | دالة |
| `سينيكلي_كلي_سيرتش` | `cinecli.cli.search` | دالة |
| `سينيكلي_كلي_واتش` | `cinecli.cli.watch` | دالة |
| `سينيكلي_كلي_ينتيراكتيف` | `cinecli.cli.interactive` | دالة |
| `سينيكلي_ماجنيتس_افتح_ماجنيت` | `cinecli.magnets.open_magnet` | دالة |
| `سينيكلي_ماجنيتس_بويلد_ماجنيت` | `cinecli.magnets.build_magnet` | دالة |
| `سينيكلي_ماجنيتس_دونلود_تورينت` | `cinecli.magnets.download_torrent` | دالة |
| `سينيكلي_ماجنيتس_سيليكت_بيست_تورينت` | `cinecli.magnets.select_best_torrent` | دالة |
| `سينيكلي_وي_شو_تورينتس` | `cinecli.ui.show_torrents` | دالة |
| `سينيكلي_وي_شو_موفي_ديتيلس` | `cinecli.ui.show_movie_details` | دالة |
| `سينيكلي_وي_شو_موفيس` | `cinecli.ui.show_movies` | دالة |
| `سينيكلي_ابي_BASE_URL` | `cinecli.api.BASE_URL` | ثابت |
