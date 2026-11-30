"""P2c-2: dizinin dogrulanmis referans kaynaklari (`data/referans_kaynagi.py`; tasarim notu `p2c2_tasarim.md` §1, kararlar
`p2c2_kararlar.md` S1, A1-A3).

  - Kimlik dogrulamasi: tasarim §1.3 tablosunun HER satiri icin ayri olumsuz test (kararlar A1) ve olumlu kontrol.
  - Cikis kapali (A2): referans imzali onay `ornekleme._olaylari_dogrula`, `ornekle`, `pozisyon_fiyatlari`, `mae` ve
    `funding.pozisyon_fundingi`nde ayri ayri reddedilir.
  - Karar govdesi yok (A3); referansi yukleyen ifade yok (A1); damgalayan tek yer `ReferansKararKaynagi` (A2).
  - Aile ve kume kurali; referans kapinin KENDI onayiyla dizi (ilk kez) kapi ailesiyle ayni ciktiyi verir.
Deger, olay sayisi ve kosulun dogru oldugu bar sayisi yazilmaz. Aga cikmaz.
"""

from __future__ import annotations

import ast
import copy
import functools
import importlib.util
import inspect
import pickle
import sys
import types
from dataclasses import replace

import pytest

import config
from data import _skaler_referans as ref
from data import dizi, funding, ornekleme, pencere, pozisyon, sinyal, split
from data import referans_kaynagi as rk
from esitlik_yardimcisi import dunya, sonuc_esit
from onay_yardimcisi import gecici_kayit, kosu
from tarama_yardimcisi import (KOK, REFERANS_KAYNAGI_IZINLI_DOSYALAR, SKALER_REFERANS_IZINLI_DOSYALAR,
                               referans_kaynagi_ihlalleri, skaler_referans_ihlalleri)

MODUL_YOLU = KOK / "data" / "referans_kaynagi.py"
BAS, BITIS = "2021-01-01", "2021-08-31 20:00"


def _y(hipotez, i=0):
    return dict(sinyal.izgara(hipotez)[i])


def _kaynaklar(hipotez, kimlik, *, modul=ref, y=None, kume="KESIF"):
    return rk.referans_kaynaklari(modul, hipotez, _y(hipotez) if y is None else y, kume=kume, **kimlik)


def _dizi(hipotez, kimlik, kosul, karar, *, y=None, kume="KESIF"):
    bar = config.HIPOTEZ_IZGARASI[hipotez]
    bas, bitis, _ = pozisyon.donem_kaydi(kimlik["sembol"], kimlik["donem_no"])
    return dizi.olay_dizisi(hipotez, _y(hipotez) if y is None else y,
                            pozisyon.hipotez_izgarasi_barlari(hipotez, kume=kume, **kimlik), bar,
                            birincil_ufuk=config.BIRINCIL_UFUK[bar], kosul=kosul, karar=karar, kume=kume,
                            donem_baslangic=bas, donem_bitis=bitis, **kimlik)




@pytest.fixture
def kimlik():
    return dunya(661, BAS, BITIS)[0]


_OLAY: list = []


@pytest.fixture
def referans_olayi():
    """Referans ailesiyle kosan dizinin bir olayi (cikis testlerinin girdisi). Oturumda bir kez kurulur (skaler yuruyus
    yavas); olay donem isaretine bagli degildir."""
    if not _OLAY:
        kimlik = dunya(661, BAS, BITIS)[0]
        sonuc = _dizi("H2", kimlik, *_kaynaklar("H2", kimlik))
        assert sonuc.olaylar, "kurulum: dunyada referans dizisi olay uretmeli"
        _OLAY.append(sonuc.olaylar[0])
    return _OLAY[0]


# --- Olumlu -----------------------------------------------------------------------------------------------------------

def test_gercek_referans_modulu_dogrulanir_ve_kaynaklar_kurulur(kimlik):
    rk._modulu_dogrula(ref)
    kk, kr = _kaynaklar("H2", kimlik)
    assert (type(kk), type(kr)) == (rk.ReferansKosulKaynagi, rk.ReferansKararKaynagi)
    for k in (kk, kr):
        rk.referans_kaynagi_dogrula(k)
        assert k.kimlik == ("H2", sinyal.yapilandirma_kimligi("H2", _y("H2")), "KESIF", kimlik["sembol"], 0)


def test_dogrulama_modulun_butun_ust_duzey_adlarini_kapsar():
    """Ayirt edicilik: tablo bos ya da eksik degil; her fonksiyon kod nesnesiyle karsilastirilir."""
    tablo = rk._kaynak_tablosu(rk.REFERANS_YOLU.read_bytes())
    fonksiyonlar = {a for a, x in vars(ref).items() if isinstance(x, types.FunctionType) and x.__globals__ is vars(ref)}
    assert fonksiyonlar == {a for a, b in tablo.items() if b[0] == "kod"}
    assert {"olay_karari", "sinyal_kosulu", "h1_tepe", "kosullar_saglandi"} <= fonksiyonlar


def test_parametreler_modul_ve_kimlik_fonksiyon_alinmaz():
    assert tuple(inspect.signature(rk.referans_kaynaklari).parameters) == (
        "modul", "hipotez", "yapilandirma", "kume", "sembol", "donem_no")


def test_kaynaklar_imzali_degistirilemez_kopyalanamaz(kimlik):
    for k in _kaynaklar("H2", kimlik):
        with pytest.raises(TypeError):
            type(k)(object(), k.kimlik, _y("H2"), ref)
        for ad in ("kimlik", "_ReferansKaynagi__modul", "baska"):
            with pytest.raises(AttributeError):
                setattr(k, ad, None)
        with pytest.raises(TypeError):
            pickle.dumps(k)
        assert copy.copy(k) is k and copy.deepcopy(k) is k
        object.__setattr__(k, "_Kaynak__kimlik", ("H2", k.kimlik[1], "KESIF", "BASKAUSDT", 0))
        with pytest.raises(ValueError, match="imza"):
            rk.referans_kaynagi_dogrula(k)
    with pytest.raises(TypeError):
        rk.referans_kaynagi_dogrula(lambda t, capa: True)
    with pytest.raises(TypeError):
        rk._ReferansKaynagi(pozisyon._KAYNAK_GIZLI, (), {}, ref)


def test_kaynaklar_yalnizca_referansin_sonucunu_verir(kimlik):
    """Kosul: `ref.sinyal_kosulu` ile ayni deger ve tur. Karar: `ref.olay_karari` ile ayni ret ya da (imza disinda) ayni
    pozisyon."""
    from esitlik_yardimcisi import karar_cagrisi, kosul_cagrisi

    for hipotez in ("H1", "H2", "H3"):
        kk, kr = _kaynaklar(hipotez, kimlik)
        izgara = pozisyon.hipotez_izgarasi_barlari(hipotez, kume="KESIF", **kimlik)
        for t in izgara[::41]:
            capa = t - 2 * pencere.ADIM_4H if hipotez == "H1" else None
            assert kk(t, capa) is kosul_cagrisi(ref, hipotez, kimlik, t, capa=capa)
            try:
                a = kr(t, capa)
            except Exception as hata:  # noqa: BLE001
                a = hata
            b = karar_cagrisi(ref, hipotez, kimlik, t, rol="olay", capa=capa)
            assert sonuc_esit(a, b)
            if isinstance(a, BaseException):
                assert str(a) == str(b)


# --- Kimlik dogrulamasi: tasarim §1.3 tablosu (kararlar A1: her satir ayri) --------------------------------------------

def _kopya_modul(ad=rk.REFERANS_ADI):
    """Referansin ayni API'li taklidi: ayni ad, ayni sozluk icerigi."""
    m = types.ModuleType(ad)
    m.__dict__.update({k: v for k, v in vars(ref).items() if k not in ("__name__",)})
    return m


def test_satir1_ayni_apili_sahte_modul_reddedilir(kimlik):
    for sahte in (_kopya_modul(), _kopya_modul("baska"), types.SimpleNamespace(**vars(ref)), ref.olay_karari, None):
        with pytest.raises(TypeError, match=r"\(1\)"):
            _kaynaklar("H2", kimlik, modul=sahte)


def test_satir2_sys_modules_a_konan_sahte_modul_spec_taklidiyle_de_reddedilir(kimlik, monkeypatch):
    sahte = types.ModuleType(rk.REFERANS_ADI)
    exec(compile("def olay_karari(*a, **k):\n    raise RuntimeError\ndef sinyal_kosulu(*a, **k):\n    return True\n", "x",  # noqa: S102
                 "exec"), sahte.__dict__)
    sahte.__spec__ = ref.__spec__
    monkeypatch.setitem(sys.modules, rk.REFERANS_ADI, sahte)
    with pytest.raises(TypeError, match=r"\(4\)"):
        _kaynaklar("H2", kimlik, modul=sahte)
    sahte.__spec__ = None
    with pytest.raises(TypeError, match=r"\(2\)"):
        _kaynaklar("H2", kimlik, modul=sahte)


def test_satir2_gercek_modulun_sozlugu_kopyalanmis_taklit_de_reddedilir(kimlik, monkeypatch):
    """`sys.modules`taki taklit gercek fonksiyonlari ve `__spec__`i tasisa da fonksiyonlarin `__globals__`i baska."""
    sahte = _kopya_modul()
    monkeypatch.setitem(sys.modules, rk.REFERANS_ADI, sahte)
    with pytest.raises(TypeError, match=r"\(4\)"):
        _kaynaklar("H2", kimlik, modul=sahte)


@pytest.mark.parametrize("ad", ["olay_karari", "sinyal_kosulu"])
@pytest.mark.parametrize("tur", ["sarmalayici", "partial", "lambda", "wraps"])
def test_satir3_modulun_icine_konan_sarmalayici_reddedilir(kimlik, monkeypatch, ad, tur):
    asil = getattr(ref, ad)

    def sarmalayici(*a, **k):
        return asil(*a, **k)

    yeni = {"sarmalayici": sarmalayici, "partial": functools.partial(asil), "lambda": lambda *a, **k: asil(*a, **k),
            "wraps": functools.wraps(asil)(sarmalayici)}[tur]
    monkeypatch.setattr(ref, ad, yeni)
    with pytest.raises(TypeError, match=r"\(4\)"):
        _kaynaklar("H2", kimlik)


def test_satir3_kurulduktan_sonra_degisen_fonksiyon_cagrida_ve_dizide_reddedilir(kimlik, monkeypatch):
    kk, kr = _kaynaklar("H2", kimlik)
    t = pozisyon.hipotez_izgarasi_barlari("H2", kume="KESIF", **kimlik)[300]
    monkeypatch.setattr(ref, "sinyal_kosulu", lambda *a, **k: True)
    with pytest.raises(TypeError, match=r"\(5\)"):
        kk(t, None)
    with pytest.raises(TypeError):
        _dizi("H2", kimlik, kk, kr)


def test_satir4_shasi_farkli_kopya_dosya_reddedilir(kimlik, monkeypatch, tmp_path):
    yol = tmp_path / "_skaler_referans.py"
    yol.write_bytes(rk.REFERANS_YOLU.read_bytes() + b"\n# kopya\n")
    spec = importlib.util.spec_from_file_location(rk.REFERANS_ADI, yol)
    m = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, rk.REFERANS_ADI, m)
    spec.loader.exec_module(m)
    with pytest.raises(TypeError, match=r"\(2\)"):
        _kaynaklar("H2", kimlik, modul=m)
    # Modulun kendi dosyasi degismis olsaydi SHA adimi duserdi.
    monkeypatch.setattr(rk, "REFERANS_YOLU", yol.resolve())
    with pytest.raises(TypeError, match=r"\(3\)"):
        _kaynaklar("H2", kimlik, modul=m)


def test_satir5_dogru_dosya_ama_bellekte_farkli_kod_reddedilir(kimlik, monkeypatch):
    """Eski `.pyc`den yuklenmis gibi: ayni fonksiyon nesnesi, farkli kod nesnesi."""
    def baska(gecerli, degerler):
        return True

    monkeypatch.setattr(ref.h1_pump_saglandi, "__code__", baska.__code__)
    with pytest.raises(TypeError, match=r"\(4\)"):
        _kaynaklar("H2", kimlik)


@pytest.mark.parametrize("degisiklik", ["yardimci", "varsayilan", "sabit", "dayanilan", "takma_ad", "fazla_ad", "eksik_ad"])
def test_satir6_yardimcisi_ya_da_bagi_degistirilmis_modul_reddedilir(kimlik, monkeypatch, degisiklik):
    if degisiklik == "yardimci":
        monkeypatch.setattr(ref, "h1_tepe", lambda *a, **k: 1.0)
    elif degisiklik == "varsayilan":
        monkeypatch.setattr(ref.olay_karari, "__kwdefaults__", {"rol": "olay"})
    elif degisiklik == "sabit":
        monkeypatch.setattr(ref, "ROLLER", ("olay",))
    elif degisiklik == "dayanilan":
        monkeypatch.setattr(ref, "ayni_an", lambda a, b: True)
    elif degisiklik == "takma_ad":
        monkeypatch.setattr(ref, "sinyal_modulu", sinyal)
    elif degisiklik == "fazla_ad":
        monkeypatch.setattr(ref, "baska_yardimci", lambda: None, raising=False)
    else:
        monkeypatch.delattr(ref, "TAMLIK_ZAMANLARI")
    with pytest.raises(TypeError, match=r"\(4\)"):
        _kaynaklar("H2", kimlik)


# --- Kume ve aile kurali ------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("kume", ["C1", "C2", "CX", None])
def test_referans_kaynagi_yalnizca_KESIF_te_kurulur_acik_onay_kosusunda_da(tmp_path, kume):
    yol = tmp_path / "onay_gecici.md"
    yol.write_text("bas\n", encoding="utf-8")
    gecici_kayit(yol)
    kimlik2, _ = dunya(662, "2025-03-01", "2026-01-31 20:00")
    with pytest.raises(TypeError, match="KESIF"):
        _kaynaklar("H2", kimlik2, kume=kume)
    if kume == "C2":
        with kosu("H2", "C2"):
            with pytest.raises(TypeError, match="KESIF"):
                _kaynaklar("H2", kimlik2, kume=kume)


def test_karisik_aile_TypeError(kimlik):
    rkk, rkr = _kaynaklar("H2", kimlik)
    kk = pozisyon.kosul_kaynagi("H2", _y("H2"), kume="KESIF", **kimlik)
    kr = pozisyon.karar_kaynagi("H2", _y("H2"), kume="KESIF", **kimlik)
    for a, b in ((rkk, kr), (kk, rkr)):
        with pytest.raises(TypeError, match="aile"):
            _dizi("H2", kimlik, a, b)
    for a, b in ((rkr, rkk), (rkk, rkk), (rkr, rkr)):
        with pytest.raises(TypeError):
            _dizi("H2", kimlik, a, b)


@pytest.mark.parametrize("alan", ["sembol", "yapilandirma", "hipotez"])
def test_referans_kaynaginin_kimligi_dizinin_argumanlariyla_ayni_olmali(kimlik, alan):
    kimlik2, _ = dunya(663, BAS, BITIS)
    baska = {"sembol": lambda: _kaynaklar("H2", kimlik2), "yapilandirma": lambda: _kaynaklar("H2", kimlik, y=_y("H2", 1)),
             "hipotez": lambda: _kaynaklar("H3", kimlik)}[alan]()
    kk, kr = _kaynaklar("H2", kimlik)
    with pytest.raises(ValueError, match="kimlig"):
        _dizi("H2", kimlik, baska[0], kr)
    with pytest.raises(ValueError, match="kimlig"):
        _dizi("H2", kimlik, kk, baska[1])


class _SplitVekili:
    def __getattr__(self, ad):
        return (lambda: None) if ad == "_pytest_testi" else getattr(split, ad)


def test_referans_ailesi_pytest_dikisi_olmadan_da_kosar(kimlik, monkeypatch):
    monkeypatch.setattr(dizi, "split_modulu", _SplitVekili())
    assert isinstance(_dizi("H2", kimlik, *_kaynaklar("H2", kimlik)), dizi.DiziSonucu)


# --- Dizi: referans kapinin KENDI onayiyla (ilk kez) -------------------------------------------------------------------

@pytest.mark.parametrize("hipotez,son", [("H1", BITIS), ("H2", BITIS), ("H3", "2021-11-26 20:00")])
def test_dizi_referans_ailesiyle_kapi_ailesiyle_ayni(hipotez, son):
    kimlik2, _ = dunya(664, BAS, son)
    y = _y(hipotez)
    a = _dizi(hipotez, kimlik2, pozisyon.kosul_kaynagi(hipotez, y, kume="KESIF", **kimlik2),
              pozisyon.karar_kaynagi(hipotez, y, kume="KESIF", **kimlik2))
    b = _dizi(hipotez, kimlik2, *_kaynaklar(hipotez, kimlik2))
    assert a.retler == b.retler
    assert [(o.zaman, o.capa) for o in a.olaylar] == [(o.zaman, o.capa) for o in b.olaylar]
    assert all(sonuc_esit(x.pozisyon, z.pozisyon) for x, z in zip(a.olaylar, b.olaylar))
    assert all(rk.referans_imzali(o.pozisyon) for o in b.olaylar)
    assert not any(rk.referans_imzali(o.pozisyon) for o in a.olaylar)


# --- Cikis kapali (A2) ---------------------------------------------------------------------------------------------------

def test_referans_onayini_onay_dogrula_tanimaz_dizi_tanir(referans_olayi):
    p = referans_olayi.pozisyon
    with pytest.raises(ValueError):
        pozisyon.onay_dogrula(p)
    with pytest.raises(ValueError):
        dizi.olay_dogrula(referans_olayi)
    rk.dizi_onayi_dogrula(p)
    # Imzasiz, degistirilmis ya da baska kumeye cevrilmis referans onayini dizi de reddeder.
    for bozuk in (replace(p, _imza=0), replace(p, p1=p.p1 * 2), replace(p, kume="C1")):
        with pytest.raises(ValueError):
            rk.dizi_onayi_dogrula(bozuk)
    c1 = replace(p, kume="C1")
    with pytest.raises(ValueError):
        rk.dizi_onayi_dogrula(replace(c1, _imza=rk._referans_imzasi(c1)))


def _k1_adaylari(p):
    """Olayla ayni demette, ayiklanmis, BOS bir K1 aday kumesi."""
    return ornekleme.adaylari_kur((), rol="K1", hipotez=p.hipotez, yapilandirma=p.yapilandirma, kume=p.kume,
                                  sembol=p.sembol, donem_no=p.donem_no)


def test_cikis_ornekleme_olaylari_dogrula_reddeder(referans_olayi):
    p = referans_olayi.pozisyon
    with pytest.raises(ValueError):
        ornekleme._olaylari_dogrula([referans_olayi], _k1_adaylari(p), yer="olaylar")
    with pytest.raises(ValueError):
        ornekleme.k1_adaylari(_k1_adaylari(p), [referans_olayi], config.BIRINCIL_UFUK["4h"], "4h")


def test_cikis_ornekle_reddeder(referans_olayi):
    p = referans_olayi.pozisyon
    elenmis = ornekleme.k1_adaylari(_k1_adaylari(p), [], config.BIRINCIL_UFUK["4h"], "4h")
    with pytest.raises(ValueError):
        ornekleme.ornekle(elenmis, olay=referans_olayi)


def test_cikis_pozisyon_fiyatlari_reddeder(referans_olayi):
    with pytest.raises(ValueError):
        pozisyon.pozisyon_fiyatlari(referans_olayi.pozisyon)


def test_cikis_mae_reddeder(referans_olayi):
    with pytest.raises(ValueError):
        pozisyon.mae(referans_olayi.pozisyon)


def test_cikis_pozisyon_fundingi_reddeder(referans_olayi):
    with pytest.raises(ValueError):
        funding.pozisyon_fundingi(referans_olayi.pozisyon)


def test_cikis_kontrolu_kapi_olayi_ayni_yerlerden_gecer(kimlik):
    """Ayirt edicilik: ayni tuketiciler KAPI olayini kabul eder."""
    y = _y("H2")
    olay = _dizi("H2", kimlik, pozisyon.kosul_kaynagi("H2", y, kume="KESIF", **kimlik),
                 pozisyon.karar_kaynagi("H2", y, kume="KESIF", **kimlik)).olaylar[0]
    p = olay.pozisyon
    ornekleme._olaylari_dogrula([olay], _k1_adaylari(p), yer="olaylar")
    elenmis = ornekleme.k1_adaylari(_k1_adaylari(p), [olay], config.BIRINCIL_UFUK["4h"], "4h")
    ornekleme.ornekle(elenmis, olay=olay)
    pozisyon.pozisyon_fiyatlari(p)
    pozisyon.mae(p)
    funding.pozisyon_fundingi(p)


# --- Tarama (A1, A2, A3) --------------------------------------------------------------------------------------------------

YUKLEME_ADLARI = {"exec", "eval", "importlib", "__import__", "runpy", "import_module", "execfile", "execv", "spec_from_file_location",
                  "module_from_spec", "exec_module", "load_module"}


def _yukleme_ihlalleri(metin: str) -> list[str]:
    """Referansi yukleyebilecek ifadeler (A1): yasak adlar (ad, nitelik, ice aktarim) ve referansin ice aktarimi. `compile`
    serbesttir (derler, calistirmaz)."""
    bulunan = []
    for d in ast.walk(ast.parse(metin)):
        if isinstance(d, ast.Name) and d.id in YUKLEME_ADLARI:
            bulunan.append(d.id)
        elif isinstance(d, ast.Attribute) and d.attr in YUKLEME_ADLARI:
            bulunan.append(d.attr)
        elif isinstance(d, (ast.Import, ast.ImportFrom)):
            adlar = [a.name for a in d.names] + [getattr(d, "module", None) or ""]
            bulunan += [a for a in adlar if a.split(".")[0] in YUKLEME_ADLARI or "skaler_referans" in a]
    return bulunan


def test_A1_modul_referansi_yuklemez_AST():
    assert _yukleme_ihlalleri(MODUL_YOLU.read_text(encoding="utf-8")) == []
    for kotu in ("from data import _skaler_referans", "import data._skaler_referans", "exec(compile(b, 'x', 'exec'))",
                 "eval('1')", "import importlib", "__import__('data._skaler_referans')", "import runpy",
                 "from importlib import import_module", "builtins.exec(k)"):
        assert _yukleme_ihlalleri(kotu), kotu


def test_A1_data_icinde_referansi_yukleyen_baska_modul_yok():
    for yol in sorted((KOK / "data").glob("*.py")):
        if yol.name == "_skaler_referans.py":
            continue
        for d in ast.walk(ast.parse(yol.read_text(encoding="utf-8"))):
            if isinstance(d, (ast.Import, ast.ImportFrom)):
                adlar = [a.name for a in d.names] + [getattr(d, "module", None) or ""]
                assert not [a for a in adlar if "skaler_referans" in a], yol.name


def test_A2_referans_imzasini_ureten_tek_yer_ReferansKararKaynagi():
    """`_referans_imzasi`ni cagiran: `referans_imzali` (karsilastirma) ve `ReferansKararKaynagi.__call__` (damga)."""
    yerler = set()
    for yol in sorted((KOK / "data").glob("*.py")):
        agac = ast.parse(yol.read_text(encoding="utf-8"))
        for d in ast.walk(agac):
            for c in ast.iter_child_nodes(d):
                c.ust = d
        for d in ast.walk(agac):
            if isinstance(d, ast.Name) and d.id == "_referans_imzasi" or isinstance(d, ast.Attribute) and d.attr == "_referans_imzasi":
                ust, ad = d, []
                while hasattr(ust, "ust"):
                    ust = ust.ust
                    if isinstance(ust, (ast.FunctionDef, ast.ClassDef)):
                        ad.append(ust.name)
                yerler.add((yol.name, ".".join(reversed(ad))))
    assert yerler == {("referans_kaynagi.py", "referans_imzali"), ("referans_kaynagi.py", "ReferansKararKaynagi.__call__")}


def test_A3_modul_karar_ya_da_kosul_hesabi_icermez():
    """Modul seri kurucularini, kapinin ve kosulun ic adimlarini, sinyal modulunu ve sayisal kutuphaneleri kullanmaz;
    `pozisyon`dan yalnizca kimlik, tur ve imza adlarina dokunur."""
    agac = ast.parse(MODUL_YOLU.read_text(encoding="utf-8"))
    iceri = {a.name for d in ast.walk(agac) if isinstance(d, (ast.Import, ast.ImportFrom)) for a in d.names}
    assert not iceri & {"numpy", "pandas", "sinyal", "seri_kurucu", "funding", "klines", "math"}, iceri
    kullanilan = {(d.value.id, d.attr) for d in ast.walk(agac) if isinstance(d, ast.Attribute) and isinstance(d.value, ast.Name)}
    assert {a for m, a in kullanilan if m == "pozisyon_modulu"} == {
        "_Kaynak", "_KAYNAK_GIZLI", "_imza", "_kapi_baglami", "onay_dogrula", "OnaylanmisPozisyon"}
    assert {a for m, a in kullanilan if m == "pencere_modulu"} == {"hipotez_ufuklari"}
    assert {a for m, a in kullanilan if m == "eligibility_modulu"} == {"hacim_esigi"}
    cagri = {s.name: {d.func.attr if isinstance(d.func, ast.Attribute) else getattr(d.func, "id", "?")
                      for d in ast.walk(next(f for f in s.body if isinstance(f, ast.FunctionDef) and f.name == "__call__"))
                      if isinstance(d, ast.Call)}
             for s in agac.body if isinstance(s, ast.ClassDef) and s.name in ("ReferansKosulKaynagi", "ReferansKararKaynagi")}
    assert "_fonksiyon" in cagri["ReferansKosulKaynagi"] and "_fonksiyon" in cagri["ReferansKararKaynagi"]
    # Karsilastirma islemi (esik, esitsizlik) hicbir yerde yok: yalnizca esitlik ve uyelik.
    assert not [d for d in ast.walk(agac) if isinstance(d, (ast.Lt, ast.Gt, ast.LtE, ast.GtE))]


def test_tarama_referans_kaynagi_yalnizca_izinli_dosyalarda(tmp_path):
    assert referans_kaynagi_ihlalleri() == []
    assert skaler_referans_ihlalleri() == []
    assert "data/referans_kaynagi.py" in SKALER_REFERANS_IZINLI_DOSYALAR
    assert not [x for x in REFERANS_KAYNAGI_IZINLI_DOSYALAR if x.startswith(("events/", "study/"))]
    for alt in ("events", "study", "analysis/H1", "analysis/00_veri_denetimi", "data"):
        (tmp_path / alt).mkdir(parents=True, exist_ok=True)
    ornekler = {"events/a.py": "from data import referans_kaynagi\n", "study/b.py": "rk.referans_kaynaklari(m)\n",
                "study/c.py": "x = ReferansKararKaynagi\n", "analysis/H1/d.py": "dizi.DiziIzi()\n",
                "analysis/00_veri_denetimi/e.py": "dizi.referans_modulu.KUME\n", "data/f.py": "p = rk.referans_imzali(p)\n"}
    for ad, metin in ornekler.items():
        (tmp_path / ad).write_text(metin, encoding="utf-8")
    (tmp_path / "study" / "iyi.py").write_text("k = pozisyon.kosul_kaynagi()\n", encoding="utf-8")
    assert referans_kaynagi_ihlalleri(tmp_path) == sorted(ornekler)
