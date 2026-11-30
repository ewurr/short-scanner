"""Sizinti testcisi, P2c-2 turu: dogrulanmis referans kaynagi (`data/referans_kaynagi.py`), dizi izi, iki asamali akis
(`data/olay_kumesi.py`, `pozisyon.K2BitDizisi`, `ornekleme.k2_adaylarini_kur`) ve gercek veri dizi esitligi betigi
(`analysis/00_veri_denetimi/esitlik_dizi.py`).

Amac kodu KIRMAKTIR: gecen test saldirinin yetmedigini, kalan test (ya da `xfail(strict=True)` isaretli test) kodda gercek
bir acik bulundugunu soyler. xfail gerekceleri `S-P2c2-N` numarasiyla baslar; acik kapatilinca test XPASS(strict) verir ve
isaret kaldirilmalidir. Her xfail gerekcesi bulgunun ulasim bicimini (sira disi / kazara / kasitli kod bicimi) yazar.

Mevcut `test_p2c2_*.py` dosyalarindaki saldirilar yinelenmez; burada onlarin DISINDA kalan yuzeyler sinanir:
  - Referans kaynagi: kurulumdan SONRA (yuruyus sirasinda) modul degisimi, modul alt sinifi ve sahte kurucu, kaynak alt sinifi
    ve sarmalayicilari (pytest dikisi KAPALIYKEN), imza alanlarinin karistirilmasi, onay kosusu acikken cagri.
  - Referans onayinin olay kumesi siniflarina ve ornekleme girislerine sokulmasi; dizi izinin sahte degerleri; tarama desenleri.
  - K2BitDizisi: sira haritasi, zamanlar, isaret, kimlik ve imza kopyalama; B grubu sizintisi (her yol; grup kaydi sonradan
    degisirse de); eski donem isareti; bilinmeyen ve taklit sembol adlari.
  - Olay kumesi: gelecege bakis, donem sonrasi bar, KESIF sonrasi veri, t'nin kendi gununun hacmi, ters/karisik sirali veri,
    eksik giris ve cikis barlari, ileri kayma, donem sonu onceligi, ham veriyle capraz dogrulama, S9 donemler arasi K1.
  - Esitlik betigi ciktisi: satirlar, ara kayit JSON, istisna mesajlari ve komut satiri ciktisi olay bilgisi tasimaz.

Sentetik dunya `tests/esitlik_yardimcisi.dunya`dir; gercek onbellek (`cache/`), C1/C2 verisi ve ag kullanilmaz. Onay kumesi
(C2) testleri `tests/onay_yardimcisi.kosu` ile gecici kayda yonlendirilmis SAHTE bir onay kosusu acar (gercek ONAY_KAYDI.md'ye
yazilmaz). Deger, getiri, olay sayisi, pump sayisi ve kosulun dogru oldugu bar sayisi yazdirilmaz ve assert mesajina konmaz.
"""

from __future__ import annotations

import contextlib
import dataclasses
import datetime as dt
import functools
import json
import math
import sys
import types
from contextlib import contextmanager
from dataclasses import replace
from types import MappingProxyType

import numpy as np
import pandas as pd
import pytest

import config
from data import _skaler_referans as ref
from data import dizi, kume_bellegi, olay_kumesi, ornekleme, pencere, pozisyon, sinyal, split
from data import referans_kaynagi as rk
from dizi_yardimcisi import tek_olay
from esitlik_yardimcisi import H4, dunya, sonuc_esit
from kapi_yardimcisi import SENTETIK_DONEMLER, SENTETIK_GRUPLAR, SENTETIK_VERI, veri
from onay_yardimcisi import gecici_kayit, kosu
from ornekleme_yardimcisi import k1_adaylari_kur
from tarama_yardimcisi import KOK, referans_kaynagi_ihlalleri

sys.path.insert(0, str(KOK / "analysis" / "00_veri_denetimi"))
import esitlik_dizi as ed  # noqa: E402
import esitlik_kapi as ek  # noqa: E402

GUN = pd.Timedelta(days=1)
UC_SAAT = dt.timezone(dt.timedelta(hours=3))      # sabit ofset: tz veritabanina bagimli degil
BAS = "2021-01-01"
SON = "2021-07-31 20:00"                          # 212 gun: H2 olaylari olusur (tohum 711; test_p2c2_olay_kumesi)
KUCUK_SON = "2021-03-31 20:00"                    # 90 gun: yalnizca kurulum / reddetme testleri
K2_SON = "2021-05-31 20:00"                       # 151 gun: K2 bitleri (funding 45. gunden sonra) ve eksik barlar
H3_SON = "2021-11-26 20:00"                       # 330 gun: H3 dunyasi (D-B2)


# --- Ortak yardimcilar ------------------------------------------------------------------------------------------------

def _y(hipotez, i=0):
    return dict(sinyal.izgara(hipotez)[i])


def _yk(hipotez, i=0):
    return sinyal.yapilandirma_kimligi(hipotez, _y(hipotez, i))


_DUNYALAR: dict = {}
_B_IKIZLERI: dict = {}
_OLAYLAR: dict = {}
_K2: dict = {}
_ONAYLAR: dict = {}


def _dunya_c(tohum, bas, bitis):
    """Ayni dunyayi testler arasi paylasir (yalnizca OKUNUR; degisiklik her zaman ikiz uzerinde yapilir). Kayit
    `kapi_yardimcisi` global sozluklerinde kalir, bellek onbellekleri her testte temizlenir."""
    anahtar = (tohum, bas, bitis)
    if anahtar not in _DUNYALAR:
        _DUNYALAR[anahtar] = dunya(tohum, bas, bitis)[0]
    return dict(_DUNYALAR[anahtar])


def _b_ikizi(sembol):
    """`sembol`un verisinin AYNISI, B grubunda (KESIF'e girmemeli)."""
    if sembol not in _B_IKIZLERI:
        m, f = SENTETIK_VERI[sembol]
        b, e, fy = SENTETIK_DONEMLER[(sembol, 0)]
        _B_IKIZLERI[sembol] = veri(m.copy(), f.copy(), b, e, ham=True, funding_yok=fy, grup="B")["sembol"]
    return _B_IKIZLERI[sembol]


def _ikiz(kimlik, *, bitis=None, mumlar=None, funding=None, grup="A"):
    """Ayni donemli YENI bir sentetik sembol; cerceveler `mumlar` / `funding` ile degistirilir (kopya uzerinde)."""
    s = kimlik["sembol"]
    m, f = SENTETIK_VERI[s]
    b, e, fy = SENTETIK_DONEMLER[(s, 0)]
    m2, f2 = m.copy(), f.copy()
    if mumlar is not None:
        m2 = mumlar(m2)
    if funding is not None:
        f2 = funding(f2)
    return veri(m2.reset_index(drop=True), f2.reset_index(drop=True), b, e if bitis is None else bitis, ham=True,
                funding_yok=fy, grup=grup)


def _olcek_sonra(sinir, fiyat=3.0, hacim=50.0):
    def f(m):
        sonra = np.asarray(pd.DatetimeIndex(m["open_time"]) > sinir)
        for a in ("open", "high", "low", "close"):
            m.loc[sonra, a] = m.loc[sonra, a] * fiyat
        for a in ("quote_volume", "volume"):
            m.loc[sonra, a] = m.loc[sonra, a] * hacim
        return m

    return f


def _funding_sonra(sinir):
    def f(fr):
        sonra = np.asarray(pd.DatetimeIndex(fr["odeme_zamani"]) > sinir)
        fr.loc[sonra, "oran"] = 0.05
        fr["oran_8h"] = fr["oran"] * 8.0 / fr["aralik_saat"]
        return fr

    return f


def _gunu_olcekle(gun, carpan):
    def f(m):
        z = pd.DatetimeIndex(m["open_time"])
        maske = np.asarray((z >= gun) & (z < gun + GUN))
        for a in ("quote_volume", "volume"):
            m.loc[maske, a] = m.loc[maske, a] * carpan
        return m

    return f


def _barlari_sil(zamanlar):
    sil = list(pd.DatetimeIndex(zamanlar))

    def f(m):
        return m.loc[~pd.DatetimeIndex(m["open_time"]).isin(sil)].reset_index(drop=True)

    return f


def _bitis_sonrasi_bar_ekle(m, adet=40):
    """Donem bitisinden SONRA (dolgu / SETTLED benzeri) asiri fiyat ve hacimli barlar."""
    son = pd.DatetimeIndex(m["open_time"]).max()
    ek_barlar = m.tail(1).loc[m.tail(1).index.repeat(adet)].reset_index(drop=True)
    sira = pd.to_timedelta(np.arange(1, adet + 1) * 4, unit="h")
    ek_barlar["open_time"] = son + sira
    ek_barlar["close_time"] = ek_barlar["open_time"] + H4 - pd.Timedelta(milliseconds=1)
    for a in ("open", "high", "low", "close"):
        ek_barlar[a] = ek_barlar[a] * 10.0
    for a in ("quote_volume", "volume"):
        ek_barlar[a] = ek_barlar[a] * 100.0
    return pd.concat([m, ek_barlar], ignore_index=True)


def _nan_none(x):
    return None if isinstance(x, float) and math.isnan(x) else x


def _alanlar(o):
    """Olayin imza disindaki karsilastirilabilir alanlari (sembol haric: ikizin adi farkli)."""
    p = o.pozisyon
    return (o.zaman, o.capa, p.p0, p.p1, _nan_none(p.funding_toplami), _nan_none(p.gecersizlik_seviyesi),
            p.plan.cikis_ani, p.plan.cikis_turu, p.hipotez, p.yapilandirma, p.rol, p.donem_no, p.kume, p.kuyruk_kismi,
            p.son_esitlik_affi, _nan_none(p.funding_ritmi_saat), p.ritim_sinifi)


def _olaylar_c(kimlik, hipotez):
    """Sembolun olaylari (paylasilir; `Olay` donem isaretine bagli degildir, `SembolOlaylari` baglidir)."""
    anahtar = (kimlik["sembol"], hipotez)
    if anahtar not in _OLAYLAR:
        _OLAYLAR[anahtar] = olay_kumesi.sembol_olaylari(hipotez, _y(hipotez), kume="KESIF",
                                                        sembol=kimlik["sembol"]).olaylar()
    return _OLAYLAR[anahtar]


def _k2_c(kimlik, hipotez):
    anahtar = (kimlik["sembol"], hipotez)
    if anahtar not in _K2:
        d = pozisyon.k2_bit_dizisi(hipotez, _y(hipotez), kume="KESIF", **kimlik)
        _K2[anahtar] = (d.zamanlar(), d.bitler())
    return _K2[anahtar]


def _olaylar(kimlik, hipotez):
    return olay_kumesi.sembol_olaylari(hipotez, _y(hipotez), kume="KESIF", sembol=kimlik["sembol"]).olaylar()


def _hipotez_dunyasi(hipotez):
    return _dunya_c(719, BAS, H3_SON) if hipotez == "H3" else _dunya_c(711, BAS, SON)


def _evren(monkeypatch, semboller):
    """Evren tablosu yalnizca verilen sentetik semboller (tamlik olcutu); gruplar SENTETIK_GRUPLAR'dan CANLI okunur."""
    semboller = set(semboller)

    def kayitlar():
        return (MappingProxyType({k: v for k, v in SENTETIK_DONEMLER.items() if k[0] in semboller}),
                MappingProxyType({s: g for s, g in SENTETIK_GRUPLAR.items() if s in semboller}))

    monkeypatch.setattr(pozisyon, "_kayitlar", kayitlar)


class _SplitVekili:
    """`dizi.split_modulu` / `ornekleme.split_modulu` adina vekil: pytest dikisini (`_pytest_testi`) kapatir."""

    def __init__(self, **degisen):
        self.__dict__.update(degisen)

    def __getattr__(self, ad):
        return getattr(split, ad)


def _pytest_disi(monkeypatch):
    monkeypatch.setattr(dizi, "split_modulu", _SplitVekili(_pytest_testi=lambda: None))
    monkeypatch.setattr(ornekleme, "split_modulu", _SplitVekili(_pytest_testi=lambda: None))


def _ref_kaynaklari(hipotez, kimlik, y=None, modul=ref):
    return rk.referans_kaynaklari(modul, hipotez, _y(hipotez) if y is None else y, kume="KESIF", **kimlik)


def _dizi_cagir(hipotez, kimlik, kosul, karar, zamanlar=None, **ust):
    bar = config.HIPOTEZ_IZGARASI[hipotez]
    bas, bitis, _ = pozisyon.donem_kaydi(kimlik["sembol"], kimlik["donem_no"])
    izgara = (pozisyon.hipotez_izgarasi_barlari(hipotez, kume="KESIF", **kimlik) if zamanlar is None else zamanlar)
    return dizi.olay_dizisi(hipotez, _y(hipotez), izgara, bar, birincil_ufuk=config.BIRINCIL_UFUK[bar], kosul=kosul,
                            karar=karar, kume="KESIF", donem_baslangic=bas, donem_bitis=bitis, **kimlik, **ust)


def _ikili_onay(kimlik):
    """(t, kapi onayi, referans onayi): ayni H2 olay barinda iki ailenin ayni alanli onaylari. Paylasilir."""
    anahtar = kimlik["sembol"]
    if anahtar not in _ONAYLAR:
        y = _y("H2")
        seri = pozisyon.kapi_serisi("H2", y, "olay", kume="KESIF", **kimlik)
        onay = seri.onay_bitleri()
        assert onay.any(), "kurulum: kapi bu dunyada en az bir onay vermeli"
        t = seri.zamanlar()[onay][0]
        kg = pozisyon.karar_kaynagi("H2", y, kume="KESIF", **kimlik)
        _, kr = _ref_kaynaklari("H2", kimlik)
        _ONAYLAR[anahtar] = (t, kg(t, None), kr(t, None))
    return _ONAYLAR[anahtar]


# =====================================================================================================================
# HEDEF 1: referans kaynaginin taklidi
# =====================================================================================================================

@pytest.mark.xfail(strict=True, reason=(
    "S-P2c2-1: referans modulu kaynak KURULDUKTAN SONRA degisirse (giris fonksiyonunun `__code__`i ya da bir modul sabiti) "
    "`ReferansKosulKaynagi.__call__` / `ReferansKararKaynagi.__call__` degisikligi yakalamaz: `_fonksiyon()` her cagrida "
    "yalnizca (1) `sys.modules` kaydini ve (5) giris fonksiyonunun NESNE kimligini (`is`) denetler; `_modulu_dogrula` "
    "(kod nesnesi, sabit, SHA) yalnizca kurulumda ve her dizinin girdi denetiminde calisir. Degisiklik `referans_kaynagi_"
    "dogrula` ile yakalanir (testin kontrol adimi gecer) ama yuruyus SIRASINDA yapilan degisiklik sonraki cagrilarda "
    "sessizce etkili olur; referans karar govdesi degisirse onay yine REFERANS imzasi alir. ULASIM: KASITLI kod bicimi "
    "(modul `__code__` atamasi ya da sabit atamasi; ayni surecte es zamanli kod gerekir). CLAUDE.md 'kararli bir atlatmaya "
    "karsi degil' sinirinin icinde. Oneri: xfail olarak kayitta kalir; ucuz kapatma: `_fonksiyon()` icinde "
    "`fonksiyon.__code__ is kurulumda_alinan_kod` karsilastirmasi (modul sabitleri icin yalnizca dizi basi denetimi kalir)."))
@pytest.mark.parametrize("hedef", ["sinyal_kosulu", "olay_karari", "sabit"])
def test_referans_modulu_kurulumdan_sonra_degisirse_her_cagri_reddedilmeli(hedef, monkeypatch):
    """Tasarim 1.3 'kurulumdan sonra degisen modul'; kararlar A1. Kontrol adimi (dizi basi denetimi) degisikligi yakalar;
    ASIL beklenti yuruyus sirasindaki her cagrinin de yakalamasidir."""
    kimlik = _dunya_c(751, BAS, KUCUK_SON)
    kk, kr = _ref_kaynaklari("H2", kimlik)
    t = pozisyon.hipotez_izgarasi_barlari("H2", kume="KESIF", **kimlik)[100]
    kaynak = kr if hedef == "olay_karari" else kk
    if hedef == "sabit":
        monkeypatch.setattr(ref, "CIKIS_TURLERI", ref.CIKIS_TURLERI + ("x",))
    else:
        def yeni(*a, **k):
            return None

        monkeypatch.setattr(getattr(ref, hedef), "__code__", yeni.__code__)
    with pytest.raises(rk.ReferansDogrulanamadi):
        rk.referans_kaynagi_dogrula(kaynak)            # kontrol: dizi basi denetimi yakalar
    with pytest.raises(rk.ReferansDogrulanamadi):
        kaynak(t, None)                                 # yuruyus: her cagri da yakalamali


def test_referans_modulu_alt_sinif_ve_alisilmadik_nesne_taklidi_reddedilir(monkeypatch):
    """Tasarim 1.3 adim (1): `type(modul) is types.ModuleType`. ModuleType alt sinifi (ayni sozluk, ayni ad, `sys.modules`
    kaydi) ve modul olmayan nesneler (ad, sozluk, sinif, spec, fonksiyon) `TypeError`."""
    kimlik = _dunya_c(751, BAS, KUCUK_SON)

    class AltModul(types.ModuleType):
        pass

    alt = AltModul(rk.REFERANS_ADI)
    alt.__dict__.update({k: v for k, v in vars(ref).items() if k != "__name__"})
    monkeypatch.setitem(sys.modules, rk.REFERANS_ADI, alt)
    with pytest.raises(TypeError, match=r"\(1\)"):
        _ref_kaynaklari("H2", kimlik, modul=alt)
    monkeypatch.setitem(sys.modules, rk.REFERANS_ADI, ref)       # gercek modul kaydi geri (autouse yamalar korunur)
    for sahte in (rk.REFERANS_ADI, vars(ref), MappingProxyType(vars(ref)), type(ref), ref.__spec__,
                  functools.partial(ref.olay_karari), ref.olay_karari, ref.sinyal_kosulu, 0, True, b"data._skaler_referans"):
        with pytest.raises(TypeError, match=r"\(1\)"):
            _ref_kaynaklari("H2", kimlik, modul=sahte)


def test_referans_kaynagi_sahte_moduluyle_dogrudan_kurucu_cagri_ve_dizide_reddedilir():
    """Tasarim 1.3: `ReferansKararKaynagi` kurucusu modulu dogrulamaz (gizli belirtec gerekir); sahte bir modulun
    `olay_karari`si REFERANS imzasi alabilmesin diye cagri ve dizi girdi denetimi modulu yeniden denetler (adim 1 ve 5)."""
    kimlik = _dunya_c(751, BAS, KUCUK_SON)
    kk, kr = _ref_kaynaklari("H2", kimlik)
    t = pozisyon.hipotez_izgarasi_barlari("H2", kume="KESIF", **kimlik)[100]
    sahte = types.ModuleType(rk.REFERANS_ADI)
    sahte.olay_karari = lambda *a, **k: (_ for _ in ()).throw(AssertionError("sahte modulun karari calismamali"))
    sahte.sinyal_kosulu = lambda *a, **k: True
    sk = rk.ReferansKosulKaynagi(pozisyon._KAYNAK_GIZLI, kk.kimlik, kk._yapilandirma(), sahte)
    sr = rk.ReferansKararKaynagi(pozisyon._KAYNAK_GIZLI, kr.kimlik, kr._yapilandirma(), sahte)
    for kaynak in (sk, sr):
        with pytest.raises(TypeError, match=r"\(1\)"):
            rk.referans_kaynagi_dogrula(kaynak)
    with pytest.raises(TypeError, match=r"\(5\)"):
        sr(t, None)
    with pytest.raises(TypeError, match=r"\(5\)"):
        sk(t, None)
    with pytest.raises(TypeError):
        _dizi_cagir("H2", kimlik, sk, sr)


def test_referans_kaynak_alt_sinifi_ve_sarmalayicilari_pytest_dikisi_kapaliyken_dizide_reddedilir(monkeypatch):
    """Kararlar D (aile kurali), P2c-1 A1: pytest disinda dizi YALNIZCA imzali kaynak ailelerini kabul eder. Referans
    kaynaginin alt sinifi, `partial`, baglanmis `__call__`, lambda ve karisik ciftler `TypeError` (yuruyustan once)."""
    kimlik = _dunya_c(751, BAS, KUCUK_SON)
    kk, kr = _ref_kaynaklari("H2", kimlik)

    class SahteKosul(rk.ReferansKosulKaynagi):
        def __call__(self, t, capa):
            return True

    class SahteKarar(rk.ReferansKararKaynagi):
        def __call__(self, t, capa):
            raise pencere.OlayOlusmaz("sahte")

    sk = SahteKosul(pozisyon._KAYNAK_GIZLI, kk.kimlik, kk._yapilandirma(), ref)
    sr = SahteKarar(pozisyon._KAYNAK_GIZLI, kr.kimlik, kr._yapilandirma(), ref)
    _pytest_disi(monkeypatch)
    zam = pozisyon.hipotez_izgarasi_barlari("H2", kume="KESIF", **kimlik)
    ciftler = [(sk, kr), (kk, sr), (sk, sr), (functools.partial(kk), kr), (kk, functools.partial(kr)),
               (kk.__call__, kr.__call__), (lambda t, c: kk(t, c), lambda t, c: kr(t, c)), (kk, lambda t, c: None),
               (lambda t, c: False, kr)]
    for kosul, karar in ciftler:
        with pytest.raises(TypeError, match="olmali"):
            _dizi_cagir("H2", kimlik, kosul, karar, zam)


def test_referans_onayi_alan_degisimi_alt_sinif_ve_kopyalarla_kapi_tarafina_gecemez():
    """Tasarim 1.2 (b); kararlar A2: referans onayinin HERHANGI bir alani degisirse iki imza da tutmaz (dizi de reddeder);
    `OnaylanmisPozisyon` alt sinifi referans imzasini tasisa da `type(p) is` denetimi onu referans saymaz; onayin
    kopyasi (`copy`, `deepcopy`) da `pozisyon.onay_dogrula`dan gecemez."""
    kimlik = _dunya_c(711, BAS, SON)
    t, p_gate, p_ref = _ikili_onay(kimlik)
    assert sonuc_esit(p_gate, p_ref) and p_gate._imza != p_ref._imza
    degisimler = {"sembol": "BASKAUSDT", "donem_no": 1, "hipotez": "H1", "yapilandirma": "H2:phi=0.0003,k=9", "rol": "K2",
                  "kume": "C2", "p0": p_ref.p0 * 2.0, "p1": p_ref.p1 * 1.5, "funding_toplami": p_ref.funding_toplami + 1.0,
                  "capa": pd.Timestamp("2021-02-01", tz="UTC"), "_imza": 0}
    for alan, deger in degisimler.items():
        with pytest.raises(ValueError):
            rk.dizi_onayi_dogrula(replace(p_ref, **{alan: deger}))

    class Alt(pozisyon.OnaylanmisPozisyon):
        pass

    alan_degerleri = {f.name: getattr(p_ref, f.name) for f in dataclasses.fields(p_ref)}
    alt = Alt(**alan_degerleri)
    assert not rk.referans_imzali(alt)
    with pytest.raises(ValueError):
        rk.dizi_onayi_dogrula(alt)
    import copy

    for kopya in (copy.copy(p_ref), copy.deepcopy(p_ref)):
        rk.dizi_onayi_dogrula(kopya)                       # ayni alanlar, ayni imza: dizi icin gecerli
        with pytest.raises(ValueError):
            pozisyon.onay_dogrula(kopya)                   # ama getiri tarafi icin hicbir zaman


def test_referans_kaynagi_acik_onay_kosusunda_kurulamaz_ve_onceden_kurulan_cagrilamaz(tmp_path):
    """On-kayit §3: acik bir onay kosusu varken baska hicbir (hipotez, kume) pozisyonu, KESIF dahil, olusmaz. Referans
    kaynagi KESIF'te kurulur ama acik (H2, C2) kosusu icinde ne kurulabilir ne de onceden kurulmus kaynak cagrilabilir."""
    yol = tmp_path / "onay_gecici.md"
    yol.write_text("bas\n", encoding="utf-8")
    gecici_kayit(yol)
    kimlik = _dunya_c(751, BAS, KUCUK_SON)
    kk, kr = _ref_kaynaklari("H2", kimlik)
    t = pozisyon.hipotez_izgarasi_barlari("H2", kume="KESIF", **kimlik)[100]
    with kosu("H2", "C2"):
        for f in (lambda: kk(t, None), lambda: kr(t, None), lambda: _ref_kaynaklari("H2", kimlik)):
            with pytest.raises((split.OnayGerekli, pozisyon.SeriEskidi)):
                f()
    assert yol.read_text(encoding="utf-8").startswith("bas\n")


# =====================================================================================================================
# HEDEF 2: referans / keyfi kaynakla dizi, olay kumesi siniflari, iz, tarama
# =====================================================================================================================

def test_referans_onayli_olay_olay_kumesi_siniflarina_ve_ornekleme_girislerine_sokulamaz(monkeypatch):
    """Kararlar A2 (cikis kapali): referans imzali onayin `Olay`i, ELLE (gizli belirtecle) kurulmus bir `SembolOlaylari`
    icine konsa bile `olaylar()` okumasinda, `kume_olaylari`nda ve K2 ayiklamasinda reddedilir; `adaylari_kur` onayi kabul
    etmez. Savunma derinligi: tuketici siniflar kendi imzalari yetmezse `dizi.olay_dogrula`ya basvurur."""
    kimlik = _dunya_c(711, BAS, SON)
    s = kimlik["sembol"]
    t, _, p_ref = _ikili_onay(kimlik)
    olay = dizi._olay_kur(t, None, p_ref)
    _evren(monkeypatch, [s])
    d = olay_kumesi.SembolOlaylari(olay_kumesi._KUME_GIZLI, ("H2", _yk("H2"), "KESIF", s),
                                   pozisyon.donem_numaralari(s, "KESIF"), (olay,), kume_bellegi.donem_isareti())
    with pytest.raises(ValueError):
        d.olaylar()
    with pytest.raises(ValueError):
        olay_kumesi.kume_olaylari([d])
    adaylar = ornekleme.adaylari_kur((), rol="K2", hipotez="H2", yapilandirma=_yk("H2"), kume="KESIF", bar_zamani=t)
    with pytest.raises(ValueError):
        ornekleme.k2_adaylari(adaylar, [olay], olay_sembolu=s)
    with pytest.raises(ValueError):
        ornekleme.adaylari_kur([p_ref], rol="K2", hipotez="H2", yapilandirma=_yk("H2"), kume="KESIF")


@pytest.mark.parametrize("deger", [False, 0, "", (), [], {}, object(), dizi.DiziIzi])
@pytest.mark.parametrize("pytest_disi", [False, True])
def test_dizi_izi_falsy_ya_da_sahte_degerler_reddedilir(deger, pytest_disi, monkeypatch):
    """Kararlar A4: `iz` yalnizca `type(iz) is DiziIzi`; `None` disindaki her deger (sahte, falsy, sinifin kendisi) `TypeError`.
    Pytest dikisi kapaliyken de ayni."""
    kimlik = _dunya_c(751, BAS, KUCUK_SON)
    kk = pozisyon.kosul_kaynagi("H2", _y("H2"), kume="KESIF", **kimlik)
    kr = pozisyon.karar_kaynagi("H2", _y("H2"), kume="KESIF", **kimlik)
    if pytest_disi:
        _pytest_disi(monkeypatch)
    with pytest.raises(TypeError, match="DiziIzi"):
        _dizi_cagir("H2", kimlik, kk, kr, iz=deger)


def test_tarama_referans_ve_iz_adlari_defter_pyw_unicode_ve_alt_dizinde_de_yakalanir(tmp_path):
    """Kararlar A1/A4 taramasi: `.ipynb`, `.pyw`, tam genislikli (NFKC) yazim, `tests/` ile BASLAYAN ama kok olmayan dizin
    (`study/tests/`), izinli dosyanin YAKIN ADLI kopyasi ve baska `data/` modulu yakalanir; yalnizca acik izinli dosyalar ve
    kok `tests/` muaftir."""
    ihlalli = {
        "events/a.ipynb": '{"cells": [{"source": ["z = dizi.DiziIzi()"]}]}',
        "study/b.pyw": "from data import referans_kaynagi\n",
        "analysis/h1/c.py": "x = dizi." + "".join(map(chr, (0xFF24, 0xFF49, 0xFF5A, 0xFF49, 0xFF29, 0xFF5A, 0xFF49))) + "()\n",
        "study/tests/d.py": "rk.dizi_onayi_dogrula(p)\n",
        "analysis/00_veri_denetimi/esitlik_dizi_kopya.py": "dizi.referans_modulu\n",
        "data/yeni_modul.py": "x = ReferansKosulKaynagi\n",
    }
    temiz = {
        "tests/x.py": "from data import referans_kaynagi\n",
        "data/referans_kaynagi.py": "class ReferansKosulKaynagi: ...\n",
        "data/dizi.py": "from data import referans_kaynagi as referans_modulu\n",
        "analysis/00_veri_denetimi/esitlik_dizi.py": "dizi.DiziIzi()\n",
    }
    for ad, metin in {**ihlalli, **temiz}.items():
        yol = tmp_path / ad
        yol.parent.mkdir(parents=True, exist_ok=True)
        yol.write_text(metin, encoding="utf-8")
    assert sorted(referans_kaynagi_ihlalleri(tmp_path)) == sorted(ihlalli)


class _KumeAlt(str):
    """`str` alt sinifi: `==` ve `in` testlerinde gercek kume adi gibi davranir ama `type(x) is str` degildir."""


def test_str_alt_sinifi_kume_adi_yeni_yollarda_reddedilir():
    """`pozisyon.kume_sinirlari` 'tam str' ister (alt sinif `__eq__` ile yalan soyleyebilir). Yeni akis yollari ayni
    ilkeye uymali: K2 bit dizisi, olay kumesi ve K2 adayligi str alt sinifi kume adini reddeder."""
    kimlik = _dunya_c(751, BAS, KUCUK_SON)
    alt = _KumeAlt("KESIF")
    assert alt == "KESIF" and "KESIF" == alt
    with pytest.raises(TypeError):
        pozisyon.k2_bit_dizisi("H2", _y("H2"), kume=alt, **kimlik)
    with pytest.raises(TypeError):
        olay_kumesi.sembol_olaylari("H2", _y("H2"), kume=alt, sembol=kimlik["sembol"])
    with pytest.raises(TypeError):
        pozisyon.kume_donemleri(alt)
    with pytest.raises(TypeError):
        ornekleme.k2_adaylarini_kur([], bar_zamani=pd.Timestamp("2021-03-01", tz="UTC"), hipotez="H2",
                                    yapilandirma=_y("H2"), kume=alt)


@pytest.mark.xfail(strict=True, reason=(
    "S-P2c2-5: `ornekleme._kume_dogrula` `isinstance(kume, str)` kullanir; `adaylari_kur` (bos aday kumesi yolu) `str` alt "
    "sinifi bir kume adini kabul eder ve `Adaylar.kume` olarak imzalayip tasir. `pozisyon.kume_sinirlari` ayni durumda "
    "`type(kume) is str` ister (alt sinif `__eq__` ile yalan soyleyebilir); iki yer tutarsiz. Alt sinif `__eq__`i her zaman "
    "True donerse `_olaylari_dogrula` kume karsilastirmasi (demet esitligi) baska kumenin olayini da gecirir. ULASIM: "
    "KASITLI kod bicimi (str alt sinifi). ONCEDEN VAR (P2c-2 diff'i disinda); `k2_adaylarini_kur` asagi akista "
    "`kume_donemleri` ile reddeder (yukaridaki test gecer). Oneri: xfail olarak kayitta kalir; ucuz kapatma: "
    "`_kume_dogrula`da `type(kume) is not str`."))
def test_adaylari_kur_str_alt_sinifi_kume_adini_reddetmeli():
    """On-kayit §3 / CLAUDE.md §5 (kume sinirlari cagirandan alinmaz): kume adi tam `str` olmali."""
    with pytest.raises((TypeError, ValueError)):
        ornekleme.adaylari_kur((), rol="K2", hipotez="H2", yapilandirma=_yk("H2"), kume=_KumeAlt("KESIF"),
                               bar_zamani=pd.Timestamp("2021-03-01", tz="UTC"))


# =====================================================================================================================
# HEDEF 3: K2BitDizisi manipulasyonu
# =====================================================================================================================

@pytest.fixture
def k2_dunyasi(monkeypatch):
    """Iki A sembolu ve ilkinin verisinin AYNISI olan B ikizi; evren yalnizca bu uc sembol."""
    a = [_dunya_c(t, BAS, K2_SON)["sembol"] for t in (731, 732)]
    b = _b_ikizi(a[0])
    _evren(monkeypatch, a + [b])
    return a, b


def _bit_dizileri(semboller, hipotez="H2", i=0):
    return [pozisyon.k2_bit_dizisi(hipotez, _y(hipotez, i), kume="KESIF", sembol=s, donem_no=no)
            for s in semboller for no in pozisyon.donem_numaralari(s, "KESIF")]


def _bitli_zaman(d):
    z, b = d.zamanlar(), d.bitler()
    assert b.any(), "kurulum: dizide biti 1 olan bar olmali"
    secili = z[b]
    return secili[len(secili) // 2]


def _tek_dizi(k2_dunyasi):
    (a0, _), _ = k2_dunyasi
    return pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", sembol=a0, donem_no=0)


def test_k2_bit_dizisi_sira_haritasi_kaydirilirsa_okuma_reddedilir(k2_dunyasi):
    """Plan v3 G9: `bit(t)` sira haritasindaki indeksin zamanini ayrica dogrular; harita bir satir kaydirilirsa baska
    satirin biti okunamaz."""
    d = _tek_dizi(k2_dunyasi)
    z = d.zamanlar()
    ns = [int(x.value) for x in z]
    n = len(ns)
    object.__setattr__(d, "_K2BitDizisi__sira", MappingProxyType({ns[i]: (i + 1) % n for i in range(n)}))
    with pytest.raises(ValueError, match="sira"):
        d.bit(z[0])
    with pytest.raises(ValueError, match="sira"):
        d.bit(z[n // 2])


def test_k2_bit_dizisi_zamanlar_ve_sira_birlikte_kaydirilirsa_bit_ve_bitler_reddedilir(k2_dunyasi):
    """Plan v3 G9: her satirin imzasi (kimlik, isaret, ZAMAN, bit) baglar; zaman ekseni sira haritasiyla birlikte kaydirilsa
    bile `bit` ve `bitler` imza hatasi verir."""
    d = _tek_dizi(k2_dunyasi)
    z = d.zamanlar()
    kayik = tuple(int(x.value) + int(H4.value) for x in z)
    object.__setattr__(d, "_K2BitDizisi__zamanlar", kayik)
    object.__setattr__(d, "_K2BitDizisi__sira", MappingProxyType({v: i for i, v in enumerate(kayik)}))
    with pytest.raises(ValueError, match="imza"):
        d.bit(z[0] + H4)
    with pytest.raises(ValueError, match="imza"):
        d.bitler()


@pytest.mark.xfail(strict=True, reason=(
    "S-P2c2-2: `K2BitDizisi.zamanlar()` yalnizca erisim denetimi (`_denetle`) yapar; satir imzalarini denetlemez. "
    "`__zamanlar` degistirilirse `bit` ve `bitler` imza hatasi verir ama `zamanlar()` kaydirilmis zaman eksenini sessizce "
    "dondurur. Sinifin belgesi 'her okuma ... okunan satirin imzasindan gecer' der; `zamanlar()` bunun istisnasi. Adaylik "
    "karari `bit` / `bitler` yolundan gectigi icin pratik etki yok (k2_bitleri `bitler()`i once cagirir). ULASIM: KASITLI kod "
    "bicimi (ozel slot + object.__setattr__). Oneri: xfail olarak kayitta kalir; ucuz kapatma: `zamanlar()` icinde "
    "`_bit(i)` dongusu yerine zaman imzasi toplami ya da belgeyi daraltmak."))
def test_k2_bit_dizisi_zamanlar_okumasi_kaydirilmis_zaman_eksenini_reddetmeli(k2_dunyasi):
    d = _tek_dizi(k2_dunyasi)
    z = d.zamanlar()
    kayik = tuple(int(x.value) + int(H4.value) for x in z)
    object.__setattr__(d, "_K2BitDizisi__zamanlar", kayik)
    object.__setattr__(d, "_K2BitDizisi__sira", MappingProxyType({v: i for i, v in enumerate(kayik)}))
    with pytest.raises(ValueError):
        d.zamanlar()


def test_k2_bit_dizisi_isareti_elle_guncellenirse_satir_ve_kimlik_imzasi_reddeder(k2_dunyasi):
    """G11 donem isareti: kosu acilisi/kapanisi sonrasi eski dizi okunamaz; isaret alani yeni degere ELLE cekilse bile satir
    imzalari (isareti baglar) ve kimlik imzasi tutmaz."""
    d = _tek_dizi(k2_dunyasi)
    t = d.zamanlar()[200]
    kume_bellegi.temizle()
    with pytest.raises(pozisyon.SeriEskidi):
        d.bit(t)
    object.__setattr__(d, "_K2BitDizisi__isaret", kume_bellegi.donem_isareti())
    with pytest.raises(ValueError):
        d.bit(t)
    with pytest.raises(ValueError):
        d.bitler()
    with pytest.raises(ValueError):
        pozisyon.k2_bit_dogrula(d)


def test_k2_bit_dizisi_baska_sembolun_kimligi_ve_imzasi_kopyalansa_okuma_havuzda_reddedilir(k2_dunyasi):
    """G9: A1'in bitleri, A2'nin kimligi ve kimlik imzasi kopyalanarak A2 olarak sunulur. Kimlik imzasi (kimlik, isaret,
    uzunluk) gecer; ama satir imzalari A1 kimligiyle kurulmustur: havuz olusturulurken okuma `ValueError`."""
    (a0, a1), _ = k2_dunyasi
    y = _y("H2")
    d0, d1 = _bit_dizileri([a0, a1])
    kopya = pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=a0, donem_no=0)
    object.__setattr__(kopya, "_K2BitDizisi__kimlik", d1.kimlik)
    object.__setattr__(kopya, "_K2BitDizisi__imza", d1._K2BitDizisi__imza)
    assert len(kopya.zamanlar()) == len(d1.zamanlar()), "kurulum: kimlik imzasi uzunlugu baglar"
    t = d1.zamanlar()[200]
    with pytest.raises(ValueError, match="imza"):
        kopya.bit(t)
    with pytest.raises(ValueError):
        ornekleme.k2_adaylarini_kur([d0, kopya], bar_zamani=t, hipotez="H2", yapilandirma=y, kume="KESIF")


@pytest.mark.xfail(strict=True, reason=(
    "S-P2c2-3: K2BitDizisi satir biti VE satir imzasi birlikte degistirilirse (`__bitler`, `__imzalar`; imza "
    "`pozisyon._satir_imzasi` ve modul seviyesi `_SERI_GIZLI` ile yeniden hesaplanir) `bit(t)` sahte biti sessizce doner. "
    "Imza gizliligi yalnizca dikkatsiz degisiklige karsi korur (KapiSerisi / KosulSerisi ile ayni tutum; S-P2c1-1). ULASIM: "
    "KASITLI kod bicimi (ozel ad + object.__setattr__ + gizli belirtece erisim). Oneri: xfail olarak kayitta kalir."))
def test_k2_bit_dizisi_bit_ve_imza_birlikte_yeniden_hesaplanirsa_okuma_reddedilmeli(k2_dunyasi):
    d = _tek_dizi(k2_dunyasi)
    z = d.zamanlar()
    i = 300
    ns = d._K2BitDizisi__zamanlar
    bitler = list(d._K2BitDizisi__bitler)
    yeni = not bitler[i]
    bitler[i] = yeni
    imzalar = list(d._K2BitDizisi__imzalar)
    imzalar[i] = pozisyon._satir_imzasi(d.kimlik, d._K2BitDizisi__isaret, ns[i], yeni)
    object.__setattr__(d, "_K2BitDizisi__bitler", tuple(bitler))
    object.__setattr__(d, "_K2BitDizisi__imzalar", tuple(imzalar))
    with pytest.raises(Exception):
        d.bit(z[i])


def test_k2_havuzu_ve_kontrol_pozisyonu_eski_donem_isaretli_dizilerle_kurulamaz(k2_dunyasi):
    """Plan v3 G11 / CLAUDE.md §5: kosu acilisi ve kapanisi bellek kopyalarini gecersiz kilar. Eski isaretli bit
    dizileriyle ne aday kumesi ne kontrol pozisyonu kurulur; yeniden kurulan diziler calisir."""
    (a0, a1), _ = k2_dunyasi
    y = _y("H2")
    diziler = _bit_dizileri([a0, a1])
    t = _bitli_zaman(diziler[1])
    ort = dict(bar_zamani=t, hipotez="H2", yapilandirma=y, kume="KESIF")
    adaylar = ornekleme.k2_adaylarini_kur(diziler, **ort)
    elenmis = ornekleme.k2_adaylari(adaylar, [], olay_sembolu=a0)
    havuz = ornekleme.ornekle(elenmis, olay=tek_olay(t, hipotez="H2", sembol=a0, donem_no=0))
    kume_bellegi.temizle()
    with pytest.raises(pozisyon.SeriEskidi):
        ornekleme.k2_adaylarini_kur(diziler, **ort)
    with pytest.raises(pozisyon.SeriEskidi):
        ornekleme.k2_kontrol_pozisyonlari(havuz, diziler)
    assert ornekleme.k2_adaylarini_kur(_bit_dizileri([a0, a1]), **ort) == adaylar


def test_k2_havuzu_B_grubu_dizisi_ekleme_ve_yer_degistirme_reddedilir(k2_dunyasi):
    """On-kayit §3 (KESIF yalnizca A) ve §6 K2 'diger coinlerden': A grubuyla AYNI veriye sahip B ikizinin satirsiz dizisi
    havuza (i) ek olarak, (ii) bir A dizisinin yerine, (iii) tek basina verilemez; temel havuz B'yi icermez."""
    (a0, a1), b = k2_dunyasi
    y = _y("H2")
    diziler = _bit_dizileri([a0, a1])
    b_dizisi = pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=b, donem_no=0)
    assert len(b_dizisi.zamanlar()) == 0
    t = _bitli_zaman(diziler[0])
    ort = dict(bar_zamani=t, hipotez="H2", yapilandirma=y, kume="KESIF")
    temel = ornekleme.k2_adaylarini_kur(diziler, **ort)
    assert a0 in temel.ogeler and b not in temel.ogeler
    for kotu in (diziler + [b_dizisi], [diziler[0], b_dizisi], [b_dizisi], [b_dizisi] + diziler):
        with pytest.raises(ValueError):
            ornekleme.k2_adaylarini_kur(kotu, **ort)


def test_k2_havuzu_sembol_grubu_A_dan_B_ye_degisirse_dizi_okunamaz_ve_havuz_kurulamaz(k2_dunyasi):
    """G11 / on-kayit §3: erisim denetimi her okumada grup uyeligini yeniden sorar; grup kaydi kurulumdan sonra B'ye
    donerse onceden kurulmus dizi hicbir yoldan bit vermez ve havuz kurulamaz."""
    (a0, a1), _ = k2_dunyasi
    y = _y("H2")
    diziler = _bit_dizileri([a0, a1])
    t = _bitli_zaman(diziler[1])
    ort = dict(bar_zamani=t, hipotez="H2", yapilandirma=y, kume="KESIF")
    eski = SENTETIK_GRUPLAR[a1]
    SENTETIK_GRUPLAR[a1] = "B"
    try:
        with pytest.raises(ValueError):
            diziler[1].bit(t)
        with pytest.raises(ValueError):
            diziler[1].bitler()
        with pytest.raises(ValueError):
            pozisyon.k2_bit_dogrula(diziler[1])
        with pytest.raises(ValueError):
            ornekleme.k2_adaylarini_kur(diziler, **ort)
    finally:
        SENTETIK_GRUPLAR[a1] = eski


@pytest.mark.xfail(strict=True, reason=(
    "S-P2c2-4: B grubundayken kurulan (satirsiz, `grup_disi=True`) dizi, grup kaydi sonradan A'ya donerse `k2_bit_dogrula`dan "
    "ve `_bit_dizileri_dogrula` tamlik denetiminden gecer ve sembolun yerini tutar: sembol K2 havuzundan SESSIZCE duser "
    "(bit her t icin 0). `_denetle` grup_disi dizide grup denetimini atlar; grubun hala kume disinda oldugunu yeniden "
    "sormaz. Bu B'nin havuza girmesi DEGIL, A'nin havuzdan dusmesidir; yine de havuz yonunu degistirir. ULASIM: KASITLI "
    "kod bicimi (grup tablosu calisma aninda degismeden ulasilamaz; `split.csv` kilitli ve `_kayitlar` onbellekli). Oneri: "
    "xfail olarak kayitta kalir; ucuz kapatma: `_denetle`de grup_disi dizi icin `grup_dogrula`nin HALA ValueError "
    "verdigini dogrulamak."))
def test_k2_havuzu_eski_grup_disi_dizi_artik_gruba_giren_sembolun_yerine_gecemez(k2_dunyasi):
    (a0, a1), b = k2_dunyasi
    y = _y("H2")
    diziler = _bit_dizileri([a0, a1])
    b_dizisi = pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=b, donem_no=0)
    t = _bitli_zaman(diziler[0])
    ort = dict(bar_zamani=t, hipotez="H2", yapilandirma=y, kume="KESIF")
    SENTETIK_GRUPLAR[b] = "A"
    try:
        with pytest.raises(ValueError):
            ornekleme.k2_adaylarini_kur(diziler + [b_dizisi], **ort)
    finally:
        SENTETIK_GRUPLAR[b] = "B"


def test_k2_bit_dizisi_bilinmeyen_ve_taklit_sembol_ve_donem_adlari_sessizce_sifir_vermez(k2_dunyasi):
    """On-kayit §2 / §3: tabloda olmayan, bicimi taklit eden ya da `str` olmayan sembol adi, B grubundaki gibi 'bos satir'
    donmez; `k2_bit_dizisi` ve `k2_bitleri` acik hata verir (ValueError: tabloda yok; TypeError: tur)."""
    (a0, _), _ = k2_dunyasi
    y = _y("H2")
    zam = pd.DatetimeIndex([pd.Timestamp("2021-03-01", tz="UTC")])

    class AltStr(str):
        pass

    for ad in (a0.lower(), a0 + " ", a0 + chr(0x200B), "YOKUSDT", ""):
        with pytest.raises(ValueError):
            pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=ad, donem_no=0)
        with pytest.raises(ValueError):
            pozisyon.k2_bitleri("H2", y, kume="KESIF", sembol=ad, donem_no=0, zamanlar=zam)
    for ad in (AltStr(a0), None, 7, b"x"):
        with pytest.raises(TypeError):
            pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=ad, donem_no=0)
        with pytest.raises(TypeError):
            pozisyon.k2_bitleri("H2", y, kume="KESIF", sembol=ad, donem_no=0, zamanlar=zam)
    for no, hata in ((True, TypeError), (0.0, TypeError), ("0", TypeError), (99, ValueError), (-1, ValueError)):
        with pytest.raises(hata):
            pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=a0, donem_no=no)


def test_B_grubu_sembol_icin_kapi_serisi_ve_k2_aday_pozisyonu_kurulamaz(k2_dunyasi):
    """On-kayit §3: KESIF'e B grubundan coin sizamaz. `kapi_serisi` her rolde ve `k2_aday_pozisyonu` B ikizinde ValueError
    (yalnizca `k2_bitleri` / `k2_bit_dizisi` acik grup denetimiyle satirsiz 0 doner; nesne kurulamaz)."""
    _, b = k2_dunyasi
    y = _y("H2")
    for rol in ("olay", "K1", "K2"):
        with pytest.raises(ValueError):
            pozisyon.kapi_serisi("H2", y, rol, kume="KESIF", sembol=b, donem_no=0)
    with pytest.raises(ValueError):
        pozisyon.k2_aday_pozisyonu("H2", y, kume="KESIF", sembol=b, donem_no=0,
                                   t=pd.Timestamp("2021-03-01", tz="UTC"))
    with pytest.raises(ValueError):
        olay_kumesi.sembol_olaylari("H2", y, kume="KESIF", sembol=b)


def test_k2_havuzu_baska_hipotez_ve_tekrarli_dizi_yerine_konamaz(k2_dunyasi):
    """On-kayit §6 rev.11 (havuzlar yapilandirma basinadir): A2'nin H2 dizisinin yerine ayni sembolun H1 dizisi ya da A1'in
    ikinci kopyasi konursa `ValueError`."""
    (a0, a1), _ = k2_dunyasi
    y = _y("H2")
    d0, d1 = _bit_dizileri([a0, a1])
    h1 = pozisyon.k2_bit_dizisi("H1", _y("H1"), kume="KESIF", sembol=a1, donem_no=0)
    t = _bitli_zaman(d0)
    ort = dict(bar_zamani=t, hipotez="H2", yapilandirma=y, kume="KESIF")
    d0_kopya = pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=a0, donem_no=0)
    for kotu in ([d0, h1], [d0, d0_kopya], [d0, d0_kopya, d1]):
        with pytest.raises(ValueError):
            ornekleme.k2_adaylarini_kur(kotu, **ort)
    ornekleme.k2_adaylarini_kur([d0, d1], **ort)           # kontrol: dogru liste calisir


def test_k2_bit_dizisi_eksik_barlar_izgarada_degildir_ve_biti_sifirdir(k2_dunyasi):
    """On-kayit §2 satir 40 (bar duzeyli mevcutluk): donem ici eksik barlar (3 gunluk bosluk, tek bar) K2 izgarasinda yer
    almaz; bit(t) 0'dir ve `k2_bitleri` ayni sonucu verir."""
    (a0, _), _ = k2_dunyasi
    y = _y("H2")
    d = pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=a0, donem_no=0)
    m, _f = SENTETIK_VERI[a0]
    bas, bitis, _ = SENTETIK_DONEMLER[(a0, 0)]
    eksik = pd.date_range(bas, bitis, freq=H4).difference(pd.DatetimeIndex(m["open_time"]))
    assert len(eksik) > 0, "kurulum: dunyada eksik bar olmali"
    assert not d.zamanlar().isin(eksik).any()
    assert [d.bit(t) for t in eksik] == [False] * len(eksik)
    assert not pozisyon.k2_bitleri("H2", y, kume="KESIF", sembol=a0, donem_no=0, zamanlar=eksik).any()


def test_k2_bitleri_zaman_dilimi_ve_diziyle_ayni_sonuc_naif_zaman_reddedilir(k2_dunyasi):
    """CLAUDE.md §5 (tum zaman damgalari UTC): UTC disi ofsetli ayni anlar ayni bitleri verir; saat dilimsiz dizi `TypeError`
    (sessiz 0 degil)."""
    (a0, _), _ = k2_dunyasi
    y = _y("H2")
    d = pozisyon.k2_bit_dizisi("H2", y, kume="KESIF", sembol=a0, donem_no=0)
    z = d.zamanlar()
    kimlik = dict(sembol=a0, donem_no=0)
    utc = pozisyon.k2_bitleri("H2", y, kume="KESIF", **kimlik, zamanlar=z)
    ist = pozisyon.k2_bitleri("H2", y, kume="KESIF", **kimlik, zamanlar=z.tz_convert(UC_SAAT))
    assert utc.tolist() == ist.tolist() == d.bitler().tolist()
    with pytest.raises(TypeError):
        pozisyon.k2_bitleri("H2", y, kume="KESIF", **kimlik, zamanlar=z.tz_localize(None))


def _iki_donemli(monkeypatch, tohum1, son1, tohum2, bas2, son2):
    """Tek sembol, iki listeleme donemi (iki dunyanin birlesimi). Her cagri YENI semboller kurar (paylasilmaz)."""
    k1, _ = dunya(tohum1, BAS, son1)
    k2, _ = dunya(tohum2, bas2, son2)
    s = k1["sembol"]
    m1, f1 = SENTETIK_VERI[s]
    m2, f2 = SENTETIK_VERI[k2["sembol"]]
    f1 = f1.loc[f1["odeme_zamani"] < f2["odeme_zamani"].iloc[0]]
    SENTETIK_VERI[s] = (pd.concat([m1, m2], ignore_index=True), pd.concat([f1, f2], ignore_index=True))
    SENTETIK_DONEMLER[(s, 1)] = SENTETIK_DONEMLER[(k2["sembol"], 0)]
    _evren(monkeypatch, [s])
    return s


def test_k2_havuzu_iki_donemli_sembolde_eksik_ya_da_yer_degistirmis_donem_dizisi_reddedilir(monkeypatch):
    """On-kayit §2 'Listeleme donemi' / §6: sembolun BUTUN donemlerinin dizisi gerekir. Ikinci donemin dizisi eksik ya da
    birinci donemin dizisi iki kez verilirse sembol havuzdan sessizce dusmez: `ValueError`."""
    s = _iki_donemli(monkeypatch, 741, "2021-05-31 20:00", 742, "2021-06-10", "2021-10-31 20:00")
    y = _y("H2")
    d0, d1 = _bit_dizileri([s])
    assert (d0.kimlik[3], d1.kimlik[3]) == (0, 1)
    t = _bitli_zaman(d1)
    ort = dict(bar_zamani=t, hipotez="H2", yapilandirma=y, kume="KESIF")
    assert s in ornekleme.k2_adaylarini_kur([d0, d1], **ort).ogeler
    for kotu in ([d0], [d1], [d0, d0], [d1, d1], []):
        with pytest.raises(ValueError):
            ornekleme.k2_adaylarini_kur(kotu, **ort)


# =====================================================================================================================
# EK: olay kumesi (gelecege bakis, donem sinirlari, bosluk davranisi, S9, tamlik)
# =====================================================================================================================

@pytest.mark.parametrize("hipotez", ["H1", "H2", "H3"])
def test_olay_kumesi_t_den_sonraki_veri_gecmis_olaylari_ve_K2_bitlerini_degistirmez(hipotez):
    """CLAUDE.md §3 madde 6 / on-kayit §4 (gelecege bakis yok): T'den SONRAKI fiyat, hacim ve funding degisince, cikisi T'den
    once kapanan butun olaylar (pozisyon alanlari dahil: plan, P1, funding toplami) ve K2 bitleri ayni kalir."""
    kimlik = _hipotez_dunyasi(hipotez)
    izgara = pozisyon.hipotez_izgarasi_barlari(hipotez, kume="KESIF", **kimlik)
    T = izgara[int(len(izgara) * (0.9 if hipotez == "H3" else 0.7))]     # H3: ilk hesaplanabilir gun ~237. bar
    kesim = T - (20 * GUN if hipotez == "H3" else 24 * H4)
    ikiz = _ikiz(kimlik, mumlar=_olcek_sonra(T), funding=_funding_sonra(T))
    assert not SENTETIK_VERI[kimlik["sembol"]][0].equals(SENTETIK_VERI[ikiz["sembol"]][0]), "kurulum: gelecek bozulmali"
    zam_o, bit_o = _k2_c(kimlik, hipotez)
    d_i = pozisyon.k2_bit_dizisi(hipotez, _y(hipotez), kume="KESIF", **ikiz)
    zam_i, bit_i = d_i.zamanlar(), d_i.bitler()
    once_o, once_i = np.asarray(zam_o <= kesim), np.asarray(zam_i <= kesim)
    assert list(zam_o[once_o]) == list(zam_i[once_i])
    assert bit_o[once_o].tolist() == bit_i[once_i].tolist()
    assert bit_o[once_o].any(), "kurulum: kesimden once biti 1 olan bar olmali"
    olaylar_o = [o for o in _olaylar_c(kimlik, hipotez) if o.zaman <= kesim]
    olaylar_i = [o for o in _olaylar(ikiz, hipotez) if o.zaman <= kesim]
    assert [_alanlar(o) for o in olaylar_o] == [_alanlar(o) for o in olaylar_i]


def test_olay_kumesi_donem_sonrasi_barlar_hicbir_hesaba_girmez_olaylar_ve_K2_ayni():
    """CLAUDE.md §2 madde 4 / on-kayit §2 'Listeleme donemi' (dolgu barlar, SETTLED verisi hicbir hesaba girmez): donem
    bitisinden SONRA asiri fiyat ve hacimli 40 bar eklenince TUM olaylar (butun alanlariyla) ve butun K2 bitleri ayni."""
    kimlik = _dunya_c(711, BAS, SON)
    ikiz = _ikiz(kimlik, mumlar=_bitis_sonrasi_bar_ekle)
    assert len(SENTETIK_VERI[ikiz["sembol"]][0]) > len(SENTETIK_VERI[kimlik["sembol"]][0])
    zam_o, bit_o = _k2_c(kimlik, "H2")
    d_i = pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", **ikiz)
    assert zam_o.equals(d_i.zamanlar()) and bit_o.tolist() == d_i.bitler().tolist()
    assert [_alanlar(o) for o in _olaylar_c(kimlik, "H2")] == [_alanlar(o) for o in _olaylar(ikiz, "H2")]
    bas, bitis, _ = SENTETIK_DONEMLER[(kimlik["sembol"], 0)]
    assert zam_o.max() <= bitis


def test_olay_kumesi_kesif_sonrasi_veri_olaylari_ve_K2_bitlerini_degistirmez():
    """On-kayit §3 (kumeler arasi veri odunc alinmaz): donemi KESIF sonunu (2025-08-31 23:59:59) asan bir sembolde sonrasi
    fiyat, hacim ve funding degisince butun olaylar ve K2 bitleri ayni; izgara ve cikislar kume sonunu asmaz."""
    kimlik = _dunya_c(761, "2025-03-01", "2025-11-26 20:00")
    sinir = pd.Timestamp(config.KESIF_SONU)
    ikiz = _ikiz(kimlik, mumlar=_olcek_sonra(sinir), funding=_funding_sonra(sinir))
    zam_o, bit_o = _k2_c(kimlik, "H2")
    d_i = pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", **ikiz)
    assert zam_o.equals(d_i.zamanlar()) and bit_o.tolist() == d_i.bitler().tolist()
    assert zam_o.max() <= sinir and bit_o.any(), "kurulum: kume ici K2 bitleri olmali"
    olaylar_o = _olaylar_c(kimlik, "H2")
    assert [_alanlar(o) for o in olaylar_o] == [_alanlar(o) for o in _olaylar(ikiz, "H2")]
    assert all(o.pozisyon.plan.cikis_ani <= sinir + pd.Timedelta(seconds=60) for o in olaylar_o)


@pytest.mark.parametrize("sira", ["ters", "karisik", "funding_ters"])
def test_olay_kumesi_ters_ya_da_karisik_sirali_veri_sessiz_degil_acik_hata_verir(sira):
    """CLAUDE.md §5 (hesaplama veriyi sirali ister): seri ters ya da karisik siralanirsa olay kumesi ve K2 bit dizisi
    farkli bir sonucu SESSIZCE uretmez; `ValueError` (ZamanDizisiHatasi)."""
    kimlik = _dunya_c(751, BAS, KUCUK_SON)
    if sira == "ters":
        ikiz = _ikiz(kimlik, mumlar=lambda m: m.iloc[::-1])
    elif sira == "karisik":
        sirasiz = np.random.default_rng(config.TOHUM).permutation(len(SENTETIK_VERI[kimlik["sembol"]][0]))
        ikiz = _ikiz(kimlik, mumlar=lambda m: m.iloc[sirasiz])
    else:
        ikiz = _ikiz(kimlik, funding=lambda f: f.iloc[::-1])
    with pytest.raises(ValueError):
        olay_kumesi.sembol_olaylari("H2", _y("H2"), kume="KESIF", sembol=ikiz["sembol"])
    with pytest.raises(ValueError):
        pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", **ikiz)


def test_olay_kumesi_giris_bari_silinirse_olay_olusmaz_ve_K2_biti_sifirdir():
    """On-kayit §4 rev.8 'Fiyat okuma tabani': t+1 (giris) bari yoksa olay olusmaz (`GirisBariYok`); ayni bar K2'de de
    onaylanmaz. Silinen bar izgarada da yer almaz."""
    kimlik = _dunya_c(711, BAS, SON)
    olaylar = _olaylar_c(kimlik, "H2")
    assert olaylar, "kurulum: dunyada olay olmali"
    e = olaylar[0]
    giris = e.pozisyon.plan.giris
    assert giris == e.zaman + H4
    ikiz = _ikiz(kimlik, mumlar=_barlari_sil([giris]))
    yeni = _olaylar(ikiz, "H2")
    assert e.zaman not in [o.zaman for o in yeni]
    d = pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", **ikiz)
    assert d.bit(e.zaman) is False and giris not in d.zamanlar()


def test_olay_kumesi_hedef_cikis_bari_silinirse_cikis_sonraki_mevcut_barin_acilisi_olur():
    """On-kayit §4 rev.8-9 (ileri kayma): hedef cikis bari eksikse cikis, acilisi T'ye esit ya da sonra olan ILK mevcut barin
    ACILISI ('open'); P1 o barin acilis fiyatidir; giris ve P0 degismez. Hedef ve sonraki bar birlikte silinirse bir bar daha
    ileri."""
    kimlik = _dunya_c(711, BAS, SON)
    olaylar = _olaylar_c(kimlik, "H2")
    var0 = pd.DatetimeIndex(SENTETIK_VERI[kimlik["sembol"]][0]["open_time"])
    e = next((o for o in olaylar if o.pozisyon.plan.cikis_turu == "olagan"
              and (o.pozisyon.plan.cikis.zaman + H4) in var0 and (o.pozisyon.plan.cikis.zaman + 2 * H4) in var0), None)
    assert e is not None, "kurulum: olagan cikisli ve sonraki iki bari mevcut bir olay olmali"
    pl = e.pozisyon.plan
    hedef = pl.cikis.hedef_cikis_ani
    hedef_acilis = hedef - H4
    for silinen in ([hedef_acilis], [hedef_acilis, hedef_acilis + H4]):
        ikiz = _ikiz(kimlik, mumlar=_barlari_sil(silinen))
        m2 = SENTETIK_VERI[ikiz["sembol"]][0]
        yeni = [o for o in _olaylar(ikiz, "H2") if o.zaman == e.zaman]
        assert len(yeni) == 1
        pl2, p2 = yeni[0].pozisyon.plan, yeni[0].pozisyon
        var = pd.DatetimeIndex(m2["open_time"])
        beklenen = var[var >= hedef].min()
        assert pl2.cikis_turu == "ileri_kayma" and pl2.cikis.fiyat_alani == "open"
        assert pl2.cikis.zaman == beklenen and pl2.cikis_ani == beklenen and pl2.cikis.hedef_cikis_ani == hedef
        assert pl2.cikis.ileri_kayma == beklenen - hedef_acilis
        assert p2.p1 == pytest.approx(float(m2.set_index("open_time").loc[beklenen, "open"]))
        assert pl2.giris == pl.giris and p2.p0 == e.pozisyon.p0


def test_olay_kumesi_ileri_kayma_siniri_asilirsa_olay_olusmaz():
    """On-kayit §4 'Ileri kaymanin ust siniri': sonraki mevcut bar sinirdan (18 bar) uzaksa olay olusmaz; kirpilmis getiri
    kullanilmaz. Hedef bardan baslayan 21 ardisik bar silinir (sinir + 3)."""
    kimlik = _dunya_c(711, BAS, SON)
    olaylar = _olaylar_c(kimlik, "H2")
    var0 = pd.DatetimeIndex(SENTETIK_VERI[kimlik["sembol"]][0]["open_time"])
    sinir = int(config.ILERI_KAYMA_SINIRI["4h"])
    e = next((o for o in olaylar if o.pozisyon.plan.cikis_turu == "olagan"
              and all(o.pozisyon.plan.cikis.zaman + k * H4 in var0 for k in range(sinir + 4))), None)
    assert e is not None, "kurulum: hedef bardan sonra sinir + 4 bari mevcut olagan cikisli bir olay olmali"
    hedef_acilis = e.pozisyon.plan.cikis.zaman
    ikiz = _ikiz(kimlik, mumlar=_barlari_sil([hedef_acilis + k * H4 for k in range(sinir + 3)]))
    assert e.zaman not in [o.zaman for o in _olaylar(ikiz, "H2")]


@pytest.mark.parametrize("bosluklu", [False, True])
def test_olay_kumesi_ufuk_donem_sonunu_asarsa_cikis_donem_sonu_kapanisi_bosluk_olsa_da(bosluklu):
    """On-kayit §4 rev.9 'Donem sonu ve cikis' (CLAUDE.md §2 madde 4): T >= K ise cikis donemin son barinin KAPANISIDIR (P1 =
    close, cikis ani K = B + 4h); donem sonu ileri kayma kuralindan onceliklidir: bu bar ile B arasinda bar silinse de
    sonuc ayni."""
    kimlik = _dunya_c(711, BAS, SON)
    olaylar = _olaylar_c(kimlik, "H2")
    var0 = pd.DatetimeIndex(SENTETIK_VERI[kimlik["sembol"]][0]["open_time"])
    e = next((o for o in olaylar if all(o.zaman + k * H4 in var0 for k in range(6))), None)
    assert e is not None, "kurulum: sonraki bes bari mevcut bir olay olmali"
    B = e.zaman + 5 * H4
    silinen = [e.zaman + 2 * H4, e.zaman + 3 * H4] if bosluklu else []
    ikiz = _ikiz(kimlik, bitis=B, mumlar=_barlari_sil(silinen) if silinen else None)
    yeni = _olaylar(ikiz, "H2")
    secili = [o for o in yeni if o.zaman == e.zaman]
    assert len(secili) == 1
    pl = secili[0].pozisyon.plan
    assert pl.cikis_turu == "donem_sonu" and pl.cikis.zaman == B and pl.cikis_ani == B + H4
    assert pl.cikis.fiyat_alani == "close"
    m2 = SENTETIK_VERI[ikiz["sembol"]][0].set_index("open_time")
    assert secili[0].pozisyon.p1 == pytest.approx(float(m2.loc[B, "close"]))
    assert all(o.pozisyon.plan.cikis_ani <= B + H4 for o in yeni)


def test_olay_kumesi_olaylari_ham_veriyle_capraz_dogrulanir_eksik_barlarda_olay_yok():
    """Bagimsiz hesap (ham cerceveden): her olayin sinyal, giris ve cikis barlari MEVCUT barlardir; P0 giris barinin acilisi,
    P1 cikis barinin plan alanindaki fiyattir; cikis ani donem kapanisini (B + 4h) asmaz."""
    kimlik = _dunya_c(711, BAS, SON)
    olaylar = _olaylar_c(kimlik, "H2")
    assert olaylar, "kurulum: dunyada olay olmali"
    m, _f = SENTETIK_VERI[kimlik["sembol"]]
    fiyat = m.set_index("open_time")
    var = set(fiyat.index)
    _, bitis, _ = SENTETIK_DONEMLER[(kimlik["sembol"], 0)]
    for o in olaylar:
        p, pl = o.pozisyon, o.pozisyon.plan
        assert o.zaman in var and pl.giris in var and pl.cikis.zaman in var
        assert p.p0 == pytest.approx(float(fiyat.loc[pl.giris, "open"]))
        assert p.p1 == pytest.approx(float(fiyat.loc[pl.cikis.zaman, pl.cikis.fiyat_alani]))
        assert pl.cikis_ani <= bitis + H4


def test_olay_kumesi_t_nin_kendi_gununun_hacmi_K2_kararini_degistirmez():
    """On-kayit §2 'Uygunluk penceresi ve t gunu' / CLAUDE.md §3 madde 6: uygunluk t gunu HARIC onceki 30 kapanmis gunun
    medyanidir. t'nin kendi gununun butun hacmi cok kucultulur (x1e-9) ya da buyutulur (x1e6) ise o gundeki barlarin K2
    biti degismez."""
    kimlik = _dunya_c(711, BAS, SON)
    zam_o, bit_o = _k2_c(kimlik, "H2")
    # Kurulum: alti bari da izgarada olan, biti 1 olan bar iceren ilk gun.
    gun = next(g for g in pd.DatetimeIndex(zam_o[bit_o]).floor("D").unique() if ((zam_o >= g) & (zam_o < g + GUN)).sum() == 6)
    ayni_gun = np.asarray((zam_o >= gun) & (zam_o < gun + GUN))
    assert ayni_gun.sum() >= 4 and bit_o[ayni_gun].any(), "kurulum: o gunde biti 1 olan barlar olmali"
    for carpan in (1e-9, 1e6):
        ikiz = _ikiz(kimlik, mumlar=_gunu_olcekle(gun, carpan))
        d_i = pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", **ikiz)
        zam_i = d_i.zamanlar()
        ayni_i = np.asarray((zam_i >= gun) & (zam_i < gun + GUN))
        assert list(zam_o[ayni_gun]) == list(zam_i[ayni_i])
        assert bit_o[ayni_gun].tolist() == d_i.bitler()[ayni_i].tolist()


def test_eski_sembol_olaylari_yeni_kume_olaylarina_katilamaz_ve_isaret_elle_cekilemez(monkeypatch):
    """G11 / CLAUDE.md §5: kosu acilisi ve kapanisi olay kumelerini gecersiz kilar. Eski `SembolOlaylari` yeni bir
    `KumeOlaylari` icine alinamaz; isaret alani elle yeni degere cekilirse imza (isareti baglar) tutmaz."""
    kimlik = _dunya_c(711, BAS, SON)
    s = kimlik["sembol"]
    _evren(monkeypatch, [s])
    d = olay_kumesi.sembol_olaylari("H2", _y("H2"), kume="KESIF", sembol=s)
    kume_bellegi.temizle()
    with pytest.raises(pozisyon.SeriEskidi):
        olay_kumesi.kume_olaylari([d])
    object.__setattr__(d, "_SembolOlaylari__isaret", kume_bellegi.donem_isareti())
    with pytest.raises(ValueError, match="imza"):
        d.olaylar()
    with pytest.raises(ValueError, match="imza"):
        olay_kumesi.kume_olaylari([d])


def test_S9_K1_ayni_coinin_baska_donemindeki_olay_adayligi_dislar_baska_coininki_dislamaz():
    """Kararlar B / S9: K1 'ayni coin, BUTUN donemler'. Olay donem 0'dadir, adaylar donem 1'dedir (ayni sembol): birincil
    ufuktan (18 bar) yakin adaylar dislanir, tam mesafe ve uzagi kalir; ayni zamanda baska coinin olayi hata verir."""
    e = pd.Timestamp("2021-03-10", tz="UTC")
    olay = tek_olay(e, hipotez="H2", sembol="AAVEUSDT", donem_no=0)
    barlar = [e + k * H4 for k in range(1, 41)] + [e - k * H4 for k in range(1, 6)]
    adaylar = k1_adaylari_kur(barlar, hipotez="H2", sembol="AAVEUSDT", donem_no=1)
    kalan = list(ornekleme.k1_adaylari(adaylar, [olay], 18, "4h").ogeler)
    beklenen = [t for t in pd.DatetimeIndex(adaylar.ogeler) if abs(t - e) >= 18 * H4]
    assert kalan == beklenen and len(kalan) < len(barlar)
    assert e + 18 * H4 in kalan and e + 17 * H4 not in kalan
    baska = tek_olay(e, hipotez="H2", sembol="BTCUSDT", donem_no=0)
    with pytest.raises(ValueError, match="coin"):
        ornekleme.k1_adaylari(adaylar, [baska], 18, "4h")


# =====================================================================================================================
# HEDEF 5: esitlik betigi ciktisindan olay bilgisinin cikarilmasi
# =====================================================================================================================

AYAR = {"hipotezler": ["H1", "H2", "H3"], "birimler": list(ed.BIRIMLER)}


@pytest.fixture
def esitlik_hizli(monkeypatch):
    """Birimler sahte (yalnizca satir duzeni ve cikti sinanir); izgara gercek sentetik dunyadan."""
    kimlik = _dunya_c(810, BAS, KUCUK_SON)
    monkeypatch.setattr(ek, "_donemler", lambda s: [0])
    durum = {"dizi": ed.Sonuc(5, iki_taraf_olay=True, capalar={}), "capa": ed.Sonuc(5), "k2": ed.Sonuc(5)}
    monkeypatch.setattr(ed, "dizi_karsilastir", lambda *a, **k: durum["dizi"])
    monkeypatch.setattr(ed, "capa_dizisi_karsilastir", lambda *a, **k: durum["capa"])
    monkeypatch.setattr(ed, "referans_k2_bitleri", lambda *a, **k: [])
    monkeypatch.setattr(ed, "k2_karsilastir", lambda *a, **k: durum["k2"])
    return kimlik["sembol"], durum


def test_esitlik_satirlari_olay_bilgisi_ve_capa_sayisindan_bagimsiz_alanlar_sikistirilir(esitlik_hizli):
    """Tasarim 2.5 / kararlar S6: iki taraf da olay verdi mi (var / yok) ve bellekteki capa sozlugunun BOYU satirlari
    degistirmez; OLAY_YOLU disindaki hicbir sutun fark etmez. `Sonuc.alanlar()` her sayiyi 0 / 1'e sikistirir."""
    sembol, durum = esitlik_hizli
    durum["dizi"] = ed.Sonuc(5, iki_taraf_olay=False, capalar={})
    a = ed.sembol_isi(sembol, AYAR)
    durum["dizi"] = ed.Sonuc(5, iki_taraf_olay=True,
                             capalar={i: pd.Timestamp("2021-02-01", tz="UTC") + i * H4 for i in range(60)})
    b = ed.sembol_isi(sembol, AYAR)
    assert len(a) == len(b)
    for x, y in zip(a, b):
        farkli = {k for k in x if x[k] != y[k]}
        assert farkli <= {"olay_yolu"}
        assert not farkli or x["rol"] == ed.OLAY_YOLU
    json.dumps(b)
    s = ed.Sonuc(10, uyusmaz=7, beklenmeyen_referans=3, beklenmeyen_yeni=9).alanlar()
    assert {s["uyusmazlik"], s["beklenmeyen_hata_referans"], s["beklenmeyen_hata_yeni"]} == {1}
    assert ed.Sonuc(10, uyusmaz=0).alanlar()["uyusmazlik"] == 0


def test_esitlik_ara_kayit_json_yalnizca_izinli_anahtar_ve_skaler_deger_tasir(esitlik_hizli, monkeypatch, tmp_path):
    """CLAUDE.md §3 madde 3 (olay sayisi sizmasin): ara kayit JSON'u (diskte kalir) yalnizca `SUTUNLAR` anahtarli ve skaler
    degerli satirlar tasir; zaman damgasi ve capa sozlugu hicbir yoldan yazilmaz."""
    sembol, durum = esitlik_hizli
    durum["dizi"] = ed.Sonuc(5, iki_taraf_olay=True,
                             capalar={7: pd.Timestamp("2021-02-01", tz="UTC"), 9: pd.Timestamp("2021-02-02", tz="UTC")})

    class Kayit:
        def alanlar(self):
            return {"agac_temiz": True, "head_commit": "a" * 40}

    @contextmanager
    def sahte():
        yield Kayit()

    class Vekil:
        kesif_kosusu = staticmethod(sahte)

        def __getattr__(self, ad):
            return getattr(split, ad)

    monkeypatch.setattr(ek, "split_modulu", Vekil())
    ara = tmp_path / "ara"
    ara.mkdir()
    ek.kos([sembol], AYAR, 1, ara, isi=ed._guvenli_sembol_isi, bos=ed._bos_satir, sutunlar=ed.SUTUNLAR)
    metin = (ara / f"{sembol}.json").read_text(encoding="utf-8")
    kayit = json.loads(metin)
    assert set(kayit) == {"head_commit", "ayar", "satirlar"} and kayit["satirlar"]
    for satir in kayit["satirlar"]:
        assert set(satir) == set(ed.SUTUNLAR)
        assert all(isinstance(v, (int, float, str)) for v in satir.values())
    for yasak in ("Timestamp", "T00:", "+00:00", "2021-"):
        assert yasak not in metin


def test_esitlik_capa_ve_k2_birimlerinin_istisna_mesaji_ve_komut_satiri_ciktisi_olay_bilgisi_tasimaz(
        esitlik_hizli, monkeypatch, capsys):
    """Tasarim 2.5 (S-18): birim hatasi yalnizca SINIF adiyla yazilir (capa ve K2 birimleri dahil); `main` ciktisi (stdout ve
    stderr) hata metni, hata sinifi ya da satir ayrintisi tasimaz, yalnizca sayilar."""
    sembol, durum = esitlik_hizli
    gizli = ("OLAY_SAYISI=7", "pump=3", "2021-03-01", "bit 12 aday")

    def capa_duser(*a, **k):
        raise RuntimeError("OLAY_SAYISI=7 pump=3")

    def k2_duser(*a, **k):
        raise KeyError("t=2021-03-01 bit 12 aday")

    monkeypatch.setattr(ed, "capa_dizisi_karsilastir", capa_duser)
    monkeypatch.setattr(ed, "referans_k2_bitleri", k2_duser)
    satirlar = ed.sembol_isi(sembol, AYAR)
    assert {s["hata"] for s in satirlar if s["rol"] == ed.CAPA_DIZISI} == {"RuntimeError"}
    assert {s["hata"] for s in satirlar if s["rol"] == ed.K2_BIT} == {"KeyError"}
    metin = str(satirlar)
    assert not [g for g in gizli if g in metin]
    # Komut satiri: kosucu sahte tablo dondurur; hata sutunundaki sinif adi bile yazdirilmaz.
    import calistir

    monkeypatch.setattr(calistir, "csv_yaz", lambda *a, **k: None)
    monkeypatch.setattr(calistir, "kosu_kilidi", lambda *a, **k: contextlib.nullcontext())
    satir = ed._bos_satir("X", 0, "H2", "H2:a", ed.DIZI) | {"hata": "seri:SentinelHata", "karsilastirilan_bar": 7}
    yol = ed._bos_satir("X", -1, "H2", "", ed.OLAY_YOLU) | {"olay_yolu": "evet"}
    tablo = pd.DataFrame([satir, yol]).reindex(columns=ed.SUTUNLAR)
    monkeypatch.setattr(ek, "kos", lambda *a, **k: (tablo, []))
    assert ed.main(["--etiket", "t", "--isci", "1"]) == 1
    cikti = capsys.readouterr()
    for parca in (cikti.out, cikti.err):
        assert "SentinelHata" not in parca and "seri:" not in parca and "H2:a" not in parca
