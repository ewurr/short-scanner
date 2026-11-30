"""Iki asamali akisin A asamasi: sembol basina olay kumesi ve kumenin tamami (P2c-2; tasarim notu `p2c2_tasarim.md` §3.2,
kararlar `p2c2_kararlar.md` S9, S14; RESULTS §14.51 F2 gereksinimi 8 ve 10).

  - `sembol_olaylari`: bir (hipotez, yapilandirma, kume, sembol) icin kumeyle kesisen BUTUN listeleme donemlerinde
    `dizi.olay_dizisi`, YALNIZCA kapi ailesinin kaynaklariyla (`pozisyon.kosul_kaynagi`, `pozisyon.karar_kaynagi`). Izgara
    `pozisyon.hipotez_izgarasi_barlari`ndan, donem sinirlari tablodan. Bekleme donemler arasi tasinmaz (on-kayit §5).
  - `KumeOlaylari`: ayni demette kumenin BUTUN sembollerinin (`pozisyon.kume_sembolleri`) olaylari. Eksik, fazla ya da
    tekrarli sembol hatadir: eksik bir olay listesi olay barlarini K1 ve K2 havuzunda birakir ve olculen farkin yonunu
    degistirir (`ornekleme._olay_listesi`).

`OlayOlusmaz` disindaki her hata yukari cikar; hicbir sembol ya da donem sessizce atlanmaz (G10). Nesneler imzalidir,
degistirilemez, serilestirilemez (surec siniri P2d'nin konusudur; kararlar S8) ve donem isaretini tasir: kosu acilip
kapaninca okunamaz. Getiri hesaplamaz, deger ve sayi raporlamaz.
"""

from __future__ import annotations

from types import MappingProxyType

from data import dizi as dizi_modulu
from data import kume_bellegi
from data import pencere as pencere_modulu
from data import pozisyon as pozisyon_modulu
from data import sinyal as sinyal_modulu
from data import split as split_modulu

_KUME_GIZLI = object()


class _Imzali:
    """Ortak korumalar: degistirilemez, serilestirilemez, kopyasi kendisi."""

    __slots__ = ()

    def __setattr__(self, ad, deger):
        raise AttributeError(f"{type(self).__name__} degistirilemez.")

    def __delattr__(self, ad):
        raise AttributeError(f"{type(self).__name__} degistirilemez.")

    def __reduce__(self):
        raise TypeError(f"{type(self).__name__} serilestirilemez; alt surec kendi olay kumesini kurar (P2d).")

    def __copy__(self):
        return self

    def __deepcopy__(self, bellek):
        return self


def _erisim(kimlik: tuple, isaret: int) -> None:
    hipotez, yapilandirma, kume = kimlik[:3]
    if kume_bellegi.donem_isareti() != isaret:
        raise pozisyon_modulu.SeriEskidi(f"{kimlik} olay kumesi bir kosu acilisindan ya da kapanisindan once kuruldu; okuma "
                                         "reddedildi (G11 donem isareti).")
    split_modulu.onay_baglami_dogrula(hipotez, kume, yapilandirma)
    split_modulu.kesif_baglami_dogrula(kume)


def _olay_anahtari(olaylar) -> tuple:
    return tuple((o.zaman, o.capa, o._imza) for o in olaylar)


class SembolOlaylari(_Imzali):
    """Bir sembolun olay kumesi. Yalnizca `sembol_olaylari` kurar (gizli belirtec; imza kimligi ve olaylari baglar)."""

    __slots__ = ("_SembolOlaylari__kimlik", "_SembolOlaylari__donemler", "_SembolOlaylari__olaylar",
                 "_SembolOlaylari__isaret", "_SembolOlaylari__imza")

    def __init__(self, gizli, kimlik: tuple, donemler: tuple, olaylar: tuple, isaret: int):
        if gizli is not _KUME_GIZLI:
            raise TypeError("SembolOlaylari yalnizca `olay_kumesi.sembol_olaylari` ile kurulur.")
        sett = object.__setattr__
        sett(self, "_SembolOlaylari__kimlik", tuple(kimlik))
        sett(self, "_SembolOlaylari__donemler", tuple(donemler))
        sett(self, "_SembolOlaylari__olaylar", tuple(olaylar))
        sett(self, "_SembolOlaylari__isaret", int(isaret))
        sett(self, "_SembolOlaylari__imza", self._imzala())

    def _imzala(self) -> int:
        return hash((_KUME_GIZLI, self.__kimlik, self.__donemler, _olay_anahtari(self.__olaylar), self.__isaret))

    def __repr__(self) -> str:
        return f"SembolOlaylari({self.__kimlik})"

    @property
    def kimlik(self) -> tuple:
        """(hipotez, yapilandirma kimligi, kume, sembol)."""
        return self.__kimlik

    @property
    def donemler(self) -> tuple:
        return self.__donemler

    def olaylar(self) -> tuple:
        """Olaylar, zaman sirasinda. Her okuma erisim denetiminden ve imzadan gecer; her olay `dizi.olay_dogrula`dan."""
        _erisim(self.__kimlik, self.__isaret)
        pozisyon_modulu.grup_dogrula(self.__kimlik[3], self.__kimlik[2])
        if self.__imza != self._imzala():
            raise ValueError("SembolOlaylari elle kurulmus ya da degistirilmis (imza tutmuyor).")
        for o in self.__olaylar:
            dizi_modulu.olay_dogrula(o)
        return self.__olaylar


def sembol_olaylari(hipotez, yapilandirma, *, kume, sembol) -> SembolOlaylari:
    """Sembolun kumedeki olay kumesi: kumeyle kesisen her donem icin ayri dizi (yukaridaki modul aciklamasi)."""
    tanim = pencere_modulu.hipotez_ufuklari(hipotez)
    gecerli = sinyal_modulu.yapilandirma_dogrula(hipotez, yapilandirma)
    yapilandirma_kimligi = sinyal_modulu.yapilandirma_kimligi(hipotez, gecerli)
    pozisyon_modulu.kume_sinirlari(kume)
    split_modulu.onay_baglami_dogrula(hipotez, kume, yapilandirma_kimligi)
    split_modulu.kesif_baglami_dogrula(kume)
    pozisyon_modulu.grup_dogrula(sembol, kume)
    donemler = pozisyon_modulu.donem_numaralari(sembol, kume)
    if not donemler:
        raise ValueError(f"{sembol}: {kume} kumesiyle kesisen listeleme donemi yok.")
    isaret = kume_bellegi.donem_isareti()
    olaylar: list = []
    for donem_no in donemler:
        bas, bitis, _ = pozisyon_modulu.donem_kaydi(sembol, donem_no)
        kimlik = dict(kume=kume, sembol=sembol, donem_no=donem_no)
        sonuc = dizi_modulu.olay_dizisi(
            hipotez, gecerli, pozisyon_modulu.hipotez_izgarasi_barlari(hipotez, **kimlik), tanim.bar,
            birincil_ufuk=tanim.birincil, kosul=pozisyon_modulu.kosul_kaynagi(hipotez, gecerli, **kimlik),
            karar=pozisyon_modulu.karar_kaynagi(hipotez, gecerli, **kimlik), donem_baslangic=bas, donem_bitis=bitis,
            **kimlik)
        olaylar.extend(sonuc.olaylar)
    return SembolOlaylari(_KUME_GIZLI, (hipotez, yapilandirma_kimligi, kume, sembol), donemler,
                          tuple(sorted(olaylar, key=lambda o: o.zaman)), isaret)


class KumeOlaylari(_Imzali):
    """Bir (hipotez, yapilandirma, kume) demetinin TAM olay kumesi. Yalnizca `kume_olaylari` kurar."""

    __slots__ = ("_KumeOlaylari__kimlik", "_KumeOlaylari__semboller", "_KumeOlaylari__isaret", "_KumeOlaylari__imza",
                 "_KumeOlaylari__barlar", "_KumeOlaylari__imzalar")

    def __init__(self, gizli, kimlik: tuple, semboller: dict, isaret: int):
        if gizli is not _KUME_GIZLI:
            raise TypeError("KumeOlaylari yalnizca `olay_kumesi.kume_olaylari` ile kurulur.")
        sett = object.__setattr__
        sett(self, "_KumeOlaylari__kimlik", tuple(kimlik))
        sett(self, "_KumeOlaylari__semboller", MappingProxyType(dict(semboller)))
        sett(self, "_KumeOlaylari__isaret", int(isaret))
        barlar: dict = {}
        for s in sorted(semboller):
            for o in semboller[s].olaylar():
                barlar.setdefault(int(o.zaman.value), []).append(o)
        sett(self, "_KumeOlaylari__barlar", MappingProxyType({z: tuple(x) for z, x in barlar.items()}))
        sett(self, "_KumeOlaylari__imzalar", MappingProxyType({z: self._bar_imzasi(z) for z in barlar}))
        sett(self, "_KumeOlaylari__imza", self._imzala())

    def _imzala(self) -> int:
        return hash((_KUME_GIZLI, self.__kimlik, self.__isaret, tuple(sorted(self.__semboller)), len(self.__barlar)))

    def _bar_imzasi(self, z: int) -> int:
        return hash((_KUME_GIZLI, self.__kimlik, self.__isaret, z, _olay_anahtari(self.__barlar[z])))

    def __repr__(self) -> str:
        return f"KumeOlaylari({self.__kimlik})"

    @property
    def kimlik(self) -> tuple:
        """(hipotez, yapilandirma kimligi, kume)."""
        return self.__kimlik

    def _denetle(self) -> None:
        _erisim(self.__kimlik, self.__isaret)
        if self.__imza != self._imzala():
            raise ValueError("KumeOlaylari elle kurulmus ya da degistirilmis (imza tutmuyor).")

    def semboller(self) -> tuple[str, ...]:
        self._denetle()
        return tuple(sorted(self.__semboller))

    def sembolun(self, sembol: str) -> tuple:
        """Ayni coinin kumedeki BUTUN donemlerinin olaylari (K1; kararlar S9). Kumede olmayan sembol hatadir."""
        self._denetle()
        if sembol not in self.__semboller:
            raise ValueError(f"{sembol} bu olay kumesinin sembollerinden degil.")
        return self.__semboller[sembol].olaylar()

    def barin(self, t) -> tuple:
        """t barindaki butun olaylar, sembol sirasinda (K2 "o anda olay uretmemis"). Olay zamanlari hipotez izgarasinin
        barlaridir: kesin zaman esitligi (`K2BitDizisi.bit` ile ayni)."""
        self._denetle()
        z = int(pencere_modulu.utc_zamani(t, "t").value)
        if z not in self.__barlar:
            return ()
        if self.__imzalar.get(z) != self._bar_imzasi(z):
            raise ValueError("KumeOlaylari satiri degistirilmis (imza tutmuyor).")
        return self.__barlar[z]


def kume_olaylari(sembol_kumeleri) -> KumeOlaylari:
    """`SembolOlaylari` nesnelerinden kumenin TAM olay kumesi. Hepsi ayni (hipotez, yapilandirma, kume) demetinden olmali
    ve sembolleri `pozisyon.kume_sembolleri(kume)` ile tam olarak ayni olmalidir; degilse `ValueError`."""
    liste = list(sembol_kumeleri)
    if not liste:
        raise ValueError("kume_olaylari: en az bir SembolOlaylari gerekir.")
    tablo: dict = {}
    for d in liste:
        if type(d) is not SembolOlaylari:
            raise TypeError(f"SembolOlaylari gerekir (olay_kumesi.sembol_olaylari ciktisi); verilen {type(d).__name__}.")
        if d.kimlik[:3] != liste[0].kimlik[:3]:
            raise ValueError(f"butun semboller ayni demetten olmali; {d.kimlik[:3]} ile {liste[0].kimlik[:3]} karisti.")
        if d.kimlik[3] in tablo:
            raise ValueError(f"{d.kimlik[3]} iki kez verilmis.")
        tablo[d.kimlik[3]] = d
    kume = liste[0].kimlik[2]
    beklenen = set(pozisyon_modulu.kume_sembolleri(kume))
    if set(tablo) != beklenen:
        raise ValueError(f"olay kumesi {kume} kumesinin butun sembollerini kapsamali: {len(beklenen - set(tablo))} eksik, "
                         f"{len(set(tablo) - beklenen)} fazla (tamlik; on-kayit §6).")
    for s, d in tablo.items():
        if d.donemler != pozisyon_modulu.donem_numaralari(s, kume):
            raise ValueError(f"{s}: olay kumesinin donemleri tablonunkiyle ayni degil.")
    return KumeOlaylari(_KUME_GIZLI, liste[0].kimlik[:3], tablo, kume_bellegi.donem_isareti())
