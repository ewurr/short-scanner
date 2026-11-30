"""P2c-2: iki asamali akis (`data/olay_kumesi.py`, `pozisyon.K2BitDizisi`, `ornekleme.k2_adaylarini_kur`; tasarim notu
`p2c2_tasarim.md` §3, kararlar `p2c2_kararlar.md` S7-S10, S14, B).

  - A asamasi: sembolun olay kumesi = kumeyle kesisen her donemde dizi; kumenin TAMAMI (eksik, fazla, tekrarli sembol hata).
  - K1 (S9, G12): ayni coin, butun donemler; mesafe zamanla; sira degismez.
  - K2 (G9): adaylik imzali bitlerden, nesneli yolla ayni; nesne yalnizca orneklenen adayda; sert hata, yeniden cekim yok.
Deger, olay sayisi ve aday sayisi yazilmaz. Aga cikmaz.
"""

from __future__ import annotations

import copy
import pickle
from types import MappingProxyType

import numpy as np
import pandas as pd
import pytest

import config
from data import _skaler_referans as ref
from data import dizi, kume_bellegi, olay_kumesi, ornekleme, pencere, pozisyon, sinyal, split
from data import referans_kaynagi as rk
from dizi_yardimcisi import tek_olay
from esitlik_yardimcisi import H4, dunya, karar_cagrisi
from kapi_yardimcisi import SENTETIK_DONEMLER, SENTETIK_GRUPLAR, SENTETIK_VERI, veri
from onay_yardimcisi import gecici_kayit, kosu
from ornekleme_yardimcisi import k1_adaylari_kur

GUN = pd.Timedelta(days=1)
BAS, SON = "2021-01-01", "2021-07-31 20:00"
H3_SON = "2021-11-26 20:00"


def _y(hipotez, i=0):
    return dict(sinyal.izgara(hipotez)[i])


def _yk(hipotez, i=0):
    return sinyal.yapilandirma_kimligi(hipotez, _y(hipotez, i))


def _evren(monkeypatch, semboller):
    """Evren tablosu yalnizca verilen sentetik semboller (KumeOlaylari ve K2 tamlik olcutu)."""
    semboller = set(semboller)

    def kayitlar():
        return (MappingProxyType({k: v for k, v in SENTETIK_DONEMLER.items() if k[0] in semboller}),
                MappingProxyType({s: g for s, g in SENTETIK_GRUPLAR.items() if s in semboller}))

    monkeypatch.setattr(pozisyon, "_kayitlar", kayitlar)


@pytest.fixture
def uc_sembol(monkeypatch):
    """Ayni takvimde uc A sembolu ve bir B sembolu."""
    s = [dunya(t, BAS, SON)[0]["sembol"] for t in (711, 712, 713)]
    m, f = SENTETIK_VERI[s[0]]
    b, e, fy = SENTETIK_DONEMLER[(s[0], 0)]
    bgrubu = veri(m.copy(), f.copy(), b, e, ham=True, funding_yok=fy, grup="B")["sembol"]
    _evren(monkeypatch, s + [bgrubu])
    return s, bgrubu


def _kume(hipotez, semboller, i=0):
    return olay_kumesi.kume_olaylari([olay_kumesi.sembol_olaylari(hipotez, _y(hipotez, i), kume="KESIF", sembol=s)
                                      for s in semboller])


def _bit_dizileri(hipotez, semboller, i=0):
    return [pozisyon.k2_bit_dizisi(hipotez, _y(hipotez, i), kume="KESIF", sembol=s, donem_no=no)
            for s in semboller for no in pozisyon.donem_numaralari(s, "KESIF")]


class _SplitVekili:
    def __init__(self, **degisen):
        self.__dict__.update(degisen)

    def __getattr__(self, ad):
        return getattr(split, ad)


# --- Kumenin sembolleri ve donemleri --------------------------------------------------------------------------------

def test_kume_donemleri_tablodan_grup_ve_kesisimle(monkeypatch):
    a = dunya(714, "2021-01-01", "2021-02-28 20:00")[0]["sembol"]
    b = dunya(715, "2021-01-01", "2021-02-28 20:00")[0]["sembol"]
    c = dunya(716, "2021-01-01", "2021-02-28 20:00")[0]["sembol"]
    SENTETIK_GRUPLAR[b] = "B"
    utc = lambda x: pd.Timestamp(x, tz="UTC")  # noqa: E731
    SENTETIK_DONEMLER[(a, 2)] = (utc("2025-08-31 00:00"), utc("2025-12-31 20:00"), False)
    SENTETIK_DONEMLER[(a, 1)] = (utc("2021-04-01"), utc("2021-05-31 20:00"), False)
    SENTETIK_DONEMLER[(c, 0)] = (utc("2025-09-01 00:00"), utc("2025-12-31 20:00"), False)
    _evren(monkeypatch, [a, b, c])
    assert dict(pozisyon.kume_donemleri("KESIF")) == {a: (0, 1, 2)}
    assert dict(pozisyon.kume_donemleri("C1")) == {b: (0,)}
    assert dict(pozisyon.kume_donemleri("C2")) == {a: (2,), c: (0,)}
    assert pozisyon.kume_sembolleri("KESIF") == (a,) and pozisyon.donem_numaralari(b, "KESIF") == ()
    for kotu in ("CX", None):
        with pytest.raises((ValueError, TypeError)):
            pozisyon.kume_donemleri(kotu)
    with pytest.raises(TypeError):
        pozisyon.donem_numaralari(None, "KESIF")


def test_kume_donemleri_gercek_tabloda_haric_ve_B_grubunu_icermez():
    """Gercek evren ve bolme tablosu (bar okunmaz): KESIF'in butun sembolleri A grubunda."""
    donemler, gruplar = pozisyon._kayitlar()
    tablo = pozisyon.kume_donemleri("KESIF")
    assert tablo and {gruplar[s] for s in tablo} == {"A"}
    assert all((s, no) in donemler for s, nolar in tablo.items() for no in nolar)


# --- A asamasi -------------------------------------------------------------------------------------------------------

def _iki_donemli(monkeypatch, tohum1, son1, tohum2, bas2, son2):
    """Tek sembol, iki listeleme donemi (dunyalarin birlesimi)."""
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


def test_sembol_olaylari_her_donemin_dizisidir_bekleme_donemler_arasi_tasinmaz(monkeypatch):
    s = _iki_donemli(monkeypatch, 717, "2021-07-31 20:00", 718, "2021-08-10", "2022-03-31 20:00")
    for hipotez in ("H1", "H2"):
        tanim = pencere.hipotez_ufuklari(hipotez)
        d = olay_kumesi.sembol_olaylari(hipotez, _y(hipotez), kume="KESIF", sembol=s)
        assert d.kimlik == (hipotez, _yk(hipotez), "KESIF", s) and d.donemler == (0, 1)
        beklenen = []
        for no in (0, 1):
            k = dict(kume="KESIF", sembol=s, donem_no=no)
            bas, bitis, _ = pozisyon.donem_kaydi(s, no)
            beklenen += dizi.olay_dizisi(hipotez, _y(hipotez), pozisyon.hipotez_izgarasi_barlari(hipotez, **k), tanim.bar,
                                         birincil_ufuk=tanim.birincil, kosul=pozisyon.kosul_kaynagi(hipotez, _y(hipotez), **k),
                                         karar=pozisyon.karar_kaynagi(hipotez, _y(hipotez), **k), donem_baslangic=bas,
                                         donem_bitis=bitis, **k).olaylar
        assert list(d.olaylar()) == beklenen
        assert {o.pozisyon.donem_no for o in d.olaylar()} == {0, 1}, "kurulum: iki donemde de olay olmali"


def test_sembol_olaylari_dokuz_yapilandirma_ayri_kume(uc_sembol):
    s = uc_sembol[0][0]
    kumeler = [olay_kumesi.sembol_olaylari("H2", dict(y), kume="KESIF", sembol=s) for y in sinyal.izgara("H2")]
    assert len({d.kimlik for d in kumeler}) == 9
    for d in kumeler:
        assert {o.pozisyon.yapilandirma for o in d.olaylar()} <= {d.kimlik[1]}


def test_sembol_olaylari_yalnizca_kapi_ailesinden_ve_imzali(uc_sembol):
    (s, *_), bgrubu = uc_sembol
    d = olay_kumesi.sembol_olaylari("H2", _y("H2"), kume="KESIF", sembol=s)
    assert d.olaylar() and not any(rk.referans_imzali(o.pozisyon) for o in d.olaylar())
    with pytest.raises(TypeError):
        olay_kumesi.SembolOlaylari(object(), d.kimlik, d.donemler, (), 0)
    with pytest.raises(AttributeError):
        d.baska = 1
    with pytest.raises(AttributeError):
        del d._SembolOlaylari__olaylar
    with pytest.raises(TypeError):
        pickle.dumps(d)
    assert copy.copy(d) is d and copy.deepcopy(d) is d
    with pytest.raises(ValueError):
        olay_kumesi.sembol_olaylari("H2", _y("H2"), kume="KESIF", sembol=bgrubu)       # B grubu KESIF'e ait degil
    object.__setattr__(d, "_SembolOlaylari__olaylar", ())
    with pytest.raises(ValueError, match="imza"):
        d.olaylar()


def test_olay_kumeleri_kosu_acilip_kapaninca_okunamaz(uc_sembol):
    semboller, _ = uc_sembol
    tek = olay_kumesi.sembol_olaylari("H2", _y("H2"), kume="KESIF", sembol=semboller[0])
    hepsi = _kume("H2", semboller)
    bit = pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", sembol=semboller[0], donem_no=0)
    kume_bellegi.temizle()
    t = pd.Timestamp("2021-03-01", tz="UTC")
    for oku in (tek.olaylar, lambda: hepsi.sembolun(semboller[0]), lambda: hepsi.barin(t), hepsi.semboller,
                lambda: bit.bit(t), bit.bitler, bit.zamanlar, lambda: pozisyon.k2_bit_dogrula(bit)):
        with pytest.raises(pozisyon.SeriEskidi):
            oku()


def test_olay_kumesi_veri_hatasinda_sembolu_atlamaz(uc_sembol):
    """G10: `OlayOlusmaz` disi hata yukari cikar."""
    (s, *_), _ = uc_sembol
    m, f = SENTETIK_VERI[s]
    m = m.copy()
    m.loc[700, ["open", "high", "low", "close"]] = 0.0
    SENTETIK_VERI[s] = (m, f)
    kume_bellegi.temizle()
    with pytest.raises(ValueError):
        olay_kumesi.sembol_olaylari("H2", _y("H2"), kume="KESIF", sembol=s)


def test_kume_olaylari_tamlik_eksik_fazla_tekrarli_karisik_reddedilir(uc_sembol, monkeypatch):
    semboller, bgrubu = uc_sembol
    parcalar = [olay_kumesi.sembol_olaylari("H2", _y("H2"), kume="KESIF", sembol=s) for s in semboller]
    tam = olay_kumesi.kume_olaylari(parcalar)
    assert tam.semboller() == tuple(sorted(semboller)) and tam.kimlik == ("H2", _yk("H2"), "KESIF")
    baska = olay_kumesi.sembol_olaylari("H2", _y("H2", 1), kume="KESIF", sembol=semboller[0])
    for kotu in (parcalar[:2], parcalar + parcalar[:1], [], [baska] + parcalar[1:]):
        with pytest.raises(ValueError):
            olay_kumesi.kume_olaylari(kotu)
    for kotu in ([p.olaylar() for p in parcalar], [object()]):
        with pytest.raises(TypeError):
            olay_kumesi.kume_olaylari(kotu)
    with pytest.raises(TypeError):
        olay_kumesi.KumeOlaylari(object(), tam.kimlik, {}, 0)
    with pytest.raises(AttributeError):
        tam.baska = 1
    with pytest.raises(TypeError):
        pickle.dumps(tam)
    with pytest.raises(ValueError):
        tam.sembolun("BASKAUSDT")
    # Tabloda yeni bir donem belirirse eski parca artik tam degildir.
    SENTETIK_DONEMLER[(semboller[0], 1)] = SENTETIK_DONEMLER[(semboller[0], 0)]
    try:
        with pytest.raises(ValueError, match="donem"):
            olay_kumesi.kume_olaylari(parcalar)
    finally:
        del SENTETIK_DONEMLER[(semboller[0], 1)]


def test_kume_olaylari_barin_ve_sembolun_ayni_olaylari_verir(uc_sembol):
    semboller, _ = uc_sembol
    tam = _kume("H2", semboller)
    hepsi = [o for s in semboller for o in tam.sembolun(s)]
    barlar = {o.zaman for o in hepsi}
    assert {id(o) for t in barlar for o in tam.barin(t)} == {id(o) for o in hepsi}
    assert tam.barin(max(barlar) + H4 / 2) == ()
    z = next(iter(barlar))
    object.__setattr__(tam, "_KumeOlaylari__barlar", MappingProxyType({int(z.value): ()}))
    with pytest.raises(ValueError, match="imza"):
        tam.barin(z)


# --- K1: S9 ve G12 ------------------------------------------------------------------------------------------------------

def _k1(hipotez, s, donem_no=0, i=0):
    """K1 adaylari (G12): once kapinin onayi (K1 serisi), sonra donem birligi (`adaylari_kur`)."""
    seri = pozisyon.kapi_serisi(hipotez, _y(hipotez, i), "K1", kume="KESIF", sembol=s, donem_no=donem_no)
    z = seri.zamanlar()
    return ornekleme.adaylari_kur([seri.pozisyon(t) for t, b in zip(z, seri.onay_bitleri()) if b], rol="K1", hipotez=hipotez,
                                  yapilandirma=_y(hipotez, i), kume="KESIF", sembol=s, donem_no=donem_no)


def _ayikla(adaylar, olaylar, hipotez):
    tanim = pencere.hipotez_ufuklari(hipotez)
    return ornekleme.k1_adaylari(adaylar, olaylar, tanim.birincil, tanim.bar)


@pytest.mark.parametrize("hipotez", ["H1", "H2"])
def test_G12_K1_kapi_onayi_donem_ve_uzaklik_sirasi_bagimsiz_hesapla_ayni(uc_sembol, hipotez):
    """Kume yolundan gelen K1 havuzu = kapinin onayladigi barlar eksi ayni coinin olaylarina birincil ufuktan yakin olanlar
    (bagimsiz hesap, ZAMANLA)."""
    semboller, _ = uc_sembol
    tam = _kume(hipotez, semboller)
    for s in semboller:
        adaylar = _k1(hipotez, s)
        kalan = _ayikla(adaylar, tam, hipotez)
        mesafe = config.BIRINCIL_UFUK["4h"] * H4
        olaylar = [o.zaman for o in tam.sembolun(s)]
        assert olaylar, "kurulum"
        beklenen = [t for t in adaylar.ogeler if all(abs(t - e) >= mesafe for e in olaylar)]
        assert list(kalan.ogeler) == beklenen and kalan.elendi and len(beklenen) < len(adaylar.ogeler)
        # Ham liste (yalnizca pytest) ile ayni sonuc.
        assert list(_ayikla(adaylar, tam.sembolun(s), hipotez).ogeler) == beklenen


def test_S9_i_baska_coinin_ayni_zamandaki_olayi_K1_havuzunu_degistirmez(uc_sembol, monkeypatch):
    """(i) Ayni coinin olaylari sabitken baska coinlerin olay kumesi degisir; K1 havuzu degismez. Baska coinin olayi ham
    listeyle verilirse reddedilir."""
    semboller, _ = uc_sembol
    s = semboller[0]
    tam = _kume("H2", semboller)
    once = _ayikla(_k1("H2", s), tam, "H2").ogeler
    baska = [o for x in semboller[1:] for o in tam.sembolun(x)]
    _evren(monkeypatch, [s])                       # evrende yalnizca bu coin: baska coinlerin olaylari kumede yok
    assert _ayikla(_k1("H2", s), _kume("H2", [s]), "H2").ogeler == once
    assert baska and any(abs(o.zaman - t) < 18 * H4 for o in baska for t in once), "kurulum: baska coinin olayi havuza yakin"
    with pytest.raises(ValueError, match="coin"):
        _ayikla(_k1("H2", s), [baska[0]], "H2")


def test_S9_ii_H3_ayni_coinin_baska_donemindeki_yakin_olayi_dislar(monkeypatch):
    """(ii) H3, 8 gunluk donem boleni bosluk: ilk donemin son gunlerindeki olay, ikinci donemin basindaki adaylari birincil
    ufuktan (14 gun) yakinsa dislar. Olay gercek kapi ve diziden; ikinci donemin adaylari test onayi (gercek kapida ilk
    gunler uygunluk ve pencere tamligi yuzunden aday degildir)."""
    k, _ = dunya(719, BAS, H3_SON)
    s = k["sembol"]
    _evren(monkeypatch, [s])
    olaylar = olay_kumesi.sembol_olaylari("H3", _y("H3"), kume="KESIF", sembol=s).olaylar()
    assert olaylar, "kurulum"
    e = olaylar[0].zaman
    bas, _, fy = SENTETIK_DONEMLER[(s, 0)]
    son0 = e + 2 * GUN + 20 * pd.Timedelta(hours=1)
    bas1 = (son0 + 4 * pd.Timedelta(hours=1)) + 8 * GUN
    m, f = SENTETIK_VERI[s]
    z = pd.DatetimeIndex(m["open_time"])
    SENTETIK_VERI[s] = (m.loc[(z <= son0) | (z >= bas1)].reset_index(drop=True), f)
    SENTETIK_DONEMLER[(s, 0)] = (bas, son0, fy)
    SENTETIK_DONEMLER[(s, 1)] = (bas1, pd.Timestamp(H3_SON, tz="UTC"), fy)
    kume_bellegi.temizle()
    tam = _kume("H3", [s])
    assert e in [o.zaman for o in tam.sembolun(s)] and {o.pozisyon.donem_no for o in tam.sembolun(s)} >= {0}
    gunler = pd.date_range(bas1, periods=20, freq="D")
    adaylar = k1_adaylari_kur(gunler, hipotez="H3", yapilandirma=_y("H3"), sembol=s, donem_no=1)
    kalan = set(_ayikla(adaylar, tam, "H3").ogeler)
    digerleri = [o.zaman for o in tam.sembolun(s) if o.zaman != e]
    yakin = [t for t in gunler if t - e < 14 * GUN]
    assert yakin and not kalan & set(yakin)
    uzak = [t for t in gunler if t - e >= 14 * GUN and all(abs(t - x) >= 14 * GUN for x in digerleri)]
    assert uzak and set(uzak) <= kalan            # tam ufuk mesafesi yakin sayilmaz (rev.12)
    assert any(t - e == 14 * GUN for t in gunler)


def test_S9_iii_mesafe_zamanla_olculur_izgara_boslugu_varken():
    """(iii) Adaylar arasinda bosluk: listede olaya 17 adimdan yakin ama ZAMANDA 18 adim ve uzagi olan bar kalir; listede
    uzak olan ama zamanda yakin bar yoktur."""
    e = pd.Timestamp("2021-03-10", tz="UTC")
    olay = tek_olay(e, hipotez="H2", sembol="AAVEUSDT")
    barlar = [e + k * H4 for k in range(1, 60) if not 3 <= k <= 14]          # 12 barlik bosluk
    adaylar = k1_adaylari_kur(barlar, hipotez="H2", sembol="AAVEUSDT")
    kalan = list(ornekleme.k1_adaylari(adaylar, [olay], 18, "4h").ogeler)
    assert kalan == [t for t in barlar if t - e >= 18 * H4]
    assert barlar.index(kalan[0]) < 17                                       # listede 17 adimdan yakin


def test_ham_olay_listesi_yalnizca_pytest_te_kabul_edilir(uc_sembol, monkeypatch):
    semboller, _ = uc_sembol
    s = semboller[0]
    tam = _kume("H2", semboller)
    k1 = _k1("H2", s)
    k2 = ornekleme.k2_adaylarini_kur(_bit_dizileri("H2", semboller), bar_zamani=tam.sembolun(s)[0].zaman, hipotez="H2",
                                     yapilandirma=_y("H2"), kume="KESIF")
    monkeypatch.setattr(ornekleme, "split_modulu", _SplitVekili(_pytest_testi=lambda: None))
    for liste in ([], list(tam.sembolun(s))):
        with pytest.raises(TypeError, match="KumeOlaylari"):
            _ayikla(k1, liste, "H2")
        with pytest.raises(TypeError, match="KumeOlaylari"):
            ornekleme.k2_adaylari(k2, liste, olay_sembolu=s)
    _ayikla(k1, tam, "H2")
    ornekleme.k2_adaylari(k2, tam, olay_sembolu=s)
    with pytest.raises(ValueError, match="demet"):
        _ayikla(k1, _kume("H2", semboller, 1), "H2")


# --- K2 bit dizisi -------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("hipotez", ["H1", "H2", "H3"])
def test_k2_bit_dizisi_kapinin_onay_bitleridir(hipotez):
    k, _ = dunya(720, BAS, H3_SON if hipotez == "H3" else SON)
    d = pozisyon.k2_bit_dizisi(hipotez, _y(hipotez), kume="KESIF", **k)
    seri = pozisyon.kapi_serisi(hipotez, _y(hipotez), "K2", kume="KESIF", **k)
    z = seri.zamanlar()
    assert d.zamanlar().equals(z) and d.bitler().tolist() == seri.onay_bitleri().tolist()
    assert set(d.bitler().tolist()) == {True, False}, "kurulum: iki deger de gorulmeli"
    assert [d.bit(t) for t in z[::7]] == seri.onay_bitleri()[::7].tolist()
    assert pozisyon.k2_bitleri(hipotez, _y(hipotez), kume="KESIF", **k, zamanlar=z).tolist() == d.bitler().tolist()
    assert d.kimlik == ("k2_bit", "KESIF", k["sembol"], 0, hipotez, _yk(hipotez))
    # Izgara disi t: 0.
    for t in (z[0] - pencere.adim(config.HIPOTEZ_IZGARASI[hipotez]), z[-1] + 400 * GUN, z[10] + pd.Timedelta(hours=1)):
        assert d.bit(t) is False
    with pytest.raises((TypeError, ValueError)):
        d.bit(pd.Timestamp("2021-03-01"))


def test_k2_bit_dizisi_imzali_degistirilemez(uc_sembol):
    (s, *_), _ = uc_sembol
    d = pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", sembol=s, donem_no=0)
    with pytest.raises(TypeError):
        pozisyon.K2BitDizisi(object(), d.kimlik, 0, d.zamanlar(), d.bitler(), grup_disi=False)
    with pytest.raises(AttributeError):
        d.x = 1
    with pytest.raises(AttributeError):
        del d._K2BitDizisi__bitler
    with pytest.raises(TypeError):
        pickle.dumps(d)
    assert copy.copy(d) is d and copy.deepcopy(d) is d
    z, bitler = d.zamanlar(), d.bitler()
    bitler[:] = True                                        # donen dizi kopyadir
    assert not d.bitler().all()
    i = int(np.nonzero(~d.bitler())[0][0])
    ters = tuple(True if j == i else bool(b) for j, b in enumerate(d.bitler()))
    object.__setattr__(d, "_K2BitDizisi__bitler", ters)
    for oku in (lambda: d.bit(z[i]), d.bitler):
        with pytest.raises(ValueError, match="imza"):
            oku()
    object.__setattr__(d, "_K2BitDizisi__kimlik", ("k2_bit", "KESIF", "BASKAUSDT", 0, "H2", _yk("H2")))
    with pytest.raises(ValueError, match="imza"):
        pozisyon.k2_bit_dogrula(d)


def test_k2_bit_dizisi_B_grubunda_satirsiz_veri_okunmaz(uc_sembol, monkeypatch):
    semboller, bgrubu = uc_sembol

    def yasak(*a, **k):
        raise AssertionError("B grubu icin veri okunmamali")

    for ad in ("_veri_yukle", "_karar_girdisi", "_karar_verisi"):
        monkeypatch.setattr(pozisyon, ad, yasak)
    d = pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="KESIF", sembol=bgrubu, donem_no=0)
    assert len(d.zamanlar()) == 0 and d.bit(pd.Timestamp("2021-03-01", tz="UTC")) is False


def test_k2_bit_dizisi_onay_kumesinde_acik_kosu_ister(tmp_path):
    yol = tmp_path / "onay_gecici.md"
    yol.write_text("bas\n", encoding="utf-8")
    gecici_kayit(yol)
    k, _ = dunya(721, "2025-03-01", "2026-01-31 20:00")
    with pytest.raises(Exception) as hata:
        pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="C2", **k)
    assert isinstance(hata.value, (split.OnayGerekli, split.OnayUyusmazligi))
    with kosu("H2", "C2"):
        d = pozisyon.k2_bit_dizisi("H2", _y("H2"), kume="C2", **k)
        t = d.zamanlar()[50]
        d.bit(t)
    with pytest.raises((split.OnayGerekli, split.OnayUyusmazligi, pozisyon.SeriEskidi)):
        d.bit(t)


@pytest.mark.parametrize("hipotez", ["H1", "H2", "H3"])
def test_S10_K2_bitleri_sinif_icinde_ayni_REFERANSIN_kendisiyle(hipotez):
    """Kararlar S10: gercek veri kosusundaki sinif kisayolunun dayanagi. Her yapilandirma icin referans AYRI cagrilir;
    H1 ve H3'te dokuz yapilandirmanin, H2'de ayni k'nin uc yapilandirmasinin bitleri ayni olmali. Barlar: tohumlu ornek."""
    k, _ = dunya(722, BAS, H3_SON if hipotez == "H3" else "2021-05-31 20:00")
    izgara = pozisyon.hipotez_izgarasi_barlari(hipotez, kume="KESIF", **k)
    sec = sorted(np.random.default_rng(config.TOHUM).choice(len(izgara), size=min(40, len(izgara)), replace=False))
    barlar = [izgara[i] for i in sec]
    bitler: dict = {}
    for y in sinyal.izgara(hipotez):
        sinif = y["k"] if hipotez == "H2" else None
        b = [isinstance(karar_cagrisi(ref, hipotez, k, t, yapilandirma=dict(y), rol="K2"), pozisyon.OnaylanmisPozisyon)
             for t in barlar]
        bitler.setdefault(sinif, []).append(b)
        d = pozisyon.k2_bit_dizisi(hipotez, dict(y), kume="KESIF", **k)
        assert [d.bit(t) for t in barlar] == b                    # bit yolu her yapilandirmada referansla ayni
    assert sorted(len(x) for x in bitler.values()) == ([3, 3, 3] if hipotez == "H2" else [9])
    for sinif, hepsi in bitler.items():
        assert all(b == hepsi[0] for b in hepsi), sinif
        assert set(hepsi[0]) == {True, False}, "kurulum: iki deger de gorulmeli"


# --- K2 adayligi ------------------------------------------------------------------------------------------------------------

def _nesneli(hipotez, semboller, t, i=0):
    onaylar = []
    for s in semboller:
        for no in pozisyon.donem_numaralari(s, "KESIF"):
            x = karar_cagrisi(pozisyon, hipotez, dict(sembol=s, donem_no=no), t, yapilandirma=_y(hipotez, i), rol="K2")
            if isinstance(x, pozisyon.OnaylanmisPozisyon):
                onaylar.append(x)
    return ornekleme.adaylari_kur(onaylar, rol="K2", hipotez=hipotez, yapilandirma=_y(hipotez, i), kume="KESIF", bar_zamani=t)


def test_k2_adaylari_bit_yolu_nesneli_yolla_ayni_B_grubu_havuzda_yok(uc_sembol):
    semboller, bgrubu = uc_sembol
    diziler = _bit_dizileri("H2", semboller)
    tam = _kume("H2", semboller)
    izgara = pozisyon.hipotez_izgarasi_barlari("H2", kume="KESIF", sembol=semboller[0], donem_no=0)
    boy = set()
    for t in list(izgara[::90]) + [o.zaman for s in semboller for o in tam.sembolun(s)]:
        a = ornekleme.k2_adaylarini_kur(diziler, bar_zamani=t, hipotez="H2", yapilandirma=_y("H2"), kume="KESIF")
        b = _nesneli("H2", semboller, t)
        assert a == b and a._imza == b._imza and bgrubu not in a.ogeler
        boy.add(bool(len(a)))
        s = semboller[0]
        x, y = (ornekleme.k2_adaylari(z, tam, olay_sembolu=s) for z in (a, b))
        ureten = {o.pozisyon.sembol for o in tam.barin(t)}
        assert x == y and x.ogeler == tuple(q for q in a.ogeler if q != s and q not in ureten)
    assert boy == {True, False}, "kurulum: aday olan ve olmayan barlar gorulmeli"


def test_k2_adaylarini_kur_tamlik_ve_kimlik(uc_sembol):
    semboller, _ = uc_sembol
    diziler = _bit_dizileri("H2", semboller)
    t = diziler[0].zamanlar()[600]
    ek = dict(bar_zamani=t, hipotez="H2", yapilandirma=_y("H2"), kume="KESIF")
    ornekleme.k2_adaylarini_kur(diziler, **ek)
    baska = pozisyon.k2_bit_dizisi("H2", _y("H2", 1), kume="KESIF", sembol=semboller[0], donem_no=0)
    for kotu in (diziler[:2], diziler + diziler[:1], [], [baska] + diziler[1:]):
        with pytest.raises(ValueError):
            ornekleme.k2_adaylarini_kur(kotu, **ek)
    for kotu in ([d.bitler() for d in diziler], [(d.kimlik, d.bitler()) for d in diziler], [None] * 3):
        with pytest.raises(TypeError):
            ornekleme.k2_adaylarini_kur(kotu, **ek)
    with pytest.raises(ValueError):
        ornekleme.k2_adaylarini_kur(diziler, **{**ek, "hipotez": "H1", "yapilandirma": _y("H1")})
    with pytest.raises(TypeError):
        ornekleme.k2_adaylarini_kur(diziler, **{**ek, "bar_zamani": pd.Timestamp("2021-03-01")})
    # Ayiklanmamis kume ornekelemeye girmez (P-B2).
    tam = _kume("H2", semboller)
    with pytest.raises(ValueError, match="AYIKLANMIS"):
        ornekleme.ornekle(ornekleme.k2_adaylarini_kur(diziler, **ek), olay=tam.sembolun(semboller[0])[0])


def test_k2_iki_donemli_sembol_bitlerin_veyasi(monkeypatch):
    s = _iki_donemli(monkeypatch, 723, "2021-05-31 20:00", 724, "2021-06-10", "2021-11-30 20:00")
    diziler = _bit_dizileri("H2", [s])
    assert [d.kimlik[3] for d in diziler] == [0, 1]
    gorulen = set()
    for d in diziler:
        for t, b in list(zip(d.zamanlar(), d.bitler()))[::25]:
            a = ornekleme.k2_adaylarini_kur(diziler, bar_zamani=t, hipotez="H2", yapilandirma=_y("H2"), kume="KESIF")
            assert (s in a.ogeler) == bool(b)
            gorulen.add((d.kimlik[3], bool(b)))
    assert gorulen == {(0, True), (0, False), (1, True), (1, False)}


def _k2_havuzu(semboller):
    """Bir olayin K2 havuzu (bit yolu): olayin barinda en az bir aday kalan ilk olay."""
    diziler = _bit_dizileri("H2", semboller)
    tam = _kume("H2", semboller)
    for s in semboller:
        for olay in tam.sembolun(s):
            a = ornekleme.k2_adaylarini_kur(diziler, bar_zamani=olay.zaman, hipotez="H2", yapilandirma=_y("H2"), kume="KESIF")
            havuz = ornekleme.ornekle(ornekleme.k2_adaylari(a, tam, olay_sembolu=s), olay=olay)
            if len(havuz):
                return diziler, olay, havuz
    raise AssertionError("kurulum: K2 havuzu dolu bir olay bulunamadi")


def test_G9_nesne_yalnizca_orneklenen_adayda_kurulur_ve_onaylidir(uc_sembol, monkeypatch):
    semboller, _ = uc_sembol
    cagri = []
    asil = pozisyon.k2_aday_pozisyonu

    def casus(*a, **k):
        cagri.append(k["sembol"])
        return asil(*a, **k)

    monkeypatch.setattr(pozisyon, "k2_aday_pozisyonu", casus)
    diziler, olay, havuz = _k2_havuzu(semboller)
    assert cagri == []                                  # adaylik ve ornekleme nesne kurmaz
    kontroller = ornekleme.k2_kontrol_pozisyonlari(havuz, diziler)
    assert cagri == list(havuz.secilenler)
    for s, p in zip(havuz.secilenler, kontroller):
        pozisyon.onay_dogrula(p)
        assert (p.sembol, p.rol, p.kume, p.hipotez, p.yapilandirma) == (s, "K2", "KESIF", "H2", _yk("H2"))
        assert p.plan.sinyal_zamani == olay.zaman


def test_G9_orneklenen_aday_kurulamazsa_sert_hata_yeniden_cekim_yok(uc_sembol, monkeypatch):
    semboller, _ = uc_sembol
    diziler, _, havuz = _k2_havuzu(semboller)
    cekim = []

    def duser(*a, **k):
        raise pozisyon.KontrolAdayiHatasi("bilerek")

    monkeypatch.setattr(pozisyon, "k2_aday_pozisyonu", duser)
    monkeypatch.setattr(np.random, "default_rng", lambda *a, **k: cekim.append(1))
    with pytest.raises(pozisyon.KontrolAdayiHatasi):
        ornekleme.k2_kontrol_pozisyonlari(havuz, diziler)
    assert cekim == []
    with pytest.raises(ValueError):
        ornekleme.k2_kontrol_pozisyonlari(havuz, diziler[:2])


def test_k2_kontrol_pozisyonlari_yalnizca_imzali_K2_havuzu(uc_sembol):
    semboller, _ = uc_sembol
    diziler, olay, _ = _k2_havuzu(semboller)
    tam = _kume("H2", semboller)
    s = olay.pozisyon.sembol
    k1 = ornekleme.ornekle(_ayikla(_k1("H2", s), tam, "H2"), olay=olay)
    with pytest.raises(ValueError):
        ornekleme.k2_kontrol_pozisyonlari(k1, diziler)
    with pytest.raises(TypeError):
        ornekleme.k2_kontrol_pozisyonlari(("AAVEUSDT",), diziler)


def test_tarama_imzali_nesneler_analiz_kodunda_kurulamaz(tmp_path):
    from tarama_yardimcisi import CIKIS_KAPI_DISI_DESENI, ihlaller

    (tmp_path / "study").mkdir()
    ornekler = {"a.py": "pozisyon.K2BitDizisi(g, k)\n", "b.py": "SembolOlaylari(g)\n", "c.py": "x = KumeOlaylari (g)\n",
                "d.py": "d._K2BitDizisi__bitler\n", "e.py": "olay_kumesi._KUME_GIZLI\n"}
    for ad, metin in ornekler.items():
        (tmp_path / "study" / ad).write_text(metin, encoding="utf-8")
    (tmp_path / "study" / "iyi.py").write_text("d = pozisyon.k2_bit_dizisi(h, y)\nk = olay_kumesi.kume_olaylari(x)\n",
                                               encoding="utf-8")
    assert ihlaller(CIKIS_KAPI_DISI_DESENI, kok=tmp_path) == [f"study/{a}" for a in sorted(ornekler)]
    assert ihlaller(CIKIS_KAPI_DISI_DESENI) == []
