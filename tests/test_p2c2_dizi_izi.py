"""P2c-2: dizinin iz gorunumu (`dizi.DiziIzi`; tasarim notu `p2c2_tasarim.md` §2.1, kararlar `p2c2_kararlar.md` S4, A4).

Iz GOZLEMCIDIR: ayni dunyada iz verilerek ve verilmeden dizinin ciktisi birebir aynidir; sarilan cagri ayni nesneyi ayni
argumanlarla cagirir, donen nesneyi ve istisnayi degistirmeden gecirir. Yalnizca imzali ailelerde ve KESIF'te kabul edilir.
Yuruyus kesitinin SHA testi `tests/test_p2c2_yuruyus_kesiti.py`dedir. Deger ve olay sayisi yazilmaz. Aga cikmaz.
"""

from __future__ import annotations

import pickle

import pytest

import config
from data import _skaler_referans as ref
from data import dizi, pencere, pozisyon, sinyal
from data import referans_kaynagi as rk
from esitlik_yardimcisi import dunya
from onay_yardimcisi import gecici_kayit, kosu

H3_SON = "2021-11-26 20:00"


def _y(hipotez):
    return dict(sinyal.izgara(hipotez)[0])


def _kaynaklar(aile, hipotez, kimlik, kume="KESIF"):
    if aile == "referans":
        return rk.referans_kaynaklari(ref, hipotez, _y(hipotez), kume=kume, **kimlik)
    return (pozisyon.kosul_kaynagi(hipotez, _y(hipotez), kume=kume, **kimlik),
            pozisyon.karar_kaynagi(hipotez, _y(hipotez), kume=kume, **kimlik))


def _dizi(hipotez, kimlik, kosul, karar, kume="KESIF", **ek):
    bar = config.HIPOTEZ_IZGARASI[hipotez]
    bas, bitis, _ = pozisyon.donem_kaydi(kimlik["sembol"], 0)
    return dizi.olay_dizisi(hipotez, _y(hipotez), pozisyon.hipotez_izgarasi_barlari(hipotez, kume=kume, **kimlik), bar,
                            birincil_ufuk=config.BIRINCIL_UFUK[bar], kosul=kosul, karar=karar, kume=kume,
                            donem_baslangic=bas, donem_bitis=bitis, **kimlik, **ek)


def _ayni(a, b):
    """Olay (pozisyonun butun alanlari, NaN == NaN) ve ret esitligi."""
    from esitlik_yardimcisi import sonuc_esit

    return (a.retler == b.retler and len(a.olaylar) == len(b.olaylar)
            and all((x.zaman, x.capa) == (z.zaman, z.capa) and sonuc_esit(x.pozisyon, z.pozisyon)
                    and type(x) is type(z) for x, z in zip(a.olaylar, b.olaylar)))


@pytest.mark.parametrize("aile", ["kapi", "referans"])
@pytest.mark.parametrize("hipotez", ["H1", "H2", "H3"])
def test_iz_ciktiyi_degistirmez_ve_cagrilari_tutar(hipotez, aile):
    kimlik, _ = dunya(681, "2021-01-01", H3_SON if hipotez == "H3" else "2021-06-30 20:00")
    iz = dizi.DiziIzi()
    a = _dizi(hipotez, kimlik, *_kaynaklar(aile, hipotez, kimlik))
    b = _dizi(hipotez, kimlik, *_kaynaklar(aile, hipotez, kimlik), iz=iz)
    assert _ayni(a, b)
    kayitlar = iz.kayitlar()
    izgara = set(pozisyon.hipotez_izgarasi_barlari(hipotez, kume="KESIF", **kimlik))
    assert kayitlar and {k[0] for k in kayitlar} <= izgara and {k[1] for k in kayitlar} <= {"kosul", "karar"}
    # Her olay bir "karar" cagrisinin dondurdugu NESNENIN kendisidir; kosul degerleri True / False / None.
    onaylar = [k[3] for k in kayitlar if k[1] == "karar" and not isinstance(k[3], tuple)]
    assert [id(o.pozisyon) for o in b.olaylar] == [id(p) for p in onaylar]
    assert all(k[3] in (True, False, None) for k in kayitlar if k[1] == "kosul")
    assert all(issubclass(k[3][1], pencere.OlayOlusmaz) for k in kayitlar if isinstance(k[3], tuple))


def test_sarilan_cagri_nesneyi_ve_istisnayi_degistirmeden_gecirir():
    iz = dizi.DiziIzi()
    nesne, hata, gorulen = object(), pencere.GirisBariYok("x"), []

    def fonk(t, capa):
        gorulen.append((t, capa))
        if capa == "hata":
            raise hata
        return nesne

    sarili = iz._sar("karar", fonk)
    assert sarili("t", "c") is nesne
    with pytest.raises(pencere.GirisBariYok) as yakalanan:
        sarili("t2", "hata")
    assert yakalanan.value is hata
    assert gorulen == [("t", "c"), ("t2", "hata")]
    assert iz.kayitlar() == (("t", "karar", "c", nesne), ("t2", "karar", "hata", ("hata", pencere.GirisBariYok, "x")))


def test_iz_beklenmeyen_hatayi_yutmaz():
    """`OlayOlusmaz` disi hata izle de yukari cikar (G10)."""
    def duser(t, capa):
        raise pencere.VeriHatasi("v")

    with pytest.raises(pencere.VeriHatasi):
        dizi.DiziIzi()._sar("kosul", duser)("t", None)


def test_iz_yalnizca_imzali_ailelerde_kabul_edilir():
    kimlik, _ = dunya(682, "2021-01-01", "2021-03-31 20:00")
    kk, kr = _kaynaklar("kapi", "H2", kimlik)
    for kosul, karar in ((lambda t, c: False, lambda t, c: None), (kk, lambda t, c: None), (lambda t, c: False, kr)):
        with pytest.raises(TypeError, match="imzali"):
            _dizi("H2", kimlik, kosul, karar, iz=dizi.DiziIzi())
    for sahte in ([], object(), True):
        with pytest.raises(TypeError, match="DiziIzi"):
            _dizi("H2", kimlik, kk, kr, iz=sahte)

    class AltIz(dizi.DiziIzi):
        pass

    with pytest.raises(TypeError, match="DiziIzi"):
        _dizi("H2", kimlik, kk, kr, iz=AltIz())


def test_iz_onay_kumesinde_acik_kosu_olsa_bile_reddedilir(tmp_path):
    yol = tmp_path / "onay_gecici.md"
    yol.write_text("bas\n", encoding="utf-8")
    gecici_kayit(yol)
    kimlik, _ = dunya(683, "2025-03-01", "2026-01-31 20:00")
    with kosu("H2", "C2"):
        with pytest.raises(TypeError, match="KESIF"):
            _dizi("H2", kimlik, *_kaynaklar("kapi", "H2", kimlik, "C2"), kume="C2", iz=dizi.DiziIzi())


def test_iz_tek_diziye_baglanir_boyut_vermez_serilesmez():
    kimlik, _ = dunya(684, "2021-01-01", "2021-03-31 20:00")
    iz = dizi.DiziIzi()
    _dizi("H2", kimlik, *_kaynaklar("kapi", "H2", kimlik), iz=iz)
    with pytest.raises(ValueError, match="tek bir diziye"):
        _dizi("H2", kimlik, *_kaynaklar("kapi", "H2", kimlik), iz=iz)
    assert repr(iz) == "DiziIzi()" and not hasattr(iz, "__len__")
    with pytest.raises(TypeError):
        pickle.dumps(iz)
