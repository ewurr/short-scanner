"""P2c-1 (denetci bulgusu D-B3 (P2c-1), arastirma tarafinin karari): onay kumesi icin kurulan imzali kaynaklar
(`KosulKaynagi`, `KararKaynagi`) ACIK onay kosusu disinda okunamaz. Erisim denetimi kurulumda kalmaz, her okumada calisir;
hata `pencere.OlayOlusmaz` degildir, yani dizi onu ret olarak YUTMAZ.

Sahte onay kosusu (gecici kayit, `onay_yardimcisi`), sentetik dunya. Deger ve olay sayisi yazilmaz. Aga cikmaz.
"""

from __future__ import annotations

import pytest

import config
from data import dizi, pencere, pozisyon, sinyal, split
from esitlik_yardimcisi import dunya
from kapi_yardimcisi import SENTETIK_DONEMLER, SENTETIK_VERI, veri
from onay_yardimcisi import gecici_kayit, kosu

Y = dict(sinyal.izgara("H2")[0])


def _kimlik(kume):
    if kume == "C2":
        return dunya(651, "2025-03-01", "2026-01-31 20:00")[0]
    a, _ = dunya(652, "2021-01-01", "2021-08-31 20:00")
    m, f = SENTETIK_VERI[a["sembol"]]
    b, s, fy = SENTETIK_DONEMLER[(a["sembol"], 0)]
    return veri(m.copy(), f.copy(), b, s, ham=True, funding_yok=fy, grup="B")


def _kaynaklar(kume, kimlik):
    return (pozisyon.kosul_kaynagi("H2", Y, kume=kume, **kimlik), pozisyon.karar_kaynagi("H2", Y, kume=kume, **kimlik))


def _gecici(tmp_path):
    yol = tmp_path / "onay_gecici.md"
    yol.write_text("bas\n", encoding="utf-8")
    gecici_kayit(yol)


@pytest.mark.parametrize("okunmus", [False, True])
@pytest.mark.parametrize("kume", ["C1", "C2"])
def test_onay_kaynagi_acik_onay_kosusu_disinda_okunamaz(tmp_path, kume, okunmus):
    """Kosu icinde okunur (testin ayirt ediciligi); kosu kapaninca iki kaynak da reddeder: kosu icinde hic okunmamis
    kaynak ve seriyi kendi icinde tutan kaynak (`SeriEskidi`)."""
    _gecici(tmp_path)
    kimlik = _kimlik(kume)
    with kosu("H2", kume):
        kk, kr = _kaynaklar(kume, kimlik)
        t = pozisyon.hipotez_izgarasi_barlari("H2", kume=kume, **kimlik)[200]
        if okunmus:
            assert kk(t, None) in (True, False, None)
            try:
                kr(t, None)
            except pencere.OlayOlusmaz:
                pass
    izinli = (split.OnayGerekli, pozisyon.SeriEskidi)
    assert not any(issubclass(s, pencere.OlayOlusmaz) for s in izinli)
    for kaynak in (kk, kr):
        with pytest.raises(izinli):
            kaynak(t, None)
    if okunmus:
        with pytest.raises(pozisyon.SeriEskidi):
            kk(t, None)


@pytest.mark.parametrize("kume", ["C1", "C2"])
def test_dizi_onay_kaynaklariyla_acik_onay_kosusu_disinda_kosamaz(tmp_path, kume):
    """Onay kosusu icinde kurulup disari tasinan kaynaklarla dizi hata verir: ret listesine donen bir sonuc yoktur."""
    _gecici(tmp_path)
    kimlik = _kimlik(kume)
    with kosu("H2", kume):
        kk, kr = _kaynaklar(kume, kimlik)
        izgara = pozisyon.hipotez_izgarasi_barlari("H2", kume=kume, **kimlik)
        bas, bitis, _ = pozisyon.donem_kaydi(kimlik["sembol"], kimlik["donem_no"])
    with pytest.raises((split.OnayGerekli, pozisyon.SeriEskidi)):
        dizi.olay_dizisi("H2", Y, izgara, config.BAR_4H, birincil_ufuk=config.BIRINCIL_UFUK[config.BAR_4H], kosul=kk,
                         karar=kr, sembol=kimlik["sembol"], kume=kume, donem_no=kimlik["donem_no"],
                         donem_baslangic=bas, donem_bitis=bitis)
