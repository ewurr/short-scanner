"""P2c-2, D-C2 (tasarim notu `p2c2_tasarim.md` §4.2): imzali kaynaklarla kosan dizide `zamanlar` hipotez izgarasinin tamami,
donem sinirlari evren tablosunun kaydidir. Keyfi cagrilabilirle (yalnizca pytest) kosan dizi muaftir.
Deger ve olay sayisi yazilmaz. Aga cikmaz.
"""

from __future__ import annotations

import pandas as pd
import pytest

import config
from data import dizi, pozisyon, sinyal
from data import _skaler_referans as ref
from data import referans_kaynagi as rk
from esitlik_yardimcisi import H4, dunya

GUN = pd.Timedelta(days=1)


def _y(hipotez):
    return dict(sinyal.izgara(hipotez)[0])


def _kaynaklar(aile, hipotez, kimlik):
    if aile == "referans":
        return rk.referans_kaynaklari(ref, hipotez, _y(hipotez), kume="KESIF", **kimlik)
    return (pozisyon.kosul_kaynagi(hipotez, _y(hipotez), kume="KESIF", **kimlik),
            pozisyon.karar_kaynagi(hipotez, _y(hipotez), kume="KESIF", **kimlik))


def _cagir(hipotez, kimlik, kosul, karar, zamanlar=None, **ek):
    bar = config.HIPOTEZ_IZGARASI[hipotez]
    bas, bitis, _ = pozisyon.donem_kaydi(kimlik["sembol"], 0)
    izgara = pozisyon.hipotez_izgarasi_barlari(hipotez, kume="KESIF", **kimlik)
    arg = dict(birincil_ufuk=config.BIRINCIL_UFUK[bar], kosul=kosul, karar=karar, kume="KESIF", donem_baslangic=bas,
               donem_bitis=bitis, **kimlik)
    arg.update(ek)
    return dizi.olay_dizisi(hipotez, _y(hipotez), izgara if zamanlar is None else zamanlar(izgara), bar, **arg)


BOZUK = {
    "dilim_bas": lambda z: z[:200],
    "dilim_son": lambda z: z[30:],
    "ortadan_bir_bar_eksik": lambda z: z[:50].append(z[51:]),
    "fazla_bar": lambda z: z.append(pd.DatetimeIndex([z[-1] + (z[-1] - z[-2])])),
    "bos": lambda z: z[:0],
    "kaymis_30sn": lambda z: z[:-1].append(pd.DatetimeIndex([z[-1] + pd.Timedelta(seconds=30)])),
    "suzulmus": lambda z: z[::2],
}


@pytest.mark.parametrize("hipotez", ["H1", "H2", "H3"])
@pytest.mark.parametrize("aile", ["kapi", "referans"])
@pytest.mark.parametrize("bozma", sorted(BOZUK))
def test_kaynakla_kosan_dizide_izgaranin_tamami_gerekir(hipotez, aile, bozma):
    kimlik, _ = dunya(671, "2021-01-01", "2021-08-31 20:00")
    with pytest.raises(ValueError, match="izgara|gun acilisi"):
        _cagir(hipotez, kimlik, *_kaynaklar(aile, hipotez, kimlik), zamanlar=BOZUK[bozma])


@pytest.mark.parametrize("aile", ["kapi", "referans"])
@pytest.mark.parametrize("ek", [{"donem_baslangic": -H4}, {"donem_baslangic": H4}, {"donem_bitis": H4}, {"donem_bitis": -H4}])
def test_kaynakla_kosan_dizide_donem_sinirlari_tablodandir(aile, ek):
    kimlik, _ = dunya(672, "2021-01-01", "2021-08-31 20:00")
    bas, bitis, _ = pozisyon.donem_kaydi(kimlik["sembol"], 0)
    (ad, kayma), = ek.items()
    with pytest.raises(ValueError, match="tablo"):
        _cagir("H2", kimlik, *_kaynaklar(aile, "H2", kimlik), **{ad: {"donem_baslangic": bas, "donem_bitis": bitis}[ad] + kayma})


def test_tam_izgara_ve_tablo_sinirlari_kabul_edilir_utc_disi_dilim_reddedilir():
    """Olumlu kontrol. Ayni anlar UTC disi saat diliminde verilirse kaynak reddeder (`pozisyon._utc_sinyal_zamani`)."""
    kimlik, _ = dunya(673, "2021-01-01", "2021-08-31 20:00")
    assert isinstance(_cagir("H2", kimlik, *_kaynaklar("kapi", "H2", kimlik)), dizi.DiziSonucu)
    with pytest.raises(ValueError, match="UTC"):
        _cagir("H2", kimlik, *_kaynaklar("kapi", "H2", kimlik), zamanlar=lambda z: z.tz_convert("Europe/Istanbul"))


def test_keyfi_cagrilabilirle_kosan_dizi_muaftir_karisik_cagri_da():
    kimlik, _ = dunya(674, "2021-01-01", "2021-08-31 20:00")
    kk, kr = _kaynaklar("kapi", "H2", kimlik)
    for kosul, karar in ((lambda t, c: False, lambda t, c: None), (kk, lambda t, c: None), (lambda t, c: False, kr)):
        try:
            sonuc = _cagir("H2", kimlik, kosul, karar, zamanlar=lambda z: z[:40])
        except TypeError:
            pytest.fail("muaf cagri reddedildi")
        assert isinstance(sonuc, dizi.DiziSonucu)
