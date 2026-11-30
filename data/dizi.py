"""Olay dizisi kurallari: bekleme suresi, H1'de tek izleme, H3'te "ilk gun" (on-kayit §5, rev.11).

Bu kurallar tek bar duzeyinde tanimlanamaz: bir barin olay olup olmadigi, ayni coinde ayni
yapilandirmanin daha onceki barlarina baglidir. Rev.11'den once kodda hic yoktu (RESULTS §14.19
maddeleri 11, 15, 16: "bekleme suresini uygulayan kod yok", "pump, tepe ve izleme kodu yok",
"H3 sinyal kodu yok").

On-kayit §5 (rev.11):
  - **Bekleme suresi.** "Ayni coinde bir olaydan sonra, o hipotezin birincil ufku boyunca yeni
    olay sayilmaz (bekleme suresi). Sure olay barindan (t) olculur ve t + birincil ufuk anina
    kadar surer. Bekleme yalnizca olusmus olaylar icin isler: §4'teki karar noktasindan gecmemis
    bir aday beklemeyi baslatmaz. Bekleme yapilandirma basina isler; her yapilandirma kendi olay
    dizisini uretir. Bekleme donem sinirini asmaz: yeni donemde sifirlanir."
  - **H1 tek izleme** (§5 H1 madde 4). "Bir coinde ayni anda yalnizca bir izleme yurur. Izleme
    surerken pump kosulunu saglayan yeni bir bar gelirse yok sayilir: tepe ve 12 barlik sayac
    ilk pump barindan olculmeye devam eder. Izleme, teyit bariyla ya da 12 bar doldugunda biter;
    yeni bir izleme ancak bundan sonra (ve olay olustuysa bekleme suresi dolduktan sonra)
    baslayabilir. Boylece bir teyit bari en cok bir olay sayar."
  - **Izleme penceresinin donem ve kume siniri** (§5 H1 madde 4, rev.13). "Izleme yalnizca donem
    ici ve kume ici barlar uzerinde yurur, bu barlar arasinda teyit gelmezse izleme olay
    uretmeden kapanir. Donemin ya da kumenin sonuna 12 bardan az kalmisken baslayan bir pump
    bari, bu yuzden hic olay uretmeyebilir. ... Ayni kural bir olayin dayandigi butun barlar icin
    gecerlidir: sinyal pencereleri, izleme penceresi ve pump barinin kendisi ayni donemin ve ayni
    kumenin icinde olmalidir."

    Bu kural iki parcadan gelir. (1) `zamanlar` SOZLESME geregi yalnizca donem ici ve kume ici
    sinyal barlarini tasir (asagidaki argument aciklamasi), yani izleme bu barlarin disina
    cikamaz ve donem/kume sonundan sonra teyit arayamaz. (2) 12 barlik sinir TAKVIMLE olculur,
    barlarin varligiyla degil (rev.13; sizinti bulgusu S-B3): teyit araligi
    `(pump, pump + 12 x adim]`dir. Ikisi birlikte, teyidi onay verisinde ya da donem disinda
    arayan bir yolu kapatir.
  - **H3 ilk gun** (§5 H3 madde 3). "'Ilk gun', iki kosulun birlikte saglandigi KESINTISIZ
    dizinin ilk gunudur. Dizi, kosullardan biri saglanmadigi ya da §2 'Tamlik sarti' geregi
    hesaplanamadigi gunde kesilir; dizi kesildikten sonra kosullar yeniden birlikte saglanirsa
    o gun yeni bir 'ilk gun'dur ve bekleme suresi ayrica uygulanir. Kesintisiz suren bir dizinin
    icinde, bekleme suresi dolsa bile yeni olay sayilmaz."
  - **H3 dizisinin tanimi** (§5 H3 madde 3, rev.13). "Dizi kosullarla tanimlidir, karar
    noktasinin onayiyla degil: bir gun iki kosulu birlikte sagliyorsa diziye aittir, o gunde olay
    olusup olusmadigina bakilmaz. Bunun sonucu olarak, dizinin ilk gunu karar noktasindan
    gecmezse (or. funding tamligi saglanmadigi ya da giris bari bulunmadigi icin) o dizi hic olay
    uretmez; dizinin ikinci gunu 'ilk gun' sayilmaz." Kodda bu, diziyi kapi denemesinden ONCE ve
    onun sonucundan bagimsiz kurmak demektir. Dizi ayrica TAKVIMLE kesilir: seride bulunmayan
    (bar olmayan, §2 geregi hesaplanamaz) bir gun diziyi keser, listenin bitisikligine
    bakilmaz (sizinti bulgusu S-B2).

**Beklemenin ust ucu (uygulama karari, on-kayitta acikca yazili degil).** "t + birincil ufuk
anina kadar surer" cumlesi, tam o ana denk gelen barin beklemenin icinde mi disinda mi oldugunu
soylemez. Bu modul YARI ACIK okumayi uygular: bekleme araligi `(t0, t0 + h × adim]`, yani tam o
ana denk gelen bar hala beklemededir ve ilk serbest bar `t0 + (h + 1) × adim`'dir. Gerekce
on-kaydin baska yerlerdeki ayni yapisidir (§4 "Funding odemesinin sinirlari": "giris anindaki
odeme haric, cikis anindaki dahildir"; §4 "Funding sinyal penceresinin tamligi": "pencere
basina tam denk gelen kayit girmez, pencere sonuna denk gelen girer"; rev.10 bu benzetmeyi
acikca kullanir). Ilk serbest bar, olayin pozisyonunun cikis aninda (giris + h × adim) kapanan
bardir; yani yeni olay ancak oncekinin pozisyonu kapandiktan sonra sayilir. Secim tek sabitte
(`BEKLEME_UST_UC_DAHIL`) toplanmistir ve rapora acik nokta olarak yazilmistir.

**Kapinin ciktisi DOGRULANIR (sizinti bulgusu S-B1).** Rev.13'ten once `_dene`, `karar`in
dondurdugu HER nesneyi olay sayiyor ve kendi beklemesini baslatiyordu; `pozisyon.onay_dogrula`
cagrilmiyordu. Dizi ile kapi arasindaki tek baglanti denetimsiz oldugu icin olay kumesine
kapidan gecmemis bir nesne, bir KONTROL (K1/K2) pozisyonu ya da baska bir yapilandirmanin olayi
girebiliyordu. Artik her donus su dort noktada denetlenir (`_olay_dogrula`):
  1. imza: nesne gercekten `pozisyon.olay_karari`dan geldi ve degistirilmedi,
  2. rol: "olay" (on-kayit §6 rev.11 "Kontrolun ne olctugu": roller ayridir),
  3. hipotez ve yapilandirma kimligi: dizinin kostugu demetle ayni (on-kayit §5 rev.11: "Bekleme
     yapilandirma basina isler; her yapilandirma kendi olay dizisini uretir"),
  4. sorulan (t, capa) cifti: pozisyonun sinyal zamani t, capasi ise dizinin verdigi capa. H1'de
     bu, capanin IZLEMENIN ILK pump bari oldugunu garanti eder ve "bir teyit bari en cok bir olay
     sayar" (on-kayit §5 H1 madde 4) kuralini denetlenebilir kilar.
Denetim `pozisyon` modulunu import eder ama kapiyi CAGIRMAZ: cagri hala cagirandan gelir.

Modul kapiyi kendisi cagirmaz; yalnizca girdi denetiminde hipotez izgarasini ve donem kaydini `pozisyon`
uzerinden okur (P2c-2, D-C2). Kapi ve kosul degerlendirmesi cagiran tarafindan
iki cagrilabilirle verilir; boylece dizi kurallari veriden bagimsiz sinanabilir. Getiri
hesaplamaz.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace

import numpy as np
import pandas as pd

import config
from data import pencere as pencere_modulu
from data import pozisyon as pozisyon_modulu
from data import referans_kaynagi as referans_modulu
from data import sinyal as sinyal_modulu
from data import split as split_modulu

# Beklemenin ust ucu penceredeki gibi DAHILDIR (yukaridaki uygulama karari). False yapilirsa
# bekleme `(t0, t0 + h × adim)` olur ve tam o ana denk gelen bar serbest kalir.
BEKLEME_UST_UC_DAHIL = True

# H3'un "ilk gun" kurali: kesintisiz dizinin yalnizca ilk gunu olaydir.
DIZI_ILK_GUN_HIPOTEZLERI = ("H3",)
# H1'in tek izleme kurali.
IZLEMELI_HIPOTEZLER = ("H1",)


class KosulHesaplanamaz:
    """`kosul` cagrilabilirinin "deger hesaplanamadi" yaniti (on-kayit §2 "Tamlik sarti").

    `None` ile ayni anlamda kullanilir; adlandirilmis olmasi cagiranin niyetini okunur kilar.
    """


_OLAY_GIZLI = object()


@dataclass(frozen=True)
class Olay:
    """Dizi kurallarindan VE kapidan gecmis bir olay. Yalnizca `olay_dizisi` uretir.

    On-kayit §4 "Olayin kumede olusma olcutu" (rev.12): "Tek karar noktasinin onayi, bir olayin
    olusmasi icin gereklidir ama YETERLI DEGILDIR: §5'teki dizi kurallari (bekleme suresi, H1'de
    tek izleme, H3'te ilk gun) da saglanmalidir. Olay kumesi yalnizca iki kosulun birlikte
    saglandigi barlardan olusur; dizi kurallarindan gecmemis bir onay olay DEGILDIR ve hicbir
    hesaba, hicbir kontrol olcutune girmez."

    Bu yuzden nesne IMZALIDIR (`olay_dogrula`): "olay" tipi yalnizca `olay_dizisi`den cikar,
    elle kurulamaz. Kapinin onayi (`pozisyon.OnaylanmisPozisyon`) tek basina bir olay nesnesi
    uretmez; F2'nin olay kumesi `DiziSonucu.olaylar`dir. Tersi yon `_olay_dogrula`dadir: dizi de
    kapidan gecmemis bir onayi olay saymaz. Ikinci (ve zayif) bir savunma kaynak taramasidir
    (`tests/tarama_yardimcisi.DIZI_ATLATMA_DESENI`, `olay_rolu_ihlalleri`).
    """

    zaman: pd.Timestamp
    capa: pd.Timestamp | None
    pozisyon: object
    _imza: int = field(default=0, repr=False, compare=False)


def _olay_imzasi(o: Olay) -> int:
    return hash((_OLAY_GIZLI, o.zaman, o.capa, getattr(o.pozisyon, "_imza", None),
                 getattr(o.pozisyon, "rol", None), getattr(o.pozisyon, "hipotez", None),
                 getattr(o.pozisyon, "yapilandirma", None)))


def _olay_kur(zaman, capa, pozisyon) -> Olay:
    o = Olay(zaman, capa, pozisyon)
    return replace(o, _imza=_olay_imzasi(o))


def olay_dogrula(olay) -> None:
    """`olay_dizisi`nin urettigi ve degistirilmemis bir olay mi? (on-kayit §4 rev.12)

    F2'nin olay kumesini tuketen her kod bu yuklemle baslar: dizi kurallarindan gecmemis bir
    onay, elle kurulmus bir `Olay` nesnesiyle olay kumesine sokulamaz.
    """
    if not isinstance(olay, Olay):
        raise TypeError(f"Olay gerekir (dizi.olay_dizisi ciktisi); verilen: {type(olay).__name__}. Kapinin "
                        "onayi tek basina olay DEGILDIR (on-kayit §4 rev.12: dizi kurallari da gerekli).")
    if olay._imza != _olay_imzasi(olay):
        raise ValueError("Olay elle kurulmus ya da degistirilmis; yalnizca dizi.olay_dizisi uretir.")
    # Olayin tasidigi ONAY da degismemis olmali (sizinti bulgusu S-C1). `_olay_imzasi` pozisyonun
    # kendi `_imza` ALANINI karistirir; `dataclasses.replace` o alani oldugu gibi kopyaladigi icin
    # `p1` ya da `funding_toplami` bozulmus bir pozisyon tasiyan olay imza denetimini geciyordu.
    # `pozisyon.onay_dogrula` imzayi ALANLARDAN yeniden hesaplar, yani degisiklik burada duser.
    # Gerekce: olayin "hangi pozisyona ait oldugu" kimliginin parcasidir; bozulmus fiyat ya da
    # funding tasiyan bir onay, on-kayit §4'teki tek karar noktasindan gecmis onay degildir.
    pozisyon_modulu.onay_dogrula(olay.pozisyon)
    # Olayin alanlari TASIDIGI POZISYONLA tutarli olmali (madde 3b). `_olay_kur` ikisini birlikte
    # kurar, ama `Olay` imzasi `zaman`/`capa` ile pozisyonun kendi alanlarini BAGIMSIZ karistirdigi
    # icin, iki alani birlikte degistiren bir nesne (ya da `_olay_kur` yerine elle kurulmus bir
    # imza) ic tutarsiz kalabiliyordu. Tuketiciler iki yoldan birini kullanir -- `k1_adaylari`
    # `olay.zaman`a, `ornekle` pozisyonun sembolune bakar -- bu yuzden tutarlilik imzanin degil
    # DOGRULAMANIN parcasidir.
    if not pencere_modulu.ayni_an(olay.zaman, olay.pozisyon.plan.sinyal_zamani):
        raise ValueError(f"olayin zamani {olay.zaman}, tasidigi pozisyonun sinyal zamani "
                         f"{olay.pozisyon.plan.sinyal_zamani} (on-kayit §4 rev.12).")
    capa, p_capa = olay.capa, olay.pozisyon.capa
    if (capa is None) != (p_capa is None) or (
            capa is not None and not pencere_modulu.ayni_an(capa, p_capa)):
        raise ValueError(f"olayin capasi {capa}, tasidigi pozisyonun capasi {p_capa}. H1'de capa "
                         "izlemenin ILK pump baridir (on-kayit §5 H1 madde 4).")


@dataclass(frozen=True)
class Ret:
    """Dizi ya da kapi tarafindan reddedilen aday; yalnizca sayim ve iz icin."""

    zaman: pd.Timestamp
    capa: pd.Timestamp | None
    gerekce: str


@dataclass(frozen=True)
class DiziSonucu:
    olaylar: tuple[Olay, ...] = ()
    retler: tuple[Ret, ...] = ()

    @property
    def olay_zamanlari(self) -> tuple[pd.Timestamp, ...]:
        return tuple(o.zaman for o in self.olaylar)


def bekleme_sonu(olay_zamani, birincil_ufuk: int, bar: str) -> pd.Timestamp:
    """Beklemenin bittigi an: `t + birincil ufuk × adim` (on-kayit §5 rev.11)."""
    t = pencere_modulu.utc_zamani(olay_zamani, "olay_zamani")
    h = pencere_modulu.birincil_ufuk_dogrula(birincil_ufuk, bar)
    return t + h * pencere_modulu.adim(bar)


def beklemede_mi(t, olay_zamani, birincil_ufuk: int, bar: str) -> bool:
    """t bari, `olay_zamani`nda olusmus olayin bekleme suresinin icinde mi? (on-kayit §5 rev.11)

    Aralik `(olay_zamani, bekleme_sonu]` (yukaridaki uygulama karari; `BEKLEME_UST_UC_DAHIL`).
    Karsilastirmalar §4 "Zaman toleransi"na gore.
    """
    zaman = pencere_modulu.utc_zamani(t, "t")
    t0 = pencere_modulu.utc_zamani(olay_zamani, "olay_zamani")
    son = bekleme_sonu(t0, birincil_ufuk, bar)
    if not pencere_modulu.sonra(zaman, t0):
        return False  # olay barinin kendisi ve oncesi bekleme degildir
    if BEKLEME_UST_UC_DAHIL:
        return bool(pencere_modulu.ayni_ya_da_once(zaman, son))
    return bool(pencere_modulu.once(zaman, son))


def _zamanlar_dogrula(zamanlar, bar: str) -> pd.DatetimeIndex:
    indeks = pd.DatetimeIndex(zamanlar)
    if len(indeks) and indeks.tz is None:
        raise TypeError("zamanlar saat dilimsiz (tz-naive); butun zaman damgalari UTC olmali.")
    if not indeks.is_monotonic_increasing or indeks.has_duplicates:
        raise ValueError("zamanlar artan ve tekrarsiz olmali (donem ici sinyal barlari).")
    return indeks


def _kosul_sonucu(deger, yer: str):
    """`kosul` cagrilabilirinin yanitini uc duruma indirir: True, False, hesaplanamaz."""
    if deger is None or deger is KosulHesaplanamaz or isinstance(deger, KosulHesaplanamaz):
        return None
    if not isinstance(deger, (bool, np.bool_)):
        raise TypeError(f"{yer}: kosul yaniti bool ya da hesaplanamaz olmali; verilen {deger!r}.")
    return bool(deger)


def _olay_dogrula(pozisyon, *, hipotez: str, yapilandirma_kimligi: str, t, capa) -> None:
    """`karar`in dondurdugu nesne gercekten SORULAN olayin onayi mi? (sizinti bulgusu S-B1)

    On-kayit §4 "Olayin kumede olusma olcutu" (rev.12): "Tek karar noktasinin onayi, bir olayin
    olusmasi icin gereklidir ama yeterli degildir." Bu fonksiyon iliskiyi ters yonde kapatir:
    dizi kurallarindan gecen bir bar da ancak KAPININ onayiyla olay olur ve o onay baska bir
    barin, baska bir rolun ya da baska bir yapilandirmanin onayi olamaz.
    """
    referans_modulu.dizi_onayi_dogrula(pozisyon)   # imzasiz / elle kurulmus nesne burada duser (P2c-2: iki imza alani)
    if pozisyon.rol != "olay":
        raise ValueError(f"dizi yalnizca 'olay' rolundeki onayi olay sayar; verilen rol {pozisyon.rol!r} "
                         "(on-kayit §6 rev.11: kontrol ve olay roller ayridir).")
    if pozisyon.hipotez != hipotez or pozisyon.yapilandirma != yapilandirma_kimligi:
        raise ValueError(
            f"onayli pozisyon baska bir demete ait: ({pozisyon.hipotez}, {pozisyon.yapilandirma}); dizi "
            f"({hipotez}, {yapilandirma_kimligi}) kosuyor. Bekleme yapilandirma basina isler ve her "
            "yapilandirma kendi olay dizisini uretir (on-kayit §5 rev.11).")
    if not pencere_modulu.ayni_an(pozisyon.plan.sinyal_zamani, t):
        raise ValueError(f"onayli pozisyonun sinyal zamani {pozisyon.plan.sinyal_zamani}, dizi {t} barini "
                         "sordu.")
    if (capa is None) != (pozisyon.capa is None) or (
            capa is not None and not pencere_modulu.ayni_an(pozisyon.capa, capa)):
        raise ValueError(f"onayli pozisyonun capasi {pozisyon.capa}, dizi {capa} capasini sordu. H1'de capa "
                         "izlemenin ILK pump baridir (on-kayit §5 H1 madde 4: bir teyit bari en cok bir "
                         "olay sayar).")


def _kaynak_denetimi(kosul, karar, *, beklenen: tuple) -> str | None:
    """`kosul` ve `karar` cagrilabilirlerinin GIRDI denetimi (P2c-1; tasarim 6.1, kararlar A1, A2 ve 2026-11-25 A2
    karari). Yuruyusten once, bir kez:
      - `pozisyon.KosulKaynagi` / `pozisyon.KararKaynagi` ise imzasi (`pozisyon.kaynak_dogrula`) ve KIMLIGI dizinin
        argumanlariyla ayni olmalidir: (hipotez, yapilandirma kimligi, kume, sembol, donem_no). Degilse `ValueError`.
      - Kaynak degilse YALNIZCA pytest testi icinde kabul edilir (`split._pytest_testi()`; `pozisyon._test_onayi` ile
        ayni dikis; dizi kurallarini lambda kosullarla sinayan testler bu yolu kullanir). Pytest disinda, kume ne olursa
        olsun (onay kumesinde acik onay kosusu olsa bile; kararlar A1) `TypeError`.
      - Iki kaynak AYNI AILEDEN olmalidir (P2c-2): kapi ailesi ya da, yalnizca KESIF'te, dogrulanmis referans ailesi
        (`data.referans_kaynagi`). Karisik cift `TypeError`.
    Doner: "kapi" / "referans"; en az biri keyfi cagrilabilirse (yalnizca pytest) `None`.
    Bulgu neydi (kararlar A2 envanteri): `karar`in CIKTISI denetleniyordu (`_olay_dogrula`), cagrilabilirin kendisi
    denetlenmiyordu; keyfi bir `karar` `OlayOlusmaz` firlatarak olay dusurebilir, keyfi bir `kosul` dizi durumunu (H1
    izlemesi, H3 dizisi, bekleme) kaydirabilirdi. Tarama testi yalnizca dikkatsiz kullanimi yakalar; bu denetim kodda."""
    aileler = (
        ("kapi", pozisyon_modulu.KosulKaynagi, pozisyon_modulu.KararKaynagi, pozisyon_modulu.kaynak_dogrula),
        ("referans", referans_modulu.ReferansKosulKaynagi, referans_modulu.ReferansKararKaynagi,
         referans_modulu.referans_kaynagi_dogrula),
    )
    bulunan = []
    for sira, (ad, nesne) in enumerate((("kosul", kosul), ("karar", karar))):
        aile = next((a for a in aileler if type(nesne) is a[1 + sira]), None)
        beklenen_sinif = aileler[0][1 + sira].__name__
        if aile is not None:
            aile[3](nesne)
            if nesne.kimlik != beklenen:
                raise ValueError(f"olay_dizisi: `{ad}` kaynaginin kimligi {nesne.kimlik}, dizinin kimligi {beklenen}. "
                                 "Bekleme yapilandirma basina isler ve her yapilandirma kendi olay dizisini uretir "
                                 "(on-kayit §5 rev.11).")
        elif isinstance(nesne, pozisyon_modulu._Kaynak):
            raise TypeError(f"olay_dizisi: `{ad}` {beklenen_sinif} olmali; verilen {type(nesne).__name__} (kosul ve "
                            "karar kaynaklari yer degistiremez).")
        elif split_modulu._pytest_testi() is None:
            raise TypeError(f"olay_dizisi: `{ad}` {beklenen_sinif} olmali (`pozisyon.{ad}_kaynagi`); verilen "
                            f"{type(nesne).__name__}. Keyfi cagrilabilir yalnizca pytest testinde kabul edilir (P2c-1).")
        bulunan.append(None if aile is None else aile[0])
    if None not in bulunan and bulunan[0] != bulunan[1]:
        raise TypeError(f"olay_dizisi: `kosul` ({bulunan[0]}) ve `karar` ({bulunan[1]}) ayni aileden olmali (P2c-2: kapi "
                        "ve referans kaynaklari bir dizide karisamaz).")
    return None if None in bulunan else bulunan[0]


class DiziIzi:
    """Dizinin `kosul` ve `karar` cagrilarinin GOZLEMCISI (P2c-2; tasarim 2.1, kararlar A4). Yalnizca gercek veri dizi
    esitligi (`esitlik_dizi.py`) ve testler kullanir; imzali kaynaklar ve KESIF disinda kabul edilmez. Yalnizca bellekte
    yasar: yazilmaz, sayisi raporlanmaz (`__repr__` boyut vermez, `__len__` yok). Bir iz tek bir diziye baglanir."""

    __slots__ = ("_DiziIzi__kayitlar", "_DiziIzi__bagli")

    def __init__(self):
        self.__kayitlar: list = []
        self.__bagli = False

    def __repr__(self) -> str:
        return "DiziIzi()"

    def __reduce__(self):
        raise TypeError("DiziIzi serilestirilemez (yalnizca bellekte yasar).")

    def kayitlar(self) -> tuple:
        """Cagri sirasiyla (t, "kosul" | "karar", capa, sonuc). `sonuc`: donen nesne ya da ("hata", sinif, mesaj)."""
        return tuple(self.__kayitlar)

    def _bagla(self) -> None:
        if self.__bagli:
            raise ValueError("DiziIzi tek bir diziye baglanir; yeni iz kurulmali.")
        self.__bagli = True

    def _sar(self, ad: str, fonk):
        """Ayni argumanlarla AYNI nesneyi cagirir; donen nesneyi ya da istisnayi degistirmeden gecirir."""
        def izli(t, capa):
            try:
                sonuc = fonk(t, capa)
            except Exception as hata:
                self.__kayitlar.append((t, ad, capa, ("hata", type(hata), str(hata))))
                raise
            self.__kayitlar.append((t, ad, capa, sonuc))
            return sonuc

        return izli


def _iz_bagla(iz, kosul, karar, *, aile, kume):
    """`iz` verildiyse iki cagrilabilirin gozlemcili halleri. Yalnizca imzali kaynak ailelerinde ve KESIF'te."""
    if type(iz) is not DiziIzi:
        raise TypeError(f"olay_dizisi: `iz` DiziIzi olmali; verilen {type(iz).__name__}.")
    if aile is None or kume != "KESIF":
        raise TypeError("olay_dizisi: `iz` yalnizca imzali kaynaklarla ve KESIF kumesinde kabul edilir (P2c-2).")
    iz._bagla()
    return iz._sar("kosul", kosul), iz._sar("karar", karar)


def _izgara_denetimi(ad: str, indeks: pd.DatetimeIndex, donem_bas, donem_son, *, kume: str, sembol: str,
                     donem_no: int) -> None:
    """Imzali kaynaklarda `zamanlar` hipotez izgarasinin (`pozisyon.hipotez_izgarasi_barlari`) TAMAMI, donem sinirlari da
    evren tablosunun kaydi (`pozisyon.donem_kaydi`) olmalidir (P2c-2; denetci D-C2 (P2c-1)). Degilse `ValueError`.

    Bulgu neydi: kaynaklar imzaliydi ama cagiran izgaranin bir alt kumesini (ör. onceden uygunlukla suzulmus barlari) ya
    da baska sinirlari verebiliyordu; bekleme, izleme ve "ilk gun" sessizce kayardi. Keyfi cagrilabilirle (yalnizca
    pytest) kosan dizide uygulanmaz: o testler yapay izgaralarla yalnizca dizi kurallarini sinar."""
    tablo_bas, tablo_son, _ = pozisyon_modulu.donem_kaydi(sembol, donem_no)
    if donem_bas != tablo_bas or donem_son != tablo_son:
        raise ValueError(f"olay_dizisi: donem sinirlari evren tablosununkiyle ayni olmali ({sembol}, donem {donem_no}; "
                         "on-kayit §2 'Listeleme donemi').")
    izgara = pozisyon_modulu.hipotez_izgarasi_barlari(ad, kume=kume, sembol=sembol, donem_no=donem_no)
    ayni = len(indeks) == len(izgara) and bool((indeks.tz_convert("UTC") == izgara.tz_convert("UTC")).all()
                                               if len(izgara) else True)
    if not ayni:
        raise ValueError(f"olay_dizisi: `zamanlar` hipotez izgarasinin tamami olmali (`pozisyon.hipotez_izgarasi_barlari`; "
                         f"{ad}, {sembol}, donem {donem_no}); eksik, fazla ya da kaymis bar dizi durumunu kaydirirdi "
                         "(on-kayit §5; RESULTS §14.47).")


def olay_dizisi(hipotez, yapilandirma, zamanlar, bar: str, *, birincil_ufuk: int, kosul, karar,
                sembol: str, kume: str, donem_no: int, donem_baslangic, donem_bitis, iz=None) -> DiziSonucu:
    """Bir (sembol, donem, kume, yapilandirma) dizisinde olaylari sirayla bulur (on-kayit §5 rev.11).

    `sembol`, `kume`, `donem_no`: dizinin KIMLIGI; zorunludur (bulgu K-B1). Cagri bu ucluyu
    argüman olarak alir ve `karar`in dondurdugu her onay buna gore denetlenir. Rev.13'te uclu
    yalnizca cagrinin KENDI ICINDE tutarli kilinmisti: ilk olay ucluyu kuruyor, sonrakiler onunla
    karsilastiriliyordu; tek olay (ya da sifir olay) ureten bir cagrida hicbir dis referans yoktu,
    yani `karar` yanlis sembolun, baska donemin ya da baska KUMENIN onayini dondurse de kabul
    edilirdi (C1 ile KESIF ayni tarih araligini paylasir; ayiran sey coin grubudur).

    `zamanlar`: hipotezin izgarasindaki DONEM ICI ve KUME ICI sinyal barlari, artan sirada. Dizi
    kurallari donem ve kume basina isler; bekleme donem sinirini asmaz (on-kayit §5: "yeni
    donemde sifirlanir"), bu yuzden her donem icin ayri cagri yapilir.

    `donem_baslangic`, `donem_bitis`: dizinin donemi (B, yani son 4h barin acilisi); ZORUNLUDUR
    (P-C3). Her bar hem bu donemin hem de `kume`nin icinde olmali; olmayan bar `DonemDisiSinyal`
    verir. Bulgu neydi: modul ucluyu (sembol, kume, donem_no) argüman olarak aliyor ama
    `zamanlar`in o donemin ve kumenin icinde oldugunu DOGRULAMIYORDU. Donem disi bir barda kosul
    `False` dondugunde kapiya hic gitmez, yani `pozisyon`un kendi donem denetimi devreye girmez --
    ama bar dizi DURUMUNU degistirir: H1'de `izleme_pump`, H3'te `dizi_suruyor` guncellenir,
    dolayisiyla "ilk gun" ya da teyit bari KAYABILIR ve olay kumesi degisir. On-kayit §5 rev.12
    madde (a): "Izleme penceresi donem ve kume icinde kalir; bir olayin dayandigi butun barlar
    ayni donem ve kumede olmalidir."

    Sinirlarin KAYNAGI evren tablosudur (RESULTS §14.31). Imzali kaynaklarda `zamanlar`in hipotez
    izgarasinin tamami ve sinirlarin tablo kaydi oldugu denetlenir (`_izgara_denetimi`, P2c-2, D-C2);
    keyfi cagrilabilirle (yalnizca pytest) kosan dizide yalnizca aldigi sinirlarla barlar denetlenir.

    `kosul(t, capa)`: o barda hipotezin §5 kosullari saglandi mi? `True` / `False` / `None`
    (deger hesaplanamadi, §2 "Tamlik sarti"). H1'de `capa=None` cagrisi PUMP kosulunu, `capa=p`
    cagrisi p capali TEYIT kosulunu sorar. H2 ve H3'te `capa` her zaman `None`'dir.

    `karar(t, capa)`: tek karar noktasi (`pozisyon.olay_karari`). Olay olusursa onayli pozisyon
    doner, olusmazsa `pencere.OlayOlusmaz` alt sinifi firlatir. Kapidan gecmeyen aday beklemeyi
    BASLATMAZ (on-kayit §5 rev.11).

    Kaynaklar (P2c-1): F2'de `kosul` YALNIZCA `pozisyon.kosul_kaynagi(...)` (kapinin olay rolundeki
    kosulla ayni kaynaktan gelen kosul serisi), `karar` YALNIZCA `pozisyon.karar_kaynagi(...)`
    (`olay_karari`) olabilir ve ikisinin kimligi dizinin argumanlariyla aynidir (`_kaynak_denetimi`).
    Keyfi cagrilabilir yalnizca pytest testinde kabul edilir.

    `iz`: istege bagli gozlemci (`DiziIzi`; P2c-2). Yuruyusten once baglanir, ciktiyi degistirmez.

    Doner: `DiziSonucu` (olaylar ve retler). Getiri hesaplanmaz, deger raporlanmaz.
    """
    ad = sinyal_modulu._hipotez_dogrula(hipotez)
    gecerli = sinyal_modulu.yapilandirma_dogrula(ad, yapilandirma)
    kimlik = sinyal_modulu.yapilandirma_kimligi(ad, gecerli)
    if bar != config.HIPOTEZ_IZGARASI[ad]:
        raise ValueError(f"{ad} izgarasi {config.HIPOTEZ_IZGARASI[ad]}; verilen {bar!r} (on-kayit §2).")
    h = pencere_modulu.birincil_ufuk_dogrula(birincil_ufuk, bar)
    indeks = _zamanlar_dogrula(zamanlar, bar)

    olaylar: list[Olay] = []
    retler: list[Ret] = []
    # (sembol, kume, donem_no): bir cagri TEK bir dizidir ve kimligi CAGRIDAN gelir (bulgu K-B1).
    if not isinstance(sembol, str) or not sembol:
        raise TypeError("olay_dizisi: `sembol` zorunlu ve bos olmayan bir dizgi olmali (on-kayit §5 rev.11).")
    if kume not in config.KUMELER:
        raise ValueError(f"olay_dizisi: `kume` {config.KUMELER} icinden olmali; verilen {kume!r} (on-kayit §3).")
    if isinstance(donem_no, bool) or not isinstance(donem_no, int) or donem_no < 0:
        raise TypeError(f"olay_dizisi: `donem_no` negatif olmayan tamsayi olmali; verilen {donem_no!r} "
                        "(on-kayit §2 'Listeleme donemi').")
    # Kosul ve karar kaynaklarinin girdi denetimi (P2c-1): yuruyusten once; yuruyusun kendisi degismez.
    aile = _kaynak_denetimi(kosul, karar, beklenen=(ad, kimlik, kume, sembol, donem_no))
    # Donem ve kume sinirlari: butun barlar icinde olmali (P-C3). Kume araligi kume ADINDAN
    # okunur (cagiran serbest sinir vermez; `pozisyon.kume_sinirlari` ile ayni yol).
    donem_bas = pencere_modulu.utc_zamani(donem_baslangic, "donem_baslangic")
    donem_son = pencere_modulu.utc_zamani(donem_bitis, "donem_bitis")
    if pencere_modulu.sonra(donem_bas, donem_son):
        raise ValueError(f"olay_dizisi: donem_baslangic ({donem_bas}) donem_bitisten ({donem_son}) sonra "
                         "olamaz (on-kayit §2 'Listeleme donemi').")
    if aile is not None:
        _izgara_denetimi(ad, indeks, donem_bas, donem_son, kume=kume, sembol=sembol, donem_no=donem_no)
    kume_bas, kume_son = pozisyon_modulu.kume_sinirlari(kume)
    for t in indeks:
        if not pencere_modulu.donem_ici_mi(t, bar, donem_baslangic=donem_bas, donem_bitis=donem_son):
            raise pencere_modulu.DonemDisiSinyal(
                f"olay_dizisi: {t} bari [{donem_bas}, {donem_son}] doneminin icinde degil; dizi kurallari "
                "donem basina isler ve donem disi bar dizi durumunu kaydirirdi (on-kayit §5 rev.12 madde a).")
        if not (pencere_modulu.ayni_ya_da_sonra(t, kume_bas) and pencere_modulu.ayni_ya_da_once(t, kume_son)):
            raise pencere_modulu.DonemDisiSinyal(
                f"olay_dizisi: {t} bari {kume!r} kumesinin ([{kume_bas}, {kume_son}]) icinde degil; kumeler "
                "arasi veri odunc alinmaz (on-kayit §3).")
    if iz is not None:
        kosul, karar = _iz_bagla(iz, kosul, karar, aile=aile, kume=kume)
    dizi_kimligi = (sembol, kume, donem_no)
    son_olay = None          # bekleme suresinin cikti olay bari
    izleme_pump = None       # H1: yuruyen izlemenin pump bari
    dizi_suruyor = False     # H3: kesintisiz dizi suruyor mu
    onceki_bar = None        # H3: dizinin takvim bitisikligi icin islenen son bar
    adim = pencere_modulu.adim(bar)

    def _beklemede(t) -> bool:
        return son_olay is not None and beklemede_mi(t, son_olay, h, bar)

    def _dene(t, capa):
        """Kapiyi cagirir; olay olustuysa kaydeder ve beklemeyi baslatir."""
        nonlocal son_olay
        try:
            pozisyon = karar(t, capa)
        except pencere_modulu.OlayOlusmaz as hata:
            retler.append(Ret(t, capa, pencere_modulu.ret_gerekcesi(hata)))
            return False
        _olay_dogrula(pozisyon, hipotez=ad, yapilandirma_kimligi=kimlik, t=t, capa=capa)
        # Bir cagri TEK bir (sembol, kume, donem) dizisidir (yukaridaki aciklama; on-kayit §5
        # rev.11 "bekleme donem sinirini asmaz: yeni donemde sifirlanir"; §3 kumeler arasi veri
        # odunc alinmaz). Sizinti bulgusu S-C2: `_olay_dogrula` hipotez, yapilandirma, rol, t ve
        # capayi denetliyordu; sembol, kume ve donem_no denetlenmiyordu, dolayisiyla `karar` ayni
        # cagri icinde baska sembolun, baska donemin ya da baska KUMENIN onayini dondurebiliyordu
        # (C1, KESIF ile ayni tarih araligini paylasir; ayiran sey coin grubudur).
        uclu = (pozisyon.sembol, pozisyon.kume, pozisyon.donem_no)
        if uclu != dizi_kimligi:
            raise ValueError(
                f"onayli pozisyon baska bir diziye ait: {uclu}; dizi {dizi_kimligi} uzerinde kosuyor "
                f"({t} bari). Bekleme donem basina isler ve kumeler arasi veri odunc alinmaz "
                "(on-kayit §5 rev.11, §3). Uclu cagridan gelir (bulgu K-B1).")
        olaylar.append(_olay_kur(t, capa, pozisyon))
        son_olay = t
        return True

    for t in indeks:
        if ad in IZLEMELI_HIPOTEZLER:
            if izleme_pump is not None:
                # Izleme penceresi TAKVIMLE sinirlidir (on-kayit §5 H1 madde 3-4, rev.13; sizinti
                # bulgusu S-B3): teyit, pump barindan sonraki 12 bar ICINDE olmali, yani
                # `(pump, pump + 12 x adim]` araliginda. Rev.13 oncesi sinir yalnizca islenen
                # barlarin varligina bagliydi: `zamanlar`da 12. bar yoksa 13. bar hala teyit adayi
                # sayiliyordu. Simdi sinir barlarin degil takvimin isi.
                izleme_sonu = izleme_pump + config.H1_IZLEME_BAR * adim
                if pencere_modulu.ayni_ya_da_once(t, izleme_sonu):
                    # Izleme suruyor: bu bar teyit adayidir, yeni pump bari YOK SAYILIR (madde 4).
                    teyit = _kosul_sonucu(kosul(t, izleme_pump), f"{ad} teyit {t}")
                    if teyit:
                        _dene(t, izleme_pump)   # teyit bari en cok bir olay sayar
                        izleme_pump = None      # izleme teyit bariyla biter
                    elif teyit is None:
                        retler.append(Ret(t, izleme_pump, "sinyal_penceresi_tam_degil"))
                    if izleme_pump is not None and not pencere_modulu.once(t, izleme_sonu):
                        # 12 bar doldu. "Izlemeyi bitiren bar o izlemenin parcasidir ve yeni bir
                        # pump bari olarak degerlendirilmez" (rev.12): bu yuzden `continue`.
                        izleme_pump = None
                    continue
                # Bar izleme penceresinin DISINDA: takvimde 12 bar dolmus ve o anda (ya da o ana
                # kadar) teyit gelmemis. "Bu barlar arasinda teyit gelmezse izleme olay uretmeden
                # kapanir" (rev.13). Izlemeyi bitiren bir bar YOKTUR -- sinir takvimde dolmustur --
                # bu yuzden bu bar izlemenin parcasi degildir ve yeni bir pump bari olabilir;
                # bitisik seride ayni davranis gecerlidir (orada sinira denk gelen bar izlemenin
                # parcasidir ve bir sonraki bar serbesttir).
                izleme_pump = None
            if _beklemede(t):
                retler.append(Ret(t, None, "bekleme_suresi"))
                continue
            pump = _kosul_sonucu(kosul(t, None), f"{ad} pump {t}")
            if pump:
                izleme_pump = t
            elif pump is None:
                retler.append(Ret(t, None, "sinyal_penceresi_tam_degil"))
            continue

        # Dizi TAKVIMLE kesilir, listenin bitisikligiyle degil (on-kayit §5 H3 madde 3, rev.13;
        # sizinti bulgusu S-B2). Iki islenen gun arasinda bir adimdan fazla bosluk varsa aradaki
        # gun(ler) seride YOKTUR; on-kayit §2 "Tamlik sarti" geregi o gunlerde kosul hesaplanamaz
        # ve "dizi ... §2 'Tamlik sarti' geregi hesaplanamadigi gunde kesilir". Rev.13 oncesi
        # `dizi_suruyor` yalnizca ISLENEN barlarda sifirlaniyordu, bu yuzden eksik (silinmis) gun
        # diziyi kesmiyor ve sonraki gun "ilk gun" sayilmiyordu.
        if onceki_bar is not None and not pencere_modulu.ayni_an(t, onceki_bar + adim):
            dizi_suruyor = False
        onceki_bar = t
        saglandi = _kosul_sonucu(kosul(t, None), f"{ad} kosul {t}")
        if saglandi is None:
            dizi_suruyor = False               # tamlik gereği hesaplanamayan gun diziyi KESER
            retler.append(Ret(t, None, "sinyal_penceresi_tam_degil"))
            continue
        if not saglandi:
            dizi_suruyor = False
            continue
        # Dizi KOSULLARLA tanimlidir, karar noktasinin onayiyla degil (on-kayit §5 H3 madde 3,
        # rev.13): "bir gun iki kosulu birlikte sagliyorsa diziye aittir, o gunde olay olusup
        # olusmadigina bakilmaz." Bu yuzden `dizi_suruyor` ASAGIDAKI kapi denemesinden ONCE ve
        # onun sonucundan BAGIMSIZ olarak kurulur: dizinin ilk gunu kapidan gecmezse (funding
        # tamligi, giris bari vb.) o dizi hic olay uretmez ve ikinci gun "ilk gun" sayilmaz.
        ilk_gun = not (ad in DIZI_ILK_GUN_HIPOTEZLERI and dizi_suruyor)
        dizi_suruyor = True
        if not ilk_gun:
            # Kesintisiz dizinin icinde: bekleme dolsa bile yeni olay sayilmaz (madde 3).
            retler.append(Ret(t, None, "dizi_ilk_gun_degil"))
            continue
        if _beklemede(t):
            retler.append(Ret(t, None, "bekleme_suresi"))
            continue
        _dene(t, None)

    return DiziSonucu(tuple(olaylar), tuple(retler))
