"""Dizinin DOGRULANMIS REFERANS kaynaklari (P2c-2; tasarim notu `p2c2_tasarim.md` §1, kararlar `p2c2_kararlar.md` S1, A1-A3).

Neden: gercek veri dizi esitligi pytest disinda kosar ve `data.dizi.olay_dizisi`nin ayni yuruyusu iki yoldan cagirmasi
gerekir: kapi ailesi (`pozisyon.KosulKaynagi`, `pozisyon.KararKaynagi`) ve dondurulmus skaler referans. Bu modul ikinci
aileyi kurar. KARAR YA DA KOSUL HESABI ICERMEZ (kararlar A3): yalnizca dogrulama, cagri ve damgalama yapar.

1. KIMLIK. Cagiran FONKSIYON vermez; referans MODULUNU verir ve onu kendisi yukler. Bu modul (ve `data/`nin geri kalani)
   referansi hicbir yolla yuklemez; dosyasini DERLER ama CALISTIRMAZ (kararlar A1), derlenen kod nesneleri yalnizca
   karsilastirilir. `_modulu_dogrula` sunlari ister: (1) gercek modul nesnesi, adi ve `sys.modules` kaydi; (2) dosyasi
   deponun `data/_skaler_referans.py`si; (3) dosyanin SHA256'si on-kayit §9'daki deger; (4) modulun BUTUN ust duzey
   adlari kaynaktakiyle ayni: her fonksiyonun kod nesnesi, `__globals__`i, kapanisi ve varsayilanlari; literal sabitler;
   iceri aktarilan adlar asil nesneler; (5) cagrilan iki fonksiyon dogrulanan fonksiyonlarin kendisi; (6) takma adlar
   modulun kendisi, veri yolu `data.pozisyon`un kendisi. Sahte modul, sarmalayici ve SHA'si farkli kopya bu yuzden gecemez.
2. CIKIS KAPALI. Referans onayi IMZASIZDIR (referansin kendi aciklamasi: "Referans ikinci bir onay kaynagi degildir").
   `ReferansKararKaynagi` onu AYRI bir imza alaniyla damgalar (`_referans_imzasi`). Dizi iki alani da tanir
   (`dizi_onayi_dogrula`); `pozisyon.onay_dogrula` yalnizca kapininkini tanir. Referansla kosan dizinin olayi bu yuzden
   orneklemeye (`ornekleme`), fiyata, MAE'ye ve funding toplamina GIREMEZ. Damgalayan tek yer `ReferansKararKaynagi`dir.
3. KUME. Bu turda yalnizca KESIF (esitlik betikleri); C1 ve C2'de, pytest dahil, `TypeError`. Onay kumesi F3'te acilir.

Sinir: dayanilan veri yolunun (`pozisyon._karar_verisi`) kasitli yamalanmasi ya da ozel belirtecin ele gecirilmesi
yakalanmaz; kilit dikkatsiz bir kullanima karsi korur, kararli bir atlatmaya karsi degil.
"""

from __future__ import annotations

import ast
import functools
import hashlib
import sys
import types
from dataclasses import replace
from pathlib import Path
from types import MappingProxyType

import config
from data import eligibility as eligibility_modulu
from data import pencere as pencere_modulu
from data import pozisyon as pozisyon_modulu

REFERANS_ADI = "data._skaler_referans"
REFERANS_YOLU = Path(__file__).resolve().with_name("_skaler_referans.py")
# On-kayit §9 (rev.14): "`data/_skaler_referans.py`, SHA256 `933983b5...`".
REFERANS_SHA256 = "933983b51bd74ef23fb843bc6d1f5e5d9509240b47cdfc1b9bed3de202f7e1a9"
KUME = "KESIF"

_KOSUL_ADI, _KARAR_ADI = "sinyal_kosulu", "olay_karari"
# Kaynakta literal olmayan tek veri sabiti: degeri asil modulunkiyle karsilastirilir.
_ASILDAN = MappingProxyType({"GUNUN_SON_4H_BARI": "data.pencere"})

_REFERANS_GIZLI = object()


class ReferansDogrulanamadi(TypeError):
    """Verilen nesne dondurulmus skaler referans modulunun kendisi degil (ya da degistirilmis)."""


# --- Referans modulunun dogrulanmasi ----------------------------------------------------------------------------------

def _literal(dugum):
    """(literal mi, deger): literal ifade ya da `MappingProxyType(<literal>)`."""
    if (isinstance(dugum, ast.Call) and isinstance(dugum.func, ast.Name) and dugum.func.id == "MappingProxyType"
            and len(dugum.args) == 1 and not dugum.keywords):
        dugum = dugum.args[0]
    try:
        return True, ast.literal_eval(dugum)
    except ValueError:
        return False, None


@functools.lru_cache(maxsize=2)
def _kaynak_tablosu(kaynak: bytes) -> MappingProxyType:
    """Kaynak baytlarindan ust duzey adlarin tablosu: ad -> ("kod", kod nesnesi, varsayilanlar, anahtar varsayilanlari) |
    ("literal", deger) | ("modul", ad) | ("iceri", modul, ad) | ("kendisi",) | ("asildan", modul). Derler, CALISTIRMAZ."""
    kodlar = {k.co_name: k for k in compile(kaynak, REFERANS_ADI, "exec", dont_inherit=True).co_consts
              if isinstance(k, types.CodeType)}
    tablo: dict[str, tuple] = {}
    for d in ast.parse(kaynak).body:
        if isinstance(d, ast.Expr):
            continue
        if isinstance(d, ast.FunctionDef) and not d.decorator_list:
            varsayilan = tuple(ast.literal_eval(x) for x in d.args.defaults) or None
            anahtar = {a.arg: ast.literal_eval(x) for a, x in zip(d.args.kwonlyargs, d.args.kw_defaults)
                       if x is not None} or None
            tablo[d.name] = ("kod", kodlar[d.name], varsayilan, anahtar)
        elif isinstance(d, ast.Import):
            for a in d.names:
                tablo[a.asname or a.name] = ("modul", a.name)
        elif isinstance(d, ast.ImportFrom):
            for a in d.names:
                tablo[a.asname or a.name] = ("iceri", d.module, a.name)
        elif isinstance(d, ast.Assign) and all(isinstance(h, ast.Name) for h in d.targets):
            tamam, deger = _literal(d.value)
            for h in d.targets:
                if tamam:
                    tablo[h.id] = ("literal", deger)
                elif ast.unparse(d.value) == "sys.modules[__name__]":
                    tablo[h.id] = ("kendisi",)
                elif h.id in _ASILDAN:
                    tablo[h.id] = ("asildan", _ASILDAN[h.id])
                else:
                    raise ReferansDogrulanamadi(f"referans kaynaginda dogrulanamayan sabit: {h.id}")
        else:
            raise ReferansDogrulanamadi(f"referans kaynaginda dogrulanamayan ifade: {type(d).__name__}")
    return MappingProxyType(tablo)


def _ad_tutuyor(modul, ad: str, beklenen: tuple) -> bool:
    nesne = modul.__dict__[ad]
    tur = beklenen[0]
    if tur == "kod":
        return (type(nesne) is types.FunctionType and nesne.__globals__ is modul.__dict__ and nesne.__closure__ is None
                and nesne.__code__ == beklenen[1] and nesne.__defaults__ == beklenen[2]
                and nesne.__kwdefaults__ == beklenen[3] and not hasattr(nesne, "__wrapped__"))
    if tur == "modul":
        return nesne is sys.modules.get(beklenen[1])
    if tur == "iceri":
        kaynak = sys.modules.get(beklenen[1])
        return kaynak is not None and hasattr(kaynak, beklenen[2]) and nesne is getattr(kaynak, beklenen[2])
    if tur == "kendisi":
        return nesne is modul
    if tur == "asildan":
        return nesne == getattr(sys.modules[beklenen[1]], ad)
    deger = beklenen[1]
    if isinstance(deger, dict):
        return type(nesne) in (dict, MappingProxyType) and dict(nesne) == deger
    return type(nesne) is type(deger) and nesne == deger


def _modulu_dogrula(modul) -> None:
    """Verilen nesne, dondurulmus skaler referans modulunun kendisi mi? (modul aciklamasi, madde 1; tasarim §1.3)"""
    # (1) gercek modul nesnesi, adi ve kaydi
    if type(modul) is not types.ModuleType or modul.__name__ != REFERANS_ADI or sys.modules.get(REFERANS_ADI) is not modul:
        raise ReferansDogrulanamadi("(1) dondurulmus skaler referans modulunun kendisi gerekir.")
    # (2) dosyasi
    koken = getattr(getattr(modul, "__spec__", None), "origin", None)
    if not koken or Path(koken).resolve() != REFERANS_YOLU:
        raise ReferansDogrulanamadi("(2) referans modulu deponun dosyasindan yuklenmemis.")
    # (3) dosyanin SHA256'si
    kaynak = REFERANS_YOLU.read_bytes()
    if hashlib.sha256(kaynak).hexdigest() != REFERANS_SHA256:
        raise ReferansDogrulanamadi("(3) referans dosyasinin SHA256'si on-kayittaki deger degil (on-kayit §9).")
    # (4, 5, 6) bellekteki modul kaynaktakiyle ayni: fazla ad, eksik ad, kod nesnesi, sabit, iceri aktarim
    tablo = _kaynak_tablosu(kaynak)
    adlar = {a for a in modul.__dict__ if not (a.startswith("__") and a.endswith("__"))}
    if adlar != set(tablo):
        raise ReferansDogrulanamadi(f"(4) referans modulunun adlari kaynaktan farkli: {sorted(adlar ^ set(tablo))}")
    farkli = sorted(a for a, b in tablo.items() if not _ad_tutuyor(modul, a, b))
    if farkli:
        raise ReferansDogrulanamadi(f"(4) referans modulunun tanimlari kaynaktan farkli: {farkli}")
    if modul.__dict__["_pozisyon_asli"] is not pozisyon_modulu:
        raise ReferansDogrulanamadi("(6) referansin veri yolu `data.pozisyon` degil.")


# --- Referans imzasi (cikis kapali) ------------------------------------------------------------------------------------

def _referans_imzasi(p) -> int:
    """Kapinin imza alanindan AYRI alan: `pozisyon.onay_dogrula` bu imzayi tanimaz."""
    return hash((_REFERANS_GIZLI, pozisyon_modulu._imza(p)))


def referans_imzali(p) -> bool:
    return type(p) is pozisyon_modulu.OnaylanmisPozisyon and p._imza == _referans_imzasi(p)


def dizi_onayi_dogrula(p) -> None:
    """Dizinin kabul ettigi onay: kapinin imzasi (`pozisyon.onay_dogrula`) ya da KESIF'te referans imzasi. Kapi ailesinin
    `karar`i yalnizca `olay_karari`ni cagirir, referans imzasini yalnizca `ReferansKararKaynagi` atar."""
    if referans_imzali(p) and p.kume == KUME:
        return
    pozisyon_modulu.onay_dogrula(p)


# --- Kaynaklar ----------------------------------------------------------------------------------------------------------

def _kume_dogrula(kume) -> None:
    if type(kume) is not str or kume != KUME:
        raise TypeError(f"Referans kaynagi bu turda yalnizca {KUME} kumesinde kurulur; verilen {kume!r} (P2c-2; onay "
                        "kumesi F3'te acilir).")


class _ReferansKaynagi(pozisyon_modulu._Kaynak):
    """Iki referans kaynaginin ortak korumalari: `pozisyon._Kaynak` (imzali, degistirilemez, kopyalanamaz) + modul."""

    __slots__ = ("_ReferansKaynagi__modul", "_ReferansKaynagi__fonksiyon")
    _ADI = ""

    def __init__(self, gizli, kimlik: tuple, yapilandirma, modul):
        if type(self) is _ReferansKaynagi:
            raise TypeError("Referans kaynagi yalnizca `referans_kaynaklari` ile kurulur.")
        super().__init__(gizli, kimlik, yapilandirma)
        object.__setattr__(self, "_ReferansKaynagi__modul", modul)
        object.__setattr__(self, "_ReferansKaynagi__fonksiyon", modul.__dict__[self._ADI])

    def _modul(self):
        return self.__modul

    def _fonksiyon(self):
        """Cagrilacak fonksiyon; modul kaydi ve fonksiyonun kendisi HER cagrida yeniden denetlenir ((1) ve (5))."""
        if sys.modules.get(REFERANS_ADI) is not self.__modul or self.__modul.__dict__.get(self._ADI) is not self.__fonksiyon:
            raise ReferansDogrulanamadi(f"(5) referansin `{self._ADI}` fonksiyonu kaynak kurulduktan sonra degismis.")
        return self.__fonksiyon


class ReferansKosulKaynagi(_ReferansKaynagi):
    """Dizinin `kosul(t, capa)` argumani: YALNIZCA dondurulmus referansin `sinyal_kosulu`su."""

    __slots__ = ()
    _TUR = "referans_kosul_kaynagi"
    _ADI = _KOSUL_ADI

    def __call__(self, t, capa):
        hipotez, _, kume, sembol, donem_no = self.kimlik
        return self._fonksiyon()(t, hipotez=hipotez, yapilandirma=dict(self._yapilandirma()), capa=capa, kume=kume,
                                 sembol=sembol, donem_no=donem_no)


class ReferansKararKaynagi(_ReferansKaynagi):
    """Dizinin `karar(t, capa)` argumani: YALNIZCA dondurulmus referansin `olay_karari`si (birincil ufuk, rol "olay",
    on-kayit esikleri). Onay REFERANS imzasiyla damgalanir; damgalayan tek yer burasidir (kararlar A2)."""

    __slots__ = ()
    _TUR = "referans_karar_kaynagi"
    _ADI = _KARAR_ADI

    def __call__(self, t, capa):
        hipotez, _, kume, sembol, donem_no = self.kimlik
        tanim = pencere_modulu.hipotez_ufuklari(hipotez)
        p = self._fonksiyon()(t, tanim.birincil, tanim.bar, hipotez=hipotez, yapilandirma=dict(self._yapilandirma()),
                              rol="olay", capa=capa, birincil_ufuk=tanim.birincil, kume=kume, sembol=sembol,
                              donem_no=donem_no, asgari_hacim=eligibility_modulu.hacim_esigi(tanim.bar),
                              asgari_listeleme_yasi_gun=config.ASGARI_LISTELEME_YASI_GUN)
        if type(p) is not pozisyon_modulu.OnaylanmisPozisyon or p._imza != 0:
            raise TypeError("Referansin onayi imzasiz bir OnaylanmisPozisyon olmali.")
        return replace(p, _imza=_referans_imzasi(p))


def referans_kaynaklari(modul, hipotez, yapilandirma, *, kume, sembol, donem_no):
    """(`ReferansKosulKaynagi`, `ReferansKararKaynagi`). `modul`: cagiranin yukledigi referans modulu; kod duzeyinde
    dogrulanir (`_modulu_dogrula`). Diger parametreler yalnizca kimliktir; kurulum denetimleri kapiyla ayni
    (`pozisyon._kapi_baglami`)."""
    _kume_dogrula(kume)
    _modulu_dogrula(modul)
    b = pozisyon_modulu._kapi_baglami(hipotez, yapilandirma, "olay", kume=kume, sembol=sembol, donem_no=donem_no)
    kimlik = (b.hipotez, b.yapilandirma_kimligi, b.kume, b.sembol, int(b.donem_no))
    return tuple(sinif(pozisyon_modulu._KAYNAK_GIZLI, kimlik, b.yapilandirma, modul)
                 for sinif in (ReferansKosulKaynagi, ReferansKararKaynagi))


def referans_kaynagi_dogrula(kaynak) -> None:
    """`referans_kaynaklari` ile kurulmus, degistirilmemis bir kaynak mi ve modulu hala dogrulaniyor mu?"""
    if type(kaynak) not in (ReferansKosulKaynagi, ReferansKararKaynagi):
        raise TypeError(f"Referans kaynagi gerekir; verilen: {type(kaynak).__name__}.")
    if not kaynak._imza_tutuyor():
        raise ValueError(f"{type(kaynak).__name__} elle kurulmus ya da degistirilmis (imza tutmuyor).")
    _kume_dogrula(kaynak.kimlik[2])
    _modulu_dogrula(kaynak._modul())
    kaynak._fonksiyon()
