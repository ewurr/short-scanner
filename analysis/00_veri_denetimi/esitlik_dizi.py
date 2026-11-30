"""Gercek veri DIZI esitligi: dizi kurallari kapi ailesiyle ve dondurulmus referansla ayni ciktiyi veriyor mu (P2c-2;
tasarim notu `p2c2_tasarim.md` §2 ve §3.5, kararlar `p2c2_kararlar.md` S4-S6, S10, S12, S13; plan v3 G10, G14, G18).

Ornek ve donemler `esitlik_kapi.py`ninki (8 sembol, KESIF). Kip tektir: TAM BAR, hipotezin dokuz yapilandirmasi (dizi
siralidir; ornek kipi yoktur). Iki taraf da AYNI `dizi.olay_dizisi`ni cagirir:
  - yeni: `pozisyon.kosul_kaynagi` + `pozisyon.karar_kaynagi` (F2 yolu; H1'de tek capali seriler gercek pump capalariyla, G18);
  - referans: `referans_kaynagi.referans_kaynaklari` (dogrulanmis skaler referans; cikisi kapali). Referans modulu modul
    duzeyinde bir adla TUTULMAZ (S-17); yalnizca karsilastirma fonksiyonlarinin icinde ice aktarilir.

Birimler (`rol` sutunu):
  - `dizi`: izgaranin HER barinda iki tarafin gorunumu: (i) dizinin o barda yaptigi cagrilar ve sonuclari (`dizi.DiziIzi`:
    kosul degeri ve turu; karar: ret sinifi ve mesaji ya da onayli pozisyonun imza disindaki butun alanlari), cagri yoksa
    "sorulmadi"; (ii) `DiziSonucu`: olay (capa, pozisyon) ya da ret (capa, gerekce) ya da kayit yok.
  - `capa_dizisi` (yalnizca H1'in ILK yapilandirmasi; G18, RESULTS §14.49 D-C8): capa dizili TAM izgara kapi serisi ile
    referansin `olay_karari`si. Teyit sorulan barda dizinin gercek pump capasi, digerlerinde `esitlik_kapi.h1_capasi`.
  - `k2_bit`: `pozisyon.k2_bit_dizisi` ile referansin K2 rolundeki karari. Referans yalnizca farkli sonuc verebilecek
    siniflarda kosar (H1 ve H3 tek sinif, H2 `k` basina; S10: dayanagi sentetik testte referansin kendisiyle gosterilir).

YAN KANAL. Karsilastirilan sayi izgara boyudur. Uyusmazlik ve beklenmeyen hata yalnizca VAR / YOK (1 / 0) yazilir (S6):
dizi sirali oldugu icin sayilari olay sayisiyla iliskili olabilir. Kapsam, zaman damgasi, sure (toplam sure dahil), hata
mesaji yazilmaz. Kanit: (sembol, hipotez) basina tek `OLAY_YOLU` satiri: dokuz yapilandirmanin herhangi birinde iki taraf
da en az bir olay verdi mi (evet / hayir). Bilinen, kalan: kesif kaydinin acilis/kapanis zamani, `bitti:` sirasi ve ara
kayit dosyalarinin zamani (§14.48 D-C13, §14.49 D-C10).

G10 (S12; `_g10`): yeni tarafin kaynak hatasi (`OlayOlusmaz` disi) birim hatasidir (`hata` = `seri:<Sinif>`); referans ayni
birimde ayni sinifla durursa uyusmazlik sayilmaz, baska her durumda (referans hic hata vermezse de) birim uyusmazdir.
Dizinin kendi denetimi duserse `hata` = `dizi:<Sinif>` ve birim uyusmazdir. Hatali birim her durumda cikis kodunu 1 yapar.

Cikti: `esitlik_dizi_<etiket>_tam.csv` ve `..._kesif_kaydi_tam.csv`. `split.kesif_kosusu` icinde kosar, ag yasagi kosu
boyuncadir. Getiri, sinyal degeri, olay sayisi hesaplanmaz, yazilmaz.
"""

from __future__ import annotations

import argparse
import multiprocessing
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

KOK = Path(__file__).resolve().parents[2]
BU_DIZIN = Path(__file__).resolve().parent
sys.path.insert(0, str(KOK))
sys.path.insert(0, str(BU_DIZIN))

import config  # noqa: E402
import esitlik_kapi as ek  # noqa: E402
from data import dizi as dizi_modulu  # noqa: E402
from data import pencere as pencere_modulu  # noqa: E402
from data import pozisyon as pozisyon_modulu  # noqa: E402
from data import referans_kaynagi  # noqa: E402
from data import sinyal as sinyal_modulu  # noqa: E402

KUME = ek.KUME
DIZI, CAPA_DIZISI, K2_BIT, OLAY_YOLU = "dizi", "capa_dizisi", "k2_bit", "OLAY_YOLU"
BIRIMLER = (DIZI, CAPA_DIZISI, K2_BIT)
SUTUNLAR = ["sembol", "donem_no", "hipotez", "yapilandirma", "rol", "bar_kumesi", "genel_tohum", "numpy_surumu",
            "pandas_surumu", "karsilastirilan_bar", "uyusmazlik", "beklenmeyen_hata_referans", "beklenmeyen_hata_yeni",
            "hata", "olay_yolu"]
SAYI_ALANLARI = ("karsilastirilan_bar", "uyusmazlik", "beklenmeyen_hata_referans", "beklenmeyen_hata_yeni")


@dataclass
class Sonuc:
    """Bir birimin sonucu. Yalnizca izgara boyu, var/yok bitleri ve hata SINIF adi tasir."""

    karsilastirilan: int
    uyusmaz: bool = False
    beklenmeyen_referans: bool = False
    beklenmeyen_yeni: bool = False
    hata: str = ""
    iki_taraf_olay: bool = False
    capalar: object = None          # yalnizca bellekte: H1'in gercek capalari (capa_dizisi biriminin girdisi)

    def alanlar(self) -> dict:
        return {"karsilastirilan_bar": self.karsilastirilan, "uyusmazlik": int(bool(self.uyusmaz)),
                "beklenmeyen_hata_referans": int(bool(self.beklenmeyen_referans)),
                "beklenmeyen_hata_yeni": int(bool(self.beklenmeyen_yeni)), "hata": self.hata}


# --- dizi birimi -------------------------------------------------------------------------------------------------------

def _dizi_kos(kosul, karar, hipotez: str, y, kimlik: dict, izgara):
    """(DiziSonucu ya da hata, iz)."""
    tanim = pencere_modulu.hipotez_ufuklari(hipotez)
    bas, bitis, _ = pozisyon_modulu.donem_kaydi(kimlik["sembol"], kimlik["donem_no"])
    iz = dizi_modulu.DiziIzi()
    sonuc = ek._cagir(dizi_modulu.olay_dizisi, hipotez, dict(y), izgara, tanim.bar, birincil_ufuk=tanim.birincil,
                      kosul=kosul, karar=karar, kume=KUME, donem_baslangic=bas, donem_bitis=bitis, iz=iz, **kimlik)
    return sonuc, iz


def bar_gorunumu(izgara, sonuc, iz) -> list[tuple]:
    """Izgaranin her bari icin (cagrilar, kayit). Cagri listesi bossa bar sorulmamistir."""
    cagrilar: dict = {}
    for t, ad, capa, s in iz.kayitlar():
        cagrilar.setdefault(int(t.value), []).append((ad, None if capa is None else int(capa.value), s))
    kayitlar: dict = {}
    for o in sonuc.olaylar:
        kayitlar.setdefault(int(o.zaman.value), []).append(("olay", o.capa, o.pozisyon))
    for r in sonuc.retler:
        kayitlar.setdefault(int(r.zaman.value), []).append(("ret", r.capa, r.gerekce))
    return [(tuple(cagrilar.get(int(t.value), ())), tuple(kayitlar.get(int(t.value), ()))) for t in izgara]


def _parca_esit(a, b) -> bool:
    """Tur ve deger; pozisyonda imza disindaki butun alanlar (NaN == NaN); demetlerde oge oge."""
    if isinstance(a, tuple) and isinstance(b, tuple):
        return len(a) == len(b) and all(_parca_esit(x, z) for x, z in zip(a, b))
    if isinstance(a, type) or isinstance(b, type):
        return a is b
    return ek._deger_esit(a, b)


def _kaynak_hatasi(hata, iz) -> bool:
    """Diziyi durduran hata bir KAYNAK cagrisindan mi geldi (son kayit ayni siniftan hata)? Degilse dizinin kendi denetimi."""
    kayitlar = iz.kayitlar()
    return bool(kayitlar) and isinstance(kayitlar[-1][3], tuple) and kayitlar[-1][3][1] is type(hata) \
        and not issubclass(type(hata), pencere_modulu.OlayOlusmaz)


def _g10(n: int, yeni, yeni_iz, ref, ref_iz) -> Sonuc:
    """En az bir taraf hatayla durdu (tasarim 2.3 tablosu)."""
    s = Sonuc(n, uyusmaz=True, beklenmeyen_referans=isinstance(ref, BaseException),
              beklenmeyen_yeni=isinstance(yeni, BaseException))
    if isinstance(yeni, BaseException):
        kaynak = _kaynak_hatasi(yeni, yeni_iz)
        s.hata = f"{'seri' if kaynak else 'dizi'}:{type(yeni).__name__}"
        if kaynak and isinstance(ref, BaseException) and type(ref) is type(yeni) and _kaynak_hatasi(ref, ref_iz):
            s.uyusmaz = False
    else:
        s.hata = f"{'referans' if _kaynak_hatasi(ref, ref_iz) else 'dizi'}:{type(ref).__name__}"
    return s


def dizi_karsilastir(hipotez: str, y, kimlik: dict, izgara, *, yeni_kaynaklar=None, ref_kaynaklar=None) -> Sonuc:
    """Iki ailenin dizisi, bar basina. `*_kaynaklar` yalnizca testler icindir (bozulmus kaynak)."""
    ek_kimlik = dict(kume=KUME, **kimlik)
    if yeni_kaynaklar is None:
        yeni_kaynaklar = (pozisyon_modulu.kosul_kaynagi(hipotez, y, **ek_kimlik),
                          pozisyon_modulu.karar_kaynagi(hipotez, y, **ek_kimlik))
    if ref_kaynaklar is None:
        ref_kaynaklar = referans_kaynagi.referans_kaynaklari(ek._referans_modulu(None), hipotez, y, **ek_kimlik)
    a, iz_a = _dizi_kos(*yeni_kaynaklar, hipotez, y, kimlik, izgara)
    b, iz_b = _dizi_kos(*ref_kaynaklar, hipotez, y, kimlik, izgara)
    if isinstance(a, BaseException) or isinstance(b, BaseException):
        return _g10(len(izgara), a, iz_a, b, iz_b)
    esit = all(_parca_esit(x, z) for x, z in zip(bar_gorunumu(izgara, a, iz_a), bar_gorunumu(izgara, b, iz_b)))
    s = Sonuc(len(izgara), uyusmaz=not esit, iki_taraf_olay=bool(a.olaylar) and bool(b.olaylar))
    s.capalar = {int(t.value): capa for t, ad, capa, _ in iz_b.kayitlar() if ad == "kosul" and capa is not None}
    return s


# --- capa_dizisi birimi (H1, G18) ----------------------------------------------------------------------------------------

def capa_dizisi(izgara, gercek: dict) -> pd.DatetimeIndex:
    """Izgarayla ayni uzunlukta capa dizisi: gercek (dizinin sordugu) capa, yoksa betigin sabit kurali."""
    return pd.DatetimeIndex([gercek.get(int(t.value), ek.h1_capasi(t, i)) for i, t in enumerate(izgara)])


def capa_dizisi_karsilastir(y, kimlik: dict, izgara, gercek: dict, *, kapi=pozisyon_modulu, ref=None) -> Sonuc:
    ref = ek._referans_modulu(ref)
    capalar = capa_dizisi(izgara, gercek)
    tanim = pencere_modulu.hipotez_ufuklari("H1")
    s = Sonuc(len(izgara))
    seri = ek._cagir(kapi.kapi_serisi, "H1", dict(y), "olay", kume=KUME, **kimlik, capa=capalar)
    if isinstance(seri, BaseException):
        s.hata, s.beklenmeyen_yeni = f"seri:{type(seri).__name__}", True
    for t, capa in zip(izgara, capalar):
        b = ek._cagir(ref.olay_karari, t, tanim.birincil, tanim.bar, hipotez="H1", yapilandirma=dict(y), rol="olay",
                      capa=capa, birincil_ufuk=tanim.birincil, kume=KUME, **kimlik, **ek._esikler(tanim.bar))
        s.beklenmeyen_referans |= ek.beklenmeyen(b)
        if not s.hata:
            a = ek._cagir(seri.sonuc, t)
            s.beklenmeyen_yeni |= ek.beklenmeyen(a)
            s.uyusmaz |= not ek.sonuc_esit(a, b)
    if s.hata:
        s.uyusmaz = not s.beklenmeyen_referans
    return s


# --- k2_bit birimi ----------------------------------------------------------------------------------------------------------

def k2_sinifi(hipotez: str, y):
    """K2'nin sonucunu degistirebilecek yapilandirma parcasi (S10): H2'de `k`, H1 ve H3'te yok."""
    return (hipotez, y["k"] if hipotez == "H2" else None)


def referans_k2_bitleri(hipotez: str, y, kimlik: dict, izgara, *, ref=None) -> list:
    """Referansin K2 karari: True / False; `OlayOlusmaz` disi hata `None` (beklenmeyen)."""
    ref = ek._referans_modulu(ref)
    bitler = []
    for i, t in enumerate(izgara):
        b = ek.karar(ref, hipotez, y, "K2", t, kimlik, i)
        bitler.append(None if ek.beklenmeyen(b) else isinstance(b, pozisyon_modulu.OnaylanmisPozisyon))
    return bitler


def k2_karsilastir(hipotez: str, y, kimlik: dict, izgara, ref_bitler, *, kapi=pozisyon_modulu) -> Sonuc:
    s = Sonuc(len(izgara), beklenmeyen_referans=any(b is None for b in ref_bitler))
    d = ek._cagir(kapi.k2_bit_dizisi, hipotez, dict(y), kume=KUME, **kimlik)
    if isinstance(d, BaseException):
        s.hata, s.beklenmeyen_yeni = f"seri:{type(d).__name__}", True
        s.uyusmaz = not s.beklenmeyen_referans
        return s
    bitler = [d.bit(t) for t in izgara]
    s.uyusmaz = list(d.zamanlar()) != list(izgara) or bitler != d.bitler().tolist() or any(
        type(a) is not bool or a is not b for a, b in zip(bitler, ref_bitler))
    return s


# --- Sembol isi ----------------------------------------------------------------------------------------------------------------

def _bos_satir(sembol, donem_no, hipotez, yk, rol) -> dict:
    return {"sembol": sembol, "donem_no": donem_no, "hipotez": hipotez, "yapilandirma": yk, "rol": rol, "bar_kumesi": "",
            "genel_tohum": config.TOHUM, "numpy_surumu": np.__version__, "pandas_surumu": pd.__version__,
            "karsilastirilan_bar": 0, "uyusmazlik": 0, "beklenmeyen_hata_referans": 0, "beklenmeyen_hata_yeni": 0,
            "hata": "", "olay_yolu": ""}


def sembol_isi(sembol: str, ayar: dict) -> list[dict]:
    """Bir sembolun butun donemleri, hipotezleri ve dokuz yapilandirmasi. Yalnizca izgara boyu, var/yok ve sinif adi doner."""
    birimler = ayar["birimler"]
    if not birimler or set(birimler) - set(BIRIMLER):
        raise ValueError(f"birimler {BIRIMLER} icinden olmali.")
    satirlar: list[dict] = []
    olay_yolu = {h: False for h in ayar["hipotezler"]}

    def ekle(donem_no, hipotez, yk, birim, is_) -> Sonuc | None:
        satir = _bos_satir(sembol, donem_no, hipotez, yk, birim)
        sonuc = None
        try:
            sonuc = is_()
            satir.update(sonuc.alanlar(), bar_kumesi="tum")
        except Exception as hata:  # noqa: BLE001 - yalnizca sinif adi yazilir, mesaj yazilmaz
            satir["hata"] = type(hata).__name__
        satirlar.append(satir)
        return sonuc

    for donem_no in ek._donemler(sembol):
        kimlik = {"sembol": sembol, "donem_no": donem_no}
        for hipotez in ayar["hipotezler"]:
            izgara = ek.bar_izgarasi(kimlik, hipotez)
            ref_bitleri: dict = {}
            for sira, y in enumerate(sinyal_modulu.izgara(hipotez)):
                yk = sinyal_modulu.yapilandirma_kimligi(hipotez, y)
                capa_gerekli = (hipotez in sinyal_modulu.CAPALI_HIPOTEZLER and sira == 0 and CAPA_DIZISI in birimler)
                sonuc = None
                if DIZI in birimler:
                    sonuc = ekle(donem_no, hipotez, yk, DIZI, lambda: dizi_karsilastir(hipotez, y, kimlik, izgara))
                    if sonuc is not None and sonuc.iki_taraf_olay and not sonuc.uyusmaz and not sonuc.hata:
                        olay_yolu[hipotez] = True
                elif capa_gerekli:
                    sonuc = dizi_karsilastir(hipotez, y, kimlik, izgara)
                if capa_gerekli:
                    if sonuc is None or sonuc.capalar is None:
                        satirlar.append(_bos_satir(sembol, donem_no, hipotez, yk, CAPA_DIZISI) | {"hata": "DiziKosmadi"})
                    else:
                        gercek = sonuc.capalar
                        ekle(donem_no, hipotez, yk, CAPA_DIZISI, lambda: capa_dizisi_karsilastir(y, kimlik, izgara, gercek))
                if K2_BIT in birimler:
                    def k2():
                        sinif = k2_sinifi(hipotez, y)
                        if sinif not in ref_bitleri:
                            ref_bitleri[sinif] = referans_k2_bitleri(hipotez, y, kimlik, izgara)
                        return k2_karsilastir(hipotez, y, kimlik, izgara, ref_bitleri[sinif])

                    ekle(donem_no, hipotez, yk, K2_BIT, k2)
    if DIZI in birimler:
        for hipotez in ayar["hipotezler"]:
            satirlar.append(_bos_satir(sembol, -1, hipotez, "", OLAY_YOLU)
                            | {"olay_yolu": "evet" if olay_yolu[hipotez] else "hayir"})
    return satirlar


def _guvenli_sembol_isi(sembol: str, ayar: dict) -> list[dict]:
    """`sembol_isi`; birim disinda dusen hata yalnizca sinif adiyla tek satir olur (S-18)."""
    try:
        return sembol_isi(sembol, ayar)
    except Exception as hata:  # noqa: BLE001 - yalnizca sinif adi
        return [_bos_satir(sembol, -1, "", "", "HATA") | {"hata": type(hata).__name__}]


def ozet(tablo: pd.DataFrame) -> dict:
    """Komut satiri ozeti: yalnizca sayilar (uyusmazlik ve hata sayilari BIRIM sayisidir)."""
    sayilar = {a: int(pd.to_numeric(tablo[a], errors="coerce").fillna(0).sum()) for a in SAYI_ALANLARI}
    for birim in BIRIMLER:
        sayilar[f"bar_{birim}"] = int(pd.to_numeric(tablo.loc[tablo["rol"] == birim, "karsilastirilan_bar"]).sum())
    sayilar["hatali_birim"] = int((tablo["hata"].fillna("") != "").sum())
    sayilar["olay_yolu_hayir"] = int((tablo.loc[tablo["rol"] == OLAY_YOLU, "olay_yolu"] == "hayir").sum())
    return sayilar


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hipotez", nargs="+", default=list(config.HIPOTEZLER), choices=list(config.HIPOTEZLER))
    ap.add_argument("--birim", nargs="+", default=list(BIRIMLER), choices=list(BIRIMLER))
    ap.add_argument("--isci", type=int, default=max(1, (multiprocessing.cpu_count() or 2) - 1))
    ap.add_argument("--sembol", nargs="*", default=None, help="ornegin alt kumesi (varsayilan: butun ornek)")
    ap.add_argument("--etiket", required=True)
    ap.add_argument("--ara-dizin", default=None, help="depo disinda ara kayit dizini (kesilen kosunun devami)")
    arg = ap.parse_args(argv)
    ara_dizin = ek._ara_dizin_dogrula(arg.ara_dizin)
    ornek = list(pd.read_csv(ek.ORNEK, usecols=["sembol"])["sembol"])
    semboller = ornek if arg.sembol is None else [s for s in ornek if s in set(arg.sembol)]
    ayar = {"hipotezler": arg.hipotez, "birimler": arg.birim}
    from calistir import csv_yaz, kosu_kilidi

    try:
        with kosu_kilidi(f"esitlik_dizi_{arg.etiket}", bayat_alinir=True):
            tablo, kayitlar = ek.kos(semboller, ayar, arg.isci, ara_dizin, isi=_guvenli_sembol_isi, bos=_bos_satir,
                                     sutunlar=SUTUNLAR)
            csv_yaz(tablo, BU_DIZIN / f"esitlik_dizi_{arg.etiket}_tam.csv")
            csv_yaz(pd.DataFrame(kayitlar), BU_DIZIN / f"esitlik_dizi_{arg.etiket}_kesif_kaydi_tam.csv")
    except ek.AgacTemizDegil:
        print("Calisma agaci temiz degil (kesif kaydi); esitlik kosusu commit edilmis agacta yapilir.", file=sys.stderr)
        return 2
    except Exception as hata:  # noqa: BLE001 - S-18: mesaj yazilmaz, yalnizca sinif adi
        hata = type(hata).__name__
        print(f"kosu dustu: {hata}", file=sys.stderr)
        return 3
    sayilar = ozet(tablo)
    uyus = sayilar["uyusmazlik"]
    hata = sayilar["beklenmeyen_hata_referans"] + sayilar["beklenmeyen_hata_yeni"] + sayilar["hatali_birim"]
    print(f"karsilastirilan bar: dizi {sayilar['bar_dizi']}, capa_dizisi {sayilar['bar_capa_dizisi']}, k2_bit "
          f"{sayilar['bar_k2_bit']}; uyusmaz birim: {uyus}; beklenmeyen hata ya da hatali birim: {hata}; olay yolu 'hayir' "
          f"olan (sembol, hipotez): {sayilar['olay_yolu_hayir']}")
    return 0 if (uyus == 0 and hata == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
