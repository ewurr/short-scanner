"""Kaynak tarama testlerinin ortak yardimcisi.

Bazi kurallar Python'da bir fonksiyon imzasiyla tamamen zorlanamaz (ör. kume
sinirini bilincli `None` ile kapatmak). Bu kurallar, analiz kodunun (events/,
study/, analysis/ altindaki F2 ve sonrasi) kaynagi taranarak korunur.
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]


def _oku(yol: Path) -> str:
    """Taranan metin NFKC ile normallestirilir (S-13, M-5; RESULTS §14.45): Python kimlikleri NFKC ile normallesir
    (PEP 3131), bu yuzden tam genislikli `ｂｖ` gercek `bv` adina ulasir; tarama da normallesmis metne bakar."""
    return unicodedata.normalize("NFKC", yol.read_text(encoding="utf-8", errors="replace"))

# Kumeye ait olmayan hesaplarin yasal olarak yasadigi yerler.
IZINLI_ALTLAR = ("data", "tests", "analysis/00_veri_denetimi", ".claude")


def ihlaller(desen: str, kok: Path = KOK, izinli_altlar=IZINLI_ALTLAR, uzantilar=(".py",)) -> list[str]:
    """`kok` altindaki `uzantilar` dosyalarindan (varsayilan .py), izinli dizinler DISINDA `desen` gecenleri doner."""
    derli = re.compile(desen)
    izinli = {kok / alt for alt in izinli_altlar}
    bulunan = []
    for yol in sorted(y for u in uzantilar for y in kok.rglob(f"*{u}")):
        # Kapanisin son turu (sizinti Q): yolunda "cache" gecen dosyalar artik muaf degil; `cache/` altindaki ya da
        # `cache` adli bir alt dizindeki calistirilabilir dosya da taranir.
        if any(p in izinli for p in yol.parents):
            continue
        if derli.search(_oku(yol)):
            bulunan.append(yol.relative_to(kok).as_posix())
    return bulunan


KUME_NONE_DESENI = r"\bkume_(baslangic|bitis)\s*=\s*None\b"

# Donem siniri de bilincli `None` ile kapatilamaz (denetci bulgusu D-C6; on-kayit §2 "Tum geriye
# bakis pencereleri donem baslangicini asamaz"). Esdegerler: anahtar sozcuk (`donem_baslangic=None`),
# eslem anahtari (`{"donem_baslangic": None}`, `**{...}`) ve ayni adli degiskene atama. Sinir:
# degerin baska bir adla tasinmasi (`d = None; donem_baslangic=d`) yakalanmaz.
DONEM_NONE_DESENI = r"\bdonem_(baslangic|bitis)\b[\"']?\s*[=:]\s*None\b"

# Funding'e kume kapisi (`funding.funding_yukle`) disindan erisim: kume korumasiz
# yukleyici, ic ay ayristiricisi, bucket listeleme/onek ve funding onbellek dizini
# (F1 kapanis denetimi bulgu 10).
FUNDING_KAPI_DISI_DESENI = (
    r"\bham_funding_yukle\b|\b_ay_cercevesi\b|\bfunding_dosyalari\b|\bFUNDING_ONEKI\b"
    r"|fundingRate|[\"']funding[\"']"
)

# Funding oranina dogrudan erisim (Rev.10 uygulamasi madde 5; denetci bulgusu D-A3): H2'nin funding
# ortalamasinin tek yolu `funding.funding_ortalamasi`dir (on-kayit §4 "Funding sinyal penceresinin
# tamligi"; yari acik pencere, capa, zincir, kume icinde olma). Analiz kodu oran sutunlarini okuyup
# ortalamayi kendisi kurarsa bu kurallarin hepsini atlar. Getiri tarafinda pozisyon funding'i
# `pozisyon.olay_karari` ciktisindan (`funding_toplami`) okunur; oran sutununa orada da gerek yoktur.
FUNDING_ORAN_DESENI = r"\boran_8h\b|\bsekiz_saate_normallestir\b|[\"']oran[\"']|\.oran\b"

# Kume korumasi olmayan ham yukleyiciler ve SETTLED verisi (denetci bulgusu D-C7). On-kayit §2
# rev.8: "SETTLED dosyalari hicbir hesaba girmez"; SETTLED yalnizca veri denetimi icindir.
# `tests/test_kume_korumasi.py`'deki eski desen (SETTLED'siz) degistirilmedi; bu desen onu kapsar.
HAM_ERISIM_DESENI = (
    r"\bham_(mumlari_yukle|funding_yukle|birincil_gunluk_indir|settled_mumlari_yukle)\b"
    r"|\bsettled_(dizinleri|ay_karsilastir)\b"
)
# `config.SETTLED_SONEKI` desene girmez: tanimi config.py'dedir (izinli dizin disi); SETTLED
# dizin adlari yalnizca `klines.settled_dizinleri` ile uretilir ve o ad desendedir.

# Bar sayisiyla calisan ve pencere kapisini (data.pencere) atlayan turetilmis seri
# islemleri. Bunlar seride bosluk, donem ya da kume sinirini bilmez.
# Uygunluk adlari (on-kayit §4 rev.9: uygunluk tek karar noktasinin parcasidir). `data/eligibility.py`
# icindeki butun fonksiyonlar ve modulun kendisi: modul adiyla erisim (`eligibility.x`, takma adli
# import) de yakalanir.
UYGUNLUK_ADLARI = ("uygun_mu", "uygunluk_serisi", "uygunluk_karari", "esikleri_dogrula", "medyan_hacim",
                   "hacim_esigi", "listeleme_yasi_gun", "gunluk_hacim_serisi",
                   # RESULTS §14.49 (D-B3): uygunluk girdisinin tek dogrulamasi (kapi ve seri kurucusu cagirir).
                   "close_time_nat_yok", "gunluk_cercevesini_dogrula")

CIKIS_KAPI_DISI_DESENI = (
    r"\b(cikis_bari|ufuk_kumeye_sigar_mi|cikis_ani|pozisyon_plani|pozisyon_fundingi|_plan_fundingi|pozisyon_funding_tam_mi"
    r"|pozisyon_funding_ayrintisi|funding_tamlik_ayrintisi"
    # Performans 2a (D-C6): tek tamlik ve toplu cagri ic adimlari.
    r"|_pozisyon_tamlik_satiri|_planlar_tamlik_satirlari|_satirdan_toplam"
    # Performans 2b-2 (RESULTS §14.49): tek seri kapinin ic adimlari. Analiz kodu kapiyi yalnizca `kapi_serisi` ya da
    # `olay_karari` ile cagirir; cekirdek, vektorel kosul ve seri nesnesinin ic verisi yasak.
    r"|_kapi_satirlari|_olay_kosulu_serisi|_kosul_dizisi|_olay_degerleri|_gecersizlik_tabani|_kapi_baglami"
    # P2c-1: kosul serisinin cekirdegi ve tek kaynak ic adimlari. Analiz kodu kosulu yalnizca `kosul_serisi` ya da
    # `kosul_kaynagi` ile okur.
    r"|_olay_kosulu|_kosul_satirlari|_kosul_tek_bar|_kosul_verisi|_h1_pump_degerleri|_h1_pump_dizisi"
    r"|_h1_pump_kosul_dizisi|_fiyat_pozitifligi|_seri_erisimi_denetle"
    r"|" + "|".join(UYGUNLUK_ADLARI) + r")\s*\(|\b(CikisSonucu|PozisyonPlani|OnaylanmisPozisyon|KosulSerisi"
    r"|K2BitDizisi|SembolOlaylari|KumeOlaylari)\s*\("
    r"|_PLAN_GIZLI|_plan_imzasi|_ONAY_GIZLI|\beligibility\b|\b_TamlikSatiri\b|\b_ic_sutunlar\b"
    r"|_SERI_GIZLI|_SERI_BELLEGI|_SERI_HATALARI|_KapiSerisi__|_KosulSerisi__"
    r"|_K2BitDizisi__|_SembolOlaylari__|_KumeOlaylari__|_KUME_GIZLI"     # P2c-2: imzali bit dizisi ve olay kumeleri
    r"|_CAPALI_KOSUL_BELLEGI|_CAPALI_KOSUL_HATALARI"     # P2c-1, kararlar A5: capali kosul serilerinin ayri bellegi
)
"""Olayin ya da kontrolun olusup olusmadigina yalnizca `pozisyon.olay_karari` karar
verir (on-kayit §4 rev.8 "Olayin kumede olusma olcutu": tek karar noktasi, funding
tamligi dahil; rev.9: uygunluk da). Analiz kodu plan, cikis, funding tamligi ve uygunluk
adimlarini dogrudan cagirmaz; `eligibility` modulune hic erismez; plan, cikis ya da onayli
pozisyon nesnesini elle kurmaz. Rev.8 oncesi tek kapi `pencere.pozisyon_plani` idi.

Sinir: tarama yalnizca `.py` dosyalarinin metnine bakar; kasitli bir atlatma (ör. adi
parcalayip `importlib`/`getattr` ile cagirmak) yakalanmaz."""

TURETILMIS_SERI_DESENI = (
    r"\.(rolling|expanding|ewm|shift|diff|pct_change|cumsum|cumprod|cummax|cummin|resample)\s*\("
)

# Kapinin donem ve grup kayitlari (kapi sertlestirme turu, denetci F1K2 D-B2): analiz kodu kapinin kayit
# kaynagini degistiremez ya da test yardimcisinin sentetik donemlerini kullanamaz. Ikincil savunma;
# kararli bir atlatmayi (ör. `setattr` ile parcalanmis ad) yakalamaz.
# Kapi sertlestirme turu 2: kapinin veri yolu (`_veri_yukle`, `_kume_verisi`) ve sentetik veri kaydi da.
KAYIT_DESENI = (r"\b_kayitlar\b|\bkapi_yardimcisi\b|\bSENTETIK_(DONEMLER|GRUPLAR|VERI)\b"
                r"|\b_veri_yukle\b|\b_kume_verisi(_yukle)?\b|\b_karar_verisi(_kur)?\b"
                # Performans 2a: kapinin bellek girdisi ve plan serisi.
                r"|\b_karar_girdisi\b|\b_PlanSerisi\b")

# Onay kaydini atlatma yollari (onay kaydi ve kosu butunlugu turu, denetci KS3 D-B1). Analiz kodu onay kosusunun
# durumuna, test kaydina, kayit yazicilarina ya da modul sozluklerine erisemez; kayit dosyasinin adini da anmaz
# (kayda yalnizca `split.onay_kosusu` yazar). Ikincil savunma: `split` ve `config` korunan adlarin atanmasini
# zaten reddeder; bu desen `vars(...)`/`__dict__` gibi korumanin gormedigi yollari ve test kapisini yakalar.
# Sinir: adi parcalayip `getattr`/`importlib` ile kurulan bir erisim yakalanmaz.
# Onay kaydi ikinci tur (denetci OK D-B2, OK D-C4): depodaki takma ad `split_modulu` (`vars(split_modulu)`,
# `split_modulu.__dict__`, `pozisyon.split_modulu = ...`), korumayi atlayan `object.__setattr__` /
# `ModuleType.__setattr__` ve `sys.modules` degisimi de.
ONAY_ATLATMA_DESENI = (
    r"\b_AKTIF_KOSU\b|\b_TEST_AYARI\b|\b_test_kaydi_ayarla\b|\bPYTEST_CURRENT_TEST\b|\b_KAYIT_YOLU\b"
    r"|\b_Kosu\b|\b_onay_kaydet\b|\b_bitis_yaz\b|\b_kaydi_oku\b|\b_KORUNAN_ADLAR\b|\b_DEGISMEZ_ADLAR\b"
    r"|\bonay_yardimcisi\b|\bvars\s*\(\s*(split|split_modulu|config)\b"
    r"|\b(split|split_modulu|config)\s*\.\s*__(dict|class)__\b"
    r"|\.\s*split_modulu\s*=(?!=)|\b(object|ModuleType)\s*\.\s*__(setattr|delattr)__|\bsys\s*\.\s*modules\b"
    r"|\b_kaydi_commit_et\b|\b_gecmis_kaydi\b|\b_head_kaydi\b|\bONAY_KAYDI\b"
    # Rev.13 (S-B1): `pozisyon._test_onayi` imzali bir onay kurar (yalnizca pytest icinde). Analiz
    # kodu onu anamaz; gercek onay yalnizca `pozisyon.olay_karari`dan gelir.
    r"|\b_test_onayi\b"
    # RESULTS §14.43 (denetci D-C1): kesif baglaminin durumu, acici ve alt surec degiskeni. Analiz kodu baglami yalnizca
    # `split.kesif_kosusu` ile acar (o ad izinli; `kesif_baglami_dogrula` ve `kesif_kosusu_acik` alt cizgisiz, desende yok).
    r"|\b_KESIF_DURUMU\b|\b_kesif_baglami\b|\bSHORT_LAB_KESIF_KOSUSU\b|\b_KESIF_ORTAM_ADI\b|\b_kesif_baglamini_devral\b"
    # RESULTS §14.46 (denetci D-B2, sizinti S-38): §14.45'in git ortami, durum komutu ve pytest oturumu isareti.
    r"|\b_GIT_ORTAM_BEYAZ_LISTESI\b|\b_GIT_SABIT_ORTAM\b|\b_DURUM_KOMUTU\b|\b_bag_ortami\b|\b_bag_git\b"
    r"|\b_PYTEST_OTURUMU\b|\b_pytest_oturumu_kur\b|\b_IZLENMEYEN_KOMUTU\b|\b_agac_kirlilikleri\b"
    # RESULTS §14.46 (D-B4): git hazirlik tanisi analiz kodundan cagrilmaz (komut adi ve fonksiyonlar).
    r"|\bgit[-_]hazirlik\b|\b_git_tani\b|\b_eposta_maskele\b"
    # RESULTS §14.48 (D-C4): onay acilisinin ve kayit commit'inin yerel kimlik denetimi.
    r"|\b_KIMLIK_ANAHTARLARI\b|\b_yerel_kimlik_eksikleri\b|\b_kimlik_mesaji\b|\b_kimlik_denetle\b"
)

# Onbellege dogrudan erisim (onay kaydi kapanis turu; §14.25 tablo satir 1, kazayla olabilir): C1/C2 verisi
# `cache/` altindaki parquet dosyalarindadir; kume kapisini atlayip onbellegi dogrudan okumak onay kosusu acmadan
# veriye bakmaktir. Analiz kodu (.py ve .ipynb) onbellek dizininin adini ve `cache` yol parcasini anmaz; veri
# yalnizca kapili yukleyicilerle okunur. Sinir: yolu parcalayip kurmak (`"ca" + "che"`) yakalanmaz.
#
# Kapanisin son turu (denetci OK3 D-B1, sizinti Q): onbellek ve indirme yardimcilari (`binance_vision` modulu ve
# `binance_*` adlari, `onbellek_yolu`, `onbellekten_oku`, `onbellege_yaz`, `zip_indir`), onay verisi izni
# (`onay_verisi_izni`), parquet okuma (`read_parquet`, `.parquet`), buyuk/kucuk harf duyarsiz `cache` ve `.pyw`
# uzantisi da. Calisma aninda da engellenir: `binance_vision` onay verisini (B grubu, C2 donemi) izin disinda okumaz.
ONBELLEK_DESENI = (
    r"\bONBELLEK_DIZINI\b|[\"'/\\](?i:cache)[\"'/\\]"
    r"|\bbinance_\w+|\bonbellek(_yolu|ten_oku|e_yaz)\b|\bzip_indir\b|\bonay_verisi_izni\b|\b_IZIN\b"
    r"|\bread_parquet\b|\.parquet\b"
    # Kapanis (denetci OK4 D-B1): izin alt sureclere ortam degiskeniyle tasinir; degiskenin adi ve devralma
    # yardimcilari da desende (analiz kodu izni bir alt surec baslatarak da acamaz).
    r"|\bSHORT_LAB_ONAY_VERISI_IZNI\b|\b_IZIN_ORTAM_ADI\b|\b_DEVRALINAN_IZIN\b|\b_izni_devral\b"
    # RESULTS §14.40: bellek onbellegi ve dondurulmus liste. Analiz kodu kopyaya ve ay adlarina dogrudan erisemez.
    r"|\bkume_bellegi\b|\b_BELLEK\b|\b_erisim_denetimi\b|\bs3_liste\b|\b_donuk_(liste|anahtarlar)\b|\b_DONUK_BELLEK\b"
    r"|\bdonuk_liste_yolu\b|\blisteyi_dondur\b|\bagsiz_okuma\b"
    # RESULTS §14.41 (sizinti S-13): takma ad uzerinden `binance_vision` erisimi (`klines.bv.*`, `funding.bv.*`,
    # `from data.klines import bv`), aga cikan yollar ve guncelleme bayragi. `yenile` degeri `False` disinda her sey
    # yakalanir (anahtar sozcuk ya da eslem anahtari). Sinir: `bv` baska bir ada atanip kaynak metinde hic anilmazsa
    # (`getattr(klines, "b" + "v")`) yakalanmaz. Ag yasagi calisma aninda da zorlanir (`bv.kosu_agsiz`).
    r"|\bbv\b|\bmum_dosyalari\b|\bfunding_dosyalari\b|\btum_sembol_dizinleri\b|\b_listele\b|\b_iste\b|\bay_indir\b"
    r"|\bbirincil_gunluk_indir\b|\byenile\b[\"']?\s*[=:]\s*(?!False\b)"
    r"|\b_donuk_(oku|gez)\b|\bdonuk_bellek_temizle\b|\b_KOSU_AGSIZ\b|\bSHORT_LAB_KOSU_AGSIZ\b|\b_AG_YASAGI_ORTAM_ADI\b"
    r"|\b_ag_yasagini_devral\b"
    # RESULTS §14.41 (D-B2): manifest araclari ve onay ayrinti listesi. Veri yolu `split.kesif_kosusu` desende YOKTUR:
    # F2 koşucusunun tek girisi odur.
    r"|\bonbellek_manifest\b|\bmanifest_(kur|dogrula)\b|\bokuma_denetle\b|\bonay_ayrinti\w*"
    # RESULTS §14.42 (denetci D-C3, sizinti R3a): dogrudan ag erisimi. Analiz kodu `requests`, `urllib`, `socket`,
    # `http.client`, `aiohttp` (ve `httpx`) ice aktaramaz (.ipynb kaynak metni dahil), `http://` ya da `https://` adres
    # metni yazamaz. `config.py` ve veri katmani (`data/`) disarida kalir: depo taramasi config.py'yi ayrica muaf tutar,
    # `data/` `IZINLI_ALTLAR`dadir. Sinir: `importlib.import_module("requests")` / `__import__` gibi metinle ice aktarma
    # ve adi parcalayarak kurulan adres (`"ht" + "tp://"`) yakalanmaz (metin kurali paket surumu kaydi gibi mesru
    # satirlarda yanlis alarm verirdi); calisma aninda ag yasagi (`kosu_agsiz`) yalnizca veri katmanini korur.
    r"|(?m:(?:^|[\"';])[ \t]*(?:import|from)[ \t]+[\w., \t]*\b(?:requests|urllib\d?|socket|aiohttp|httpx|http)\b(?!\w))"
    r"|(?i:\bhttps?://)"
    # RESULTS §14.43 (denetci D-K6): `ftplib`, `smtplib` ice aktarimi; asyncio/socket ag acilislari; kabuk araciyla
    # (`subprocess`, `os.system`, `os.popen`) ayni dosyada gecen `curl`, `wget`, `Invoke-WebRequest`, `iwr`. Sinir:
    # takma adla cagrilan ag acilisi (`f = getattr(asyncio, "open_" + "connection")`) yakalanmaz.
    r"|(?m:(?:^|[\"';])[ \t]*(?:import|from)[ \t]+[\w., \t]*\b(?:ftplib|smtplib)\b(?!\w))"
    r"|\b(?:open_connection|create_connection|open_unix_connection|create_datagram_endpoint)\s*\("
    r"|(?s:\b(?:subprocess|os\s*\.\s*(?:system|popen))\b.*(?i:\b(?:curl|wget|invoke-webrequest|iwr)\b)"
    r"|(?i:\b(?:curl|wget|invoke-webrequest|iwr)\b).*\b(?:subprocess|os\s*\.\s*(?:system|popen))\b)"
)
ONBELLEK_UZANTILARI = (".py", ".ipynb", ".pyw")


# Olay uretiminin `data.dizi`den gecmesi (on-kayit §4 rev.12 "Olayin kumede olusma olcutu": "Tek
# karar noktasinin onayi ... yeterli degildir"; §5 dizi kurallari). Iki desen:
#
# 1. `DIZI_ATLATMA_DESENI`: analiz kodu olay nesnesini ELLE kurmaz ve imza gizlisine erismez.
#    Calisma aninda da engellenir (`dizi.olay_dogrula`); bu tarama ikincil savunmadir.
# 2. `olay_rolu_ihlalleri`: kapiya "olay" ROLUNU veren bir analiz dosyasi, ayni dosyada
#    `olay_dizisi`ni de anmak zorundadir. Kapiyi dogrudan olay rolunde cagiran ama dizi
#    kurallarini hic calistirmayan bir betik boylece yakalanir.
#
# BILINEN ACIKLAR (ikisi de `ihlaller`in genel siniri):
#   - `analysis/00_veri_denetimi/` muaftir (F1 olcum betikleri; `IZINLI_ALTLAR`). F1 kodu olay
#     uretmez ama muafiyet desenleri orada da gormez.
#   - Varsayilan uzanti yalnizca `.py`dir; bir `.ipynb` defteri taranmaz (`ONBELLEK_DESENI`
#     ayrica `.ipynb` tarar, bu desenler taramaz).
#   - Adi parcalayip `getattr`/`importlib` ile kurulan bir erisim hicbir desende yakalanmaz.
# Bu yuzden tarama TEK savunma degildir: dizi ile kapi arasindaki iki yonlu dogrulama
# (`dizi._olay_dogrula` ve `dizi.olay_dogrula`) calisma aninda isler.
DIZI_ATLATMA_DESENI = (
    r"\b_OLAY_GIZLI\b|\b_olay_imzasi\b|\b_olay_kur\b|\b_olay_dogrula\b"
    r"|\b(dizi(_modulu)?\s*\.\s*)?Olay\s*\("
)

OLAY_ROLU_DESENI = r"""rol\s*=\s*["']olay["']"""


def olay_rolu_ihlalleri(kok: Path = KOK, izinli_altlar=IZINLI_ALTLAR, uzantilar=(".py",)) -> list[str]:
    """Kapiya "olay" rolunu veren ama `olay_dizisi`ni hic anmayan analiz dosyalari.

    On-kayit §4 (rev.12): olay kumesi yalnizca kapinin onayi ILE dizi kurallarinin birlikte
    saglandigi barlardan olusur. Bir analiz dosyasi `rol="olay"` ile kapiyi cagiriyorsa dizi
    kurallarini da calistirmak zorundadir; en azindan `olay_dizisi`ni anmalidir. Tarama
    dosya duzeyindedir ve niyeti olcmez: ayni dosyada iki adin birlikte gectigini dogrular.
    """
    rol_deseni = re.compile(OLAY_ROLU_DESENI)
    izinli = {kok / alt for alt in izinli_altlar}
    bulunan = []
    for yol in sorted(y for u in uzantilar for y in kok.rglob(f"*{u}")):
        if any(p in izinli for p in yol.parents):
            continue
        metin = _oku(yol)
        if rol_deseni.search(metin) and "olay_dizisi" not in metin:
            bulunan.append(yol.relative_to(kok).as_posix())
    return bulunan


# Skaler referans (performans 2a; plan v2 karar 3): `data/_skaler_referans.py` F2 oncesi skaler karar yolunun
# dondurulmus kopyasidir ve yalnizca esitlik testleri, gercek veri esitlik betigi ve F3 golge kosusu kullanir. Analiz
# kodu (ve `data/`nin geri kalani) modulun adini anmaz; istisnalar `tests/` ve
# acik adli iki esitlik betigidir (`SKALER_REFERANS_IZINLI_DOSYALAR`; performans 2b-0, D-C10: `esitlik_*` deseni
# dizine eklenecek her dosyaya acikti, acik adlara daraltildi). Genel `IZINLI_ALTLAR` muafiyeti (`data/`, `analysis/00_veri_denetimi/`)
# bu desene UYGULANMAZ. Sinir: adi parcalayip `importlib` ile kurulan bir erisim yakalanmaz.
SKALER_REFERANS_DESENI = r"skaler_referans"
# P2c-2 (kararlar S1, S4): dogrulanmis referans kaynaklarini ve dizi izini yalnizca `data/dizi.py`, modulun kendisi ve
# esitlik betigi anar; `events/`, `study/` ve diger analiz kodu anamaz. Genel `IZINLI_ALTLAR` muafiyeti UYGULANMAZ.
REFERANS_KAYNAGI_DESENI = (r"referans_kaynagi|referans_kaynaklari|\breferans_modulu\b|referans_imza|dizi_onayi_dogrula"
                           r"|_REFERANS_GIZLI|\bReferans(Kosul|Karar)Kaynagi\b|\bDiziIzi\b")
REFERANS_KAYNAGI_IZINLI_DOSYALAR = frozenset({"data/referans_kaynagi.py", "data/dizi.py",
                                              "analysis/00_veri_denetimi/esitlik_dizi.py"})
SKALER_REFERANS_UZANTILARI = (".py", ".ipynb", ".pyw")
SKALER_REFERANS_IZINLI_DOSYALAR = frozenset({
    "data/_skaler_referans.py",
    "analysis/00_veri_denetimi/esitlik_kapi.py",
    "analysis/00_veri_denetimi/esitlik_ornegi_sec.py",
    # RESULTS §14.48: seri kurucularinin gercek veri deger esitligi (performans 2b-1).
    "analysis/00_veri_denetimi/esitlik_seri.py",
    # P2c-2: dizinin dogrulanmis referans kaynaklari (referansi YUKLEMEZ; `tests/test_p2c2_referans_kaynagi.py` AST ile
    # sinar) ve gercek veri dizi esitligi betigi.
    "data/referans_kaynagi.py",
    "analysis/00_veri_denetimi/esitlik_dizi.py",
})


def skaler_referans_istisnasi(goreli: str) -> bool:
    """`goreli` (depo kokune gore, `/` ayracli) skaler referansi anabilir mi?"""
    return goreli.startswith("tests/") or goreli in SKALER_REFERANS_IZINLI_DOSYALAR


def skaler_referans_ihlalleri(kok: Path = KOK) -> list[str]:
    """Istisnalar disinda skaler referansin adini anan dosyalar."""
    derli = re.compile(SKALER_REFERANS_DESENI)
    bulunan = []
    for yol in sorted(y for u in SKALER_REFERANS_UZANTILARI for y in kok.rglob(f"*{u}")):
        goreli = yol.relative_to(kok).as_posix()
        if skaler_referans_istisnasi(goreli):
            continue
        if derli.search(_oku(yol)):
            bulunan.append(goreli)
    return bulunan


def referans_kaynagi_ihlalleri(kok: Path = KOK) -> list[str]:
    """Istisnalar (`tests/`, `REFERANS_KAYNAGI_IZINLI_DOSYALAR`) disinda referans kaynagini ya da izi anan dosyalar."""
    derli = re.compile(REFERANS_KAYNAGI_DESENI)
    bulunan = []
    for yol in sorted(y for u in SKALER_REFERANS_UZANTILARI for y in kok.rglob(f"*{u}")):
        goreli = yol.relative_to(kok).as_posix()
        if goreli.startswith("tests/") or goreli in REFERANS_KAYNAGI_IZINLI_DOSYALAR:
            continue
        if derli.search(_oku(yol)):
            bulunan.append(goreli)
    return bulunan


# Takvim izgarasi (RESULTS §14.47; teshis §14.46): sinyal izgarasi yalnizca `pozisyon.hipotez_izgarasi_barlari`ndan
# alinir. Takvimden kurulan 1d izgarasi (`date_range(..., freq="1D")`) yarim ilk / son gunleri ve eksik gunleri kapiya
# verir; on-kayit §2 (satir 40) bu gunleri 1d serisinin disinda tutar. Desen 1d adimli `date_range`i yakalar: `freq`
# "D", "1D", "24h" ya da `Timedelta(days=1)` / `Timedelta("1D")`; arguman icinde bir duzey ic ice parantez (ör.
# `bas.ceil("D")`) desteklenir.
#
# Genel `IZINLI_ALTLAR` muafiyeti bu desene UYGULANMAZ: `analysis/00_veri_denetimi/` de taranir, cunku kuralin
# korudugu dosyalardan biri esitlik betigidir. Muafiyet yalnizca acik dosya adiyla verilir
# (`TAKVIM_IZGARASI_IZINLI_DOSYALAR`); bugun bos (F1 betiklerinin hicbiri deseni kullanmiyor: `rev9_*` ve
# `rev11_uygulama.py` 1d gunlerini `klines.gunluge_cevir`den alir, `a1_olcumu.py` 4h izgarasi kurar). `data/` (serinin
# kendisi ve test onayi) ve `tests/` (sentetik dunyalar) disarida kalir.
# Sinir: `freq` degiskenle verilirse (ör. `freq=ADIM`), `pd.offsets.Day`, `resample("D")` ya da `.floor("D").unique()`
# ile kurulan izgara yakalanmaz.
TAKVIM_IZGARASI_DESENI = (
    r"""date_range\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*?\bfreq\s*=\s*"""
    r"""(?:["']\s*(?:1\s*)?[dD]\s*["']|["']\s*24\s*[hH]\s*["']"""
    r"""|(?:pd\s*\.\s*)?Timedelta\s*\(\s*(?:days\s*=\s*1\s*|["']\s*(?:1\s*)?[dD](?:ays?)?\s*["']\s*)\))"""
)
TAKVIM_IZGARASI_DISARIDA = ("data/", "tests/", ".claude/")
TAKVIM_IZGARASI_IZINLI_DOSYALAR: frozenset[str] = frozenset()


def takvim_izgarasi_ihlalleri(kok: Path = KOK) -> list[str]:
    """`data/`, `tests/` ve `.claude/` disinda, acik muafiyeti olmayan ve takvimden 1d izgarasi kuran .py dosyalari."""
    derli = re.compile(TAKVIM_IZGARASI_DESENI, re.S)
    bulunan = []
    for yol in sorted(kok.rglob("*.py")):
        goreli = yol.relative_to(kok).as_posix()
        if goreli.startswith(TAKVIM_IZGARASI_DISARIDA) or goreli in TAKVIM_IZGARASI_IZINLI_DOSYALAR:
            continue
        if derli.search(_oku(yol)):
            bulunan.append(goreli)
    return bulunan


# Vektorel seri kuruculari (RESULTS §14.48; performans 2b-1): `data.seri_kurucu` analiz kodunda YASAKTIR. Kullananlar
# kapi (P2b-2), testler ve gercek veri deger esitligi betigidir (acik dosya adiyla). Seri kuruculari saf olsa da analiz
# kodunun onlari kapidan bagimsiz cagirmasi, kapinin uygunluk, plan ve funding tamligi kararlarini atlayan ikinci bir
# sinyal yolu acardi. Modulun adi ayirt edici secildi (`seri` Turkce metinde siradan bir kelimedir); desen yalnizca
# `seri_kurucu` adini yakalar. Genel `IZINLI_ALTLAR` muafiyeti UYGULANMAZ: `analysis/00_veri_denetimi/` de taranir.
# Sinir: adi parcalayip `importlib` ile kurulan ice aktarma yakalanmaz.
# F1-K1 (sizinti S-P2b2-2): desen sozcuk sinirina DAYANMAZ; `seri_kurucu` gecen her ad yakalanir (`_seri_kurucu`,
# `seri_kurucu_modulu` ve benzeri takma adlar dahil; `_` sozcuk karakteri oldugu icin `\b` onlari gormuyordu).
SERI_KURUCU_DESENI = r"seri_kurucu"
#
# D-C8 (RESULTS §14.49): `data/` artik toptan muaf DEGILDIR. Plan "yalnizca kapi kullanir" der; `data/` icinde seri
# kurucularini yalnizca kapi modulu (`data/pozisyon.py`) ve modulun kendisi anabilir. Baska bir veri katmani modulu
# (ör. `data/ornekleme.py`) onlari ice aktarirsa kapidan bagimsiz ikinci bir sinyal yolu olur; tarama onu yakalar.
SERI_KURUCU_DISARIDA = ("tests/", ".claude/")
SERI_KURUCU_IZINLI_DOSYALAR: frozenset[str] = frozenset({"data/pozisyon.py", "data/seri_kurucu.py",
                                                         "analysis/00_veri_denetimi/esitlik_seri.py"})
SERI_KURUCU_UZANTILARI = (".py", ".ipynb", ".pyw")


def seri_kurucu_ihlalleri(kok: Path = KOK) -> list[str]:
    """`tests/` ve `.claude/` disinda, acik muafiyeti olmayan ve `seri_kurucu` adini anan dosyalar (`data/` icinde
    yalnizca kapi modulu ve modulun kendisi muaftir; D-C8)."""
    derli = re.compile(SERI_KURUCU_DESENI)
    bulunan = []
    for yol in sorted(y for u in SERI_KURUCU_UZANTILARI for y in kok.rglob(f"*{u}")):
        goreli = yol.relative_to(kok).as_posix()
        if goreli.startswith(SERI_KURUCU_DISARIDA) or goreli in SERI_KURUCU_IZINLI_DOSYALAR:
            continue
        if derli.search(_oku(yol)):
            bulunan.append(goreli)
    return bulunan
