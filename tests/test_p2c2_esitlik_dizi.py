"""P2c-2: gercek veri dizi esitligi betigi (`analysis/00_veri_denetimi/esitlik_dizi.py`; tasarim notu `p2c2_tasarim.md` §2,
§3.5, kararlar `p2c2_kararlar.md` S4-S6, S10, S12, S13). Sentetik girdi; deger, olay sayisi yazilmaz. Aga cikmaz.
"""

from __future__ import annotations

import ast
import sys
from dataclasses import replace

import pandas as pd
import pytest

import config
from data import _skaler_referans as ref
from data import dizi, pencere, pozisyon, sinyal, split
from esitlik_yardimcisi import dunya, karar_cagrisi
from tarama_yardimcisi import KOK

sys.path.insert(0, str(KOK / "analysis" / "00_veri_denetimi"))
import esitlik_dizi as ed  # noqa: E402
import esitlik_kapi as ek  # noqa: E402

BAS, KISA, H3_SON = "2021-01-01", "2021-06-30 20:00", "2021-11-26 20:00"
BETIK = KOK / "analysis" / "00_veri_denetimi" / "esitlik_dizi.py"


def _y(hipotez, i=0):
    return dict(sinyal.izgara(hipotez)[i])


def _kur(tohum, hipotez):
    kimlik, _ = dunya(tohum, BAS, H3_SON if hipotez == "H3" else KISA)
    return kimlik, ek.bar_izgarasi(kimlik, hipotez)


def _temiz(s) -> bool:
    return (s.uyusmaz, s.beklenmeyen_referans, s.beklenmeyen_yeni, s.hata) == (False, False, False, "")


# --- dizi birimi -------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("hipotez", ["H1", "H2", "H3"])
def test_dizi_birimi_iki_aile_her_barda_ayni_ve_bos_degil(hipotez):
    kimlik, izgara = _kur(801, hipotez)
    s = ed.dizi_karsilastir(hipotez, _y(hipotez), kimlik, izgara)
    assert s.karsilastirilan == len(izgara) and _temiz(s) and s.iki_taraf_olay
    assert bool(s.capalar) == (hipotez == "H1")


def _gorunum(hipotez, kimlik, izgara):
    kk = pozisyon.kosul_kaynagi(hipotez, _y(hipotez), kume="KESIF", **kimlik)
    kr = pozisyon.karar_kaynagi(hipotez, _y(hipotez), kume="KESIF", **kimlik)
    sonuc, iz = ed._dizi_kos(kk, kr, hipotez, _y(hipotez), kimlik, izgara)
    return sonuc, iz, ed.bar_gorunumu(izgara, sonuc, iz)


def test_bar_gorunumu_izgara_boyunda_sorulmayan_bar_gorulur():
    kimlik, izgara = _kur(802, "H2")
    sonuc, iz, g = _gorunum("H2", kimlik, izgara)
    assert len(g) == len(izgara)
    turler = {(tuple(c[0] for c in cagrilar), tuple(k[0] for k in kayit)) for cagrilar, kayit in g}
    assert {(("kosul",), ()), (("kosul", "karar"), ("olay",))} <= turler
    kimlik, izgara = _kur(802, "H1")
    _, _, g = _gorunum("H1", kimlik, izgara)
    assert ((), (("ret", None, "bekleme_suresi"),)) in g                      # sorulmayan bar: yalnizca dizinin reti


def _boz_olay(p):
    return replace(p, p1=p.p1 * 1.01)


BOZMALAR = {
    "kosul_degeri": lambda x: not x,
    "kosul_turu": lambda x: int(x),
    "ret_mesaji": lambda x: ("hata", x[1], x[2] + "x"),
    "ret_sinifi": lambda x: ("hata", pencere.GirisBariYok, x[2]),
    "pozisyon_alani": _boz_olay,
}


@pytest.mark.parametrize("bozma", sorted(BOZMALAR))
def test_gorunumun_tek_parcasi_bozulunca_uyusmazlik(bozma):
    """Ayirt edicilik: bir bardaki tek parca degisince gorunumler esit degildir."""
    kimlik, izgara = _kur(803, "H2")
    _, _, g = _gorunum("H2", kimlik, izgara)
    sec = {"kosul_degeri": lambda c: c[0] == "kosul" and c[2] is False, "kosul_turu": lambda c: c[0] == "kosul" and c[2] is True,
           "ret_mesaji": lambda c: isinstance(c[2], tuple), "ret_sinifi": lambda c: isinstance(c[2], tuple),
           "pozisyon_alani": lambda c: c[0] == "karar" and not isinstance(c[2], tuple)}[bozma]
    i, j = next((i, j) for i, (cagrilar, _) in enumerate(g) for j, c in enumerate(cagrilar) if sec(c))
    cagrilar, kayit = g[i]
    yeni = cagrilar[:j] + ((cagrilar[j][0], cagrilar[j][1], BOZMALAR[bozma](cagrilar[j][2])),) + cagrilar[j + 1:]
    assert ed._parca_esit(g[i], g[i])
    assert not ed._parca_esit(g[i], (yeni, kayit))
    assert not ed._parca_esit(g[i], (cagrilar[:-1], kayit))                    # eksik cagri
    assert not ed._parca_esit(g[i], (cagrilar, kayit + (("ret", None, "x"),)))  # fazla kayit


def test_iki_korluk_kapanir_ayni_metinli_iki_ret_ve_kayitsiz_dallar():
    """Tasarim 2.1: `DiziSonucu` tek basina dizinin kendi `sinyal_penceresi_tam_degil` reti ile kapininkini ayiramaz."""
    kayit = (("ret", None, "sinyal_penceresi_tam_degil"),)
    kendi = ((("kosul", None, None),), kayit)
    kapinin = ((("kosul", None, True), ("karar", None, ("hata", pozisyon.SinyalPenceresiTamDegil, "m"))), kayit)
    assert kendi[1] == kapinin[1] and not ed._parca_esit(kendi, kapinin)
    assert not ed._parca_esit(((("kosul", None, True),), ()), ((("kosul", None, False),), ()))


def _bozuk_kosul(monkeypatch, hedef_t, deger):
    asil = pozisyon.KosulSerisi.deger

    def bozuk(self, t):
        d = asil(self, t)
        return deger(d) if t == hedef_t else d

    monkeypatch.setattr(pozisyon.KosulSerisi, "deger", bozuk)


def test_seri_tarafinda_tek_bar_bozulunca_birim_uyusmaz(monkeypatch):
    kimlik, izgara = _kur(804, "H2")
    hedef = izgara[400]
    _bozuk_kosul(monkeypatch, hedef, lambda d: d is not True)
    s = ed.dizi_karsilastir("H2", _y("H2"), kimlik, izgara)
    assert s.uyusmaz and s.hata == "" and s.alanlar()["uyusmazlik"] == 1


def test_G10_seri_kaynagi_durur_referans_durmazsa_butun_birim_uyusmaz(monkeypatch):
    kimlik, izgara = _kur(805, "H2")

    def duser(*a, **k):
        raise pencere.VeriHatasi("gizli 123.45")

    monkeypatch.setattr(pozisyon, "kosul_serisi", duser)
    s = ed.dizi_karsilastir("H2", _y("H2"), kimlik, izgara)
    assert (s.uyusmaz, s.beklenmeyen_yeni, s.beklenmeyen_referans, s.hata) == (True, True, False, "seri:VeriHatasi")


def _veri_bozuk(tohum):
    """4h barinda sifir fiyat: iki yol da `VeriHatasi` verir (G10)."""
    from kapi_yardimcisi import SENTETIK_DONEMLER, SENTETIK_VERI, veri

    k, _ = dunya(tohum, BAS, KISA)
    m, f = SENTETIK_VERI[k["sembol"]]
    b, s, fy = SENTETIK_DONEMLER[(k["sembol"], 0)]
    m = m.copy()
    m.loc[700, ["open", "high", "low", "close"]] = 0.0
    return veri(m, f.copy(), b, s, ham=True, funding_yok=fy)


def test_G10_iki_taraf_ayni_sinifla_durursa_hatali_birim_ama_uyusmaz_degil():
    kimlik = _veri_bozuk(806)
    izgara = ek.bar_izgarasi(kimlik, "H2")
    s = ed.dizi_karsilastir("H2", _y("H2"), kimlik, izgara)
    assert s.hata.startswith("seri:") and s.beklenmeyen_yeni and s.beklenmeyen_referans and not s.uyusmaz


def _iz_kur(*kayitlar):
    iz = dizi.DiziIzi()
    for k in kayitlar:
        iz._DiziIzi__kayitlar.append(k)
    return iz


V, Z = pencere.VeriHatasi("a"), pencere.ZamanDizisiHatasi("b")
HATA_IZI = lambda h: _iz_kur(("t", "kosul", None, ("hata", type(h), "m")))  # noqa: E731


@pytest.mark.parametrize("ad,yeni,yeni_iz,r,r_iz,beklenen", [
    ("ayni sinif", V, HATA_IZI(V), pencere.VeriHatasi("c"), HATA_IZI(V), (False, "seri:VeriHatasi")),
    ("referans durmaz", V, HATA_IZI(V), dizi.DiziSonucu(), _iz_kur(), (True, "seri:VeriHatasi")),
    ("baska sinif", V, HATA_IZI(V), Z, HATA_IZI(Z), (True, "seri:VeriHatasi")),
    ("yalniz referans", dizi.DiziSonucu(), _iz_kur(), V, HATA_IZI(V), (True, "referans:VeriHatasi")),
    ("dizinin denetimi", ValueError("x"), _iz_kur(("t", "karar", None, object())), dizi.DiziSonucu(), _iz_kur(),
     (True, "dizi:ValueError")),
    ("dizinin denetimi iki taraf", ValueError("x"), _iz_kur(), ValueError("x"), _iz_kur(), (True, "dizi:ValueError")),
])
def test_G10_tablosu(ad, yeni, yeni_iz, r, r_iz, beklenen):
    s = ed._g10(10, yeni, yeni_iz, r, r_iz)
    assert (s.uyusmaz, s.hata) == beklenen, ad
    assert s.beklenmeyen_yeni == isinstance(yeni, BaseException) and s.beklenmeyen_referans == isinstance(r, BaseException)


# --- capa_dizisi birimi ------------------------------------------------------------------------------------------------------

def test_capa_dizisi_birimi_gercek_capalarla_kapi_ve_referans_ayni():
    """G18: capa dizili tam izgara, dizinin gercek pump capalariyla; en az bir barda iki taraf da onay verir."""
    kimlik, izgara = _kur(801, "H1")
    gercek = ed.dizi_karsilastir("H1", _y("H1"), kimlik, izgara).capalar
    capalar = ed.capa_dizisi(izgara, gercek)
    assert len(capalar) == len(izgara) and any(capalar[i] != ek.h1_capasi(t, i) for i, t in enumerate(izgara))
    s = ed.capa_dizisi_karsilastir(_y("H1"), kimlik, izgara, gercek)
    assert s.karsilastirilan == len(izgara) and _temiz(s)
    seri = pozisyon.kapi_serisi("H1", _y("H1"), "olay", kume="KESIF", **kimlik, capa=capalar)
    assert seri.onay_bitleri().any(), "kurulum: gercek capayla onay"


class _BozukReferans:
    def __init__(self, hedef):
        self.hedef = hedef

    def olay_karari(self, t, *a, **k):
        if t == self.hedef:
            raise pencere.GirisBariYok("bilerek")
        return ref.olay_karari(t, *a, **k)


def test_capa_dizisi_tek_bar_bozulunca_uyusmaz_ve_seri_hatasi_G10():
    kimlik, izgara = _kur(808, "H1")
    gercek: dict = {}
    s = ed.capa_dizisi_karsilastir(_y("H1"), kimlik, izgara[:], gercek, ref=_BozukReferans(izgara[500]))
    assert s.uyusmaz and s.alanlar()["uyusmazlik"] == 1

    class BozukKapi:
        @staticmethod
        def kapi_serisi(*a, **k):
            raise pencere.VeriHatasi("gizli")

    s = ed.capa_dizisi_karsilastir(_y("H1"), kimlik, izgara, gercek, kapi=BozukKapi)
    assert (s.uyusmaz, s.hata, s.beklenmeyen_yeni) == (True, "seri:VeriHatasi", True)


# --- k2_bit birimi --------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("hipotez", ["H1", "H2", "H3"])
def test_k2_bit_birimi_referansla_her_barda_ayni(hipotez):
    kimlik, izgara = _kur(809, hipotez)
    y = _y(hipotez)
    bitler = ed.referans_k2_bitleri(hipotez, y, kimlik, izgara)
    assert {True, False} == set(bitler), "kurulum"
    s = ed.k2_karsilastir(hipotez, y, kimlik, izgara, bitler)
    assert s.karsilastirilan == len(izgara) and _temiz(s)
    i = next(i for i, b in enumerate(bitler) if b)
    for kotu in (False, None, 1):
        bozuk = list(bitler)
        bozuk[i] = kotu
        assert ed.k2_karsilastir(hipotez, y, kimlik, izgara, bozuk).uyusmaz, kotu


def test_k2_siniflari_bes_tane_ve_H2_de_k():
    siniflar = {h: {ed.k2_sinifi(h, y) for y in sinyal.izgara(h)} for h in config.HIPOTEZLER}
    assert [len(siniflar[h]) for h in ("H1", "H2", "H3")] == [1, 3, 1]


def test_k2_seri_hatasi_G10():
    class BozukKapi:
        @staticmethod
        def k2_bit_dizisi(*a, **k):
            raise pencere.VeriHatasi("gizli")

    izgara = pd.date_range("2021-01-01", periods=5, freq="4h", tz="UTC")
    for bitler, uyusmaz in (([True] * 5, True), ([None] + [True] * 4, False)):
        s = ed.k2_karsilastir("H2", _y("H2"), {"sembol": "X", "donem_no": 0}, izgara, bitler, kapi=BozukKapi)
        assert (s.uyusmaz, s.hata, s.beklenmeyen_yeni) == (uyusmaz, "seri:VeriHatasi", True)


# --- Sembol isi ve yan kanal -----------------------------------------------------------------------------------------------------

@pytest.fixture
def hizli(monkeypatch):
    """Birimler sahte: yalnizca satir duzeni sinanir."""
    kimlik, _ = dunya(810, BAS, "2021-03-31 20:00")
    monkeypatch.setattr(ek, "_donemler", lambda s: [0])
    durum = {"dizi": ed.Sonuc(5, iki_taraf_olay=True, capalar={}), "capa": ed.Sonuc(5), "k2": ed.Sonuc(5)}
    monkeypatch.setattr(ed, "dizi_karsilastir", lambda *a, **k: durum["dizi"])
    monkeypatch.setattr(ed, "capa_dizisi_karsilastir", lambda *a, **k: durum["capa"])
    monkeypatch.setattr(ed, "referans_k2_bitleri", lambda *a, **k: cagri.append(a[:2]) or [])
    monkeypatch.setattr(ed, "k2_karsilastir", lambda *a, **k: durum["k2"])
    cagri: list = []
    durum["ref_k2"] = cagri
    return kimlik["sembol"], durum


AYAR = {"hipotezler": ["H1", "H2", "H3"], "birimler": list(ed.BIRIMLER)}


def test_sembol_isi_birimleri_yapilandirmalari_ve_referans_siniflarini_kapsar(hizli):
    sembol, durum = hizli
    satirlar = ed.sembol_isi(sembol, AYAR)
    say = lambda h, r: len({s["yapilandirma"] for s in satirlar if s["hipotez"] == h and s["rol"] == r})  # noqa: E731
    for h in ("H1", "H2", "H3"):
        assert say(h, ed.DIZI) == say(h, ed.K2_BIT) == 9
    assert [say(h, ed.CAPA_DIZISI) for h in ("H1", "H2", "H3")] == [1, 0, 0]          # S13: H1'in ilk yapilandirmasi
    assert next(s for s in satirlar if s["rol"] == ed.CAPA_DIZISI)["yapilandirma"] == \
        sinyal.yapilandirma_kimligi("H1", _y("H1"))
    assert [a[0] for a in durum["ref_k2"]] == ["H1", "H2", "H2", "H2", "H3"]            # S10: bes referans sinifi
    yol = [s for s in satirlar if s["rol"] == ed.OLAY_YOLU]
    assert [(s["hipotez"], s["olay_yolu"], s["donem_no"], s["yapilandirma"]) for s in yol] == [
        (h, "evet", -1, "") for h in ("H1", "H2", "H3")]


def test_satirlar_yalnizca_izin_verilen_alanlari_tasir_olay_bilgisi_yok(hizli):
    """Yan kanal: sutunlar sabit; sure, zaman, kapsam alani yok; uyusmazlik ve beklenmeyen hata yalnizca 0 / 1."""
    sembol, durum = hizli
    durum["dizi"] = ed.Sonuc(5, uyusmaz=True, beklenmeyen_referans=True, iki_taraf_olay=True, capalar={1: 2})
    for s in ed.sembol_isi(sembol, AYAR):
        assert set(s) == set(ed.SUTUNLAR)
        assert s["uyusmazlik"] in (0, 1) and s["beklenmeyen_hata_referans"] in (0, 1) and s["beklenmeyen_hata_yeni"] in (0, 1)
        assert s["olay_yolu"] in ("", "evet", "hayir") and (s["olay_yolu"] == "") == (s["rol"] != ed.OLAY_YOLU)
    yasak = ("sure", "zaman", "kapsam", "ilk_20", "olay_sayisi", "uyusmayan")
    assert not [a for a in ed.SUTUNLAR if any(y in a for y in yasak)]
    assert set(ed.Sonuc(5).alanlar()) <= set(ed.SUTUNLAR)


def test_olay_yolu_uyusmaz_ya_da_hatali_birimden_evet_olmaz(hizli):
    sembol, durum = hizli
    for kotu in (ed.Sonuc(5, uyusmaz=True, iki_taraf_olay=True, capalar={}), ed.Sonuc(5, hata="seri:X", iki_taraf_olay=True),
                 ed.Sonuc(5, capalar={})):
        durum["dizi"] = kotu
        yol = [s["olay_yolu"] for s in ed.sembol_isi(sembol, AYAR) if s["rol"] == ed.OLAY_YOLU]
        assert yol == ["hayir"] * 3


def test_birim_hatasi_yalnizca_sinif_adiyla_yazilir_mesaj_yazilmaz(hizli, monkeypatch):
    sembol, _ = hizli

    def duser(*a, **k):
        raise RuntimeError("gizli deger 123.45")

    monkeypatch.setattr(ed, "dizi_karsilastir", duser)
    satirlar = ed.sembol_isi(sembol, AYAR)
    assert "gizli" not in str(satirlar) and "123.45" not in str(satirlar)
    assert {s["hata"] for s in satirlar if s["rol"] == ed.DIZI} == {"RuntimeError"}
    assert {s["hata"] for s in satirlar if s["rol"] == ed.CAPA_DIZISI} == {"DiziKosmadi"}
    monkeypatch.setattr(ek, "_donemler", duser)
    s, = ed._guvenli_sembol_isi(sembol, AYAR)
    assert (s["rol"], s["hata"]) == ("HATA", "RuntimeError") and "gizli" not in str(s)


def test_sembol_isi_uctan_uca_sentetik_H2(monkeypatch):
    """Gercek birimlerle tek hipotez, iki yapilandirma: beklenen sayilar izgara boyudur, hepsi temiz."""
    kimlik, _ = dunya(811, BAS, "2021-04-15 20:00")
    monkeypatch.setattr(ek, "_donemler", lambda s: [0])
    tam = sinyal.izgara("H2")
    monkeypatch.setattr(ed.sinyal_modulu, "izgara", lambda h: tam[:2])
    satirlar = ed.sembol_isi(kimlik["sembol"], {"hipotezler": ["H2"], "birimler": [ed.DIZI, ed.K2_BIT]})
    n = len(ek.bar_izgarasi(kimlik, "H2"))
    asil = [s for s in satirlar if s["rol"] != ed.OLAY_YOLU]
    assert len(asil) == 4 and all(s["karsilastirilan_bar"] == n and s["hata"] == "" and s["uyusmazlik"] == 0 for s in asil)


def test_ozet_ve_cikis_kodu(monkeypatch, tmp_path, capsys):
    satir = ed._bos_satir("X", 0, "H2", "H2:a", ed.DIZI)
    yol = ed._bos_satir("X", -1, "H2", "", ed.OLAY_YOLU) | {"olay_yolu": "hayir"}
    import calistir

    monkeypatch.setattr(calistir, "csv_yaz", lambda *a, **k: None)
    monkeypatch.setattr(calistir, "kosu_kilidi", lambda *a, **k: __import__("contextlib").nullcontext())
    for degisim, kod in (({"karsilastirilan_bar": 7}, 0), ({"uyusmazlik": 1}, 1), ({"hata": "seri:X"}, 1),
                         ({"beklenmeyen_hata_yeni": 1}, 1), ({"beklenmeyen_hata_referans": 1}, 1)):
        tablo = pd.DataFrame([satir | degisim, yol]).reindex(columns=ed.SUTUNLAR)
        monkeypatch.setattr(ek, "kos", lambda *a, **k: (tablo, []))
        assert ed.main(["--etiket", "t", "--isci", "1"]) == kod
        cikti = capsys.readouterr().out
        assert "olay yolu 'hayir' olan (sembol, hipotez): 1" in cikti and "H2:a" not in cikti


def test_main_hata_mesajini_yazdirmaz(monkeypatch, capsys):
    def duser(*a, **k):
        raise RuntimeError("gizli 123.45")

    import calistir

    monkeypatch.setattr(calistir, "kosu_kilidi", lambda *a, **k: __import__("contextlib").nullcontext())
    monkeypatch.setattr(ek, "kos", duser)
    assert ed.main(["--etiket", "t", "--isci", "1"]) == 3
    cikti = "".join(capsys.readouterr())
    assert "gizli" not in cikti and "RuntimeError" in cikti


# --- Kosucu (`ek.kos`) ve tarama -----------------------------------------------------------------------------------------------

def _sahte_isi(sembol, ayar):
    return [ed._bos_satir(sembol, 0, "H2", "y", ed.DIZI)]


def test_kos_ortak_kosucuyu_kendi_isi_ve_sutunlariyla_kullanir(monkeypatch, tmp_path):
    class Kayit:
        def alanlar(self):
            return {"agac_temiz": True, "head_commit": "a" * 40}

    from contextlib import contextmanager

    @contextmanager
    def sahte():
        yield Kayit()

    class Vekil:
        kesif_kosusu = staticmethod(sahte)

        def __getattr__(self, ad):
            return getattr(split, ad)

    monkeypatch.setattr(ek, "split_modulu", Vekil())
    tablo, _ = ek.kos(["A", "B"], {"x": 1}, 1, tmp_path / "ara", isi=_sahte_isi, bos=ed._bos_satir, sutunlar=ed.SUTUNLAR) \
        if (tmp_path / "ara").mkdir() is None else None
    assert list(tablo.columns) == ed.SUTUNLAR and list(tablo["sembol"]) == ["A", "B"]
    tablo2, _ = ek.kos(["A", "B"], {"x": 1}, 1, tmp_path / "ara", isi=lambda s, a: 1 / 0, bos=ed._bos_satir,
                       sutunlar=ed.SUTUNLAR)          # ara kayittan devam: is hic cagrilmaz
    assert tablo2.equals(tablo)


def test_betigin_modul_duzeyinde_referansi_veren_adi_yok_ve_print_yalnizca_sayi():
    for ad, nesne in vars(ed).items():
        assert nesne is not ref, ad
    agac = ast.parse(BETIK.read_text(encoding="utf-8"))
    ust = [x for d in agac.body if isinstance(d, (ast.Import, ast.ImportFrom)) for x in d.names]
    assert "_skaler_referans" not in {x.name for x in ust}
    izinli = {"sayilar", "uyus", "hata"}
    for c in (d for d in ast.walk(agac) if isinstance(d, ast.Call) and getattr(d.func, "id", "") == "print"):
        adlar = {n.id for a in c.args for n in ast.walk(a) if isinstance(n, ast.Name)}
        assert adlar <= izinli, adlar


def test_betik_ikinci_bir_dizi_uygulamasi_tasimaz():
    """Iki taraf da ayni `dizi.olay_dizisi`ni cagirir; betikte bekleme, izleme ya da ilk gun kurali yok."""
    agac = ast.parse(BETIK.read_text(encoding="utf-8"))
    adlar = {d.attr for d in ast.walk(agac) if isinstance(d, ast.Attribute)} | \
        {d.id for d in ast.walk(agac) if isinstance(d, ast.Name)}
    assert "olay_dizisi" in adlar
    assert not adlar & {"beklemede_mi", "bekleme_sonu", "BIRINCIL_UFUK", "H1_IZLEME_BAR", "DIZI_ILK_GUN_HIPOTEZLERI"}


def test_karar_cagrisi_k2_referansi_esitlik_yardimcisiyla_ayni():
    """`referans_k2_bitleri` referansin K2 rolunu on-kayit esikleri ve birincil ufukla cagirir (bagimsiz cagriyla ayni)."""
    kimlik, izgara = _kur(812, "H2")
    barlar = izgara[::61]
    bitler = ed.referans_k2_bitleri("H2", _y("H2"), kimlik, barlar)
    assert bitler == [isinstance(karar_cagrisi(ref, "H2", kimlik, t, rol="K2"), pozisyon.OnaylanmisPozisyon) for t in barlar]
