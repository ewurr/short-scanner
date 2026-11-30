"""P2c-1 (arastirma tarafinin karari, RESULTS §16.2 "1d tolerans payli t"): dizinin `kosul`a verdigi butun t'ler
`pozisyon.hipotez_izgarasi_barlari` icindedir.

Bilinen fark: 1d'de tolerans payli t'de (gun acilisi + 30 sn) skaler `None` verir, seri yol `KeyError` ile durur
(`tests/test_p2c1_kosul_serisi.py::test_A4_satiri_olmayan_t_dort_durum_ve_tolerans`). Bu dosya farkin dizi yolundan
erisilemez oldugunu gosterir: dizi, verilen izgaranin barlarini KAYDIRMADAN sorar ve 1d izgara barlari gun acilisina tam
hizalidir. Kapsam disi: dizinin `zamanlar` argumani kaynaga bagli degildir (D-C2 (P2c-1)); izgarayi cagiran verir.
Deger, olay sayisi ve kosulun dogru oldugu bar sayisi yazilmaz. Aga cikmaz.
"""

from __future__ import annotations

import pandas as pd
import pytest

import config
from data import dizi, pozisyon, sinyal
from esitlik_yardimcisi import dunya

H3_SON = "2021-11-26 20:00"


def _kaydet(hipotez, kimlik, zamanlar, sorulan=None):
    """Gercek kosul kaynagini saran kaydedici ile dizi. Doner: `kosul`a verilen (t, capa) ciftleri. Karar test onayidir:
    onay beklemeyi ve H1 izlemesinin sonunu da calistirir."""
    y = dict(sinyal.izgara(hipotez)[0])
    kk = pozisyon.kosul_kaynagi(hipotez, y, kume="KESIF", **kimlik)
    sorulan = [] if sorulan is None else sorulan

    def kosul(t, capa):
        sorulan.append((t, capa))
        return kk(t, capa)

    def karar(t, capa):
        return pozisyon._test_onayi(hipotez=hipotez, yapilandirma=y, t=t, rol="olay", capa=capa, kume="KESIF", **kimlik)

    bar = config.HIPOTEZ_IZGARASI[hipotez]
    bas, bitis, _ = pozisyon.donem_kaydi(kimlik["sembol"], kimlik["donem_no"])
    dizi.olay_dizisi(hipotez, y, zamanlar, bar, birincil_ufuk=config.BIRINCIL_UFUK[bar], kosul=kosul, karar=karar,
                     kume="KESIF", donem_baslangic=bas, donem_bitis=bitis, **kimlik)
    return sorulan


@pytest.mark.parametrize("hipotez", ["H1", "H2", "H3"])
def test_dizinin_kosula_verdigi_butun_t_ler_hipotez_izgarasinda(hipotez):
    """Sorulan her t (ve H1 capasi) izgara baridir: nanosaniye duzeyinde uyelik (tolerans yok), saat dilimi UTC. Donem
    ici bosluklu ve bozuk hucreli dunya."""
    kimlik, _ = dunya(641, "2021-01-01", H3_SON)
    izgara = pozisyon.hipotez_izgarasi_barlari(hipotez, kume="KESIF", **kimlik)
    izgara_ns = {int(t.value) for t in izgara}
    sorulan = _kaydet(hipotez, kimlik, izgara)
    assert sorulan
    assert all(int(t.value) in izgara_ns for t, _ in sorulan)
    capalar = [c for _, c in sorulan if c is not None]
    assert all(int(c.value) in izgara_ns for c in capalar)
    assert bool(capalar) == (hipotez in sinyal.CAPALI_HIPOTEZLER)       # H1: teyit yolu da sorulmus
    if hipotez == "H3":
        # 1d izgara barlari gun acilisina tam hizali: tolerans payli t dizi yolundan olusamaz.
        assert all(t == t.normalize() and t.tzinfo is not None for t, _ in sorulan)


def test_tolerans_payli_1d_izgara_disaridan_verilirse_dizi_kosulu_sormadan_reddeder():
    """Izgara yardimcidan ALINMAZ, barlar 30 sn kaydirilirsa: dizi yuruyusten once `ValueError` verir
    (`pencere.donem_ici_mi`: 1d bar zamani gun acilisi olmali) ve `kosul` hic sorulmaz. Seri yolun `KeyError`i dizi
    uzerinden disaridan verilen izgarayla da olusmaz."""
    kimlik, _ = dunya(641, "2021-01-01", H3_SON)
    izgara = pozisyon.hipotez_izgarasi_barlari("H3", kume="KESIF", **kimlik)
    kaymis = [t + pd.Timedelta(seconds=30) for t in izgara[1:]]
    sorulan = []
    with pytest.raises(ValueError, match="1d bar zamani gun acilisi olmali"):
        _kaydet("H3", kimlik, kaymis, sorulan)
    assert sorulan == []
