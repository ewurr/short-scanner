"""P2c-2 (tasarim notu `p2c2_tasarim.md` §1.5, kararlar A4; D-C1 (P2c-1)): dizi kurallarinin YURUYUSU degismez.

On-kayit §9 (rev.14): "Dizi kuralları, kontrol örneklemesi ve istatistik, keşifte kullanılan kodun aynısıdır."

Yontem `tests/test_skaler_referans_dayanilan.py` ile ayni: AST araligi, dosya metninden, satir sonlari LF, SHA256.
`ast.dump` kullanilmaz (bicimi Python surumune bagli). Beklenen degerler P2c-2 kodundan ONCE, `f670c18`deki metinden
yazildi. Kapsam:
  - yuruyus kesiti: `olay_dizisi`nin `dizi_kimligi = (sembol, kume, donem_no)` atamasindan fonksiyonun sonuna kadar;
  - yuruyusun kullandigi ust duzey tanimlar ve sabitler.
Girdi denetimi (`_kaynak_denetimi`, `olay_dizisi`nin kesitten onceki kismi) ve `_olay_dogrula`nin imza cagrisi kapsam
DISIDIR: P2c-2'de yalnizca onlar degisir. Kesitin siniri adla bulunur; bulunamazsa test duser.
"""

from __future__ import annotations

import ast
import hashlib

from tarama_yardimcisi import KOK

KESIT = "YURUYUS_KESITI"
BEKLENEN = {
    "YURUYUS_KESITI": "0f3ecfce54c53f3800005c25d3a2ac455d42491a7fbbc1f1f9947ea86049f97e",
    "BEKLEME_UST_UC_DAHIL": "3000c5124d4970ac319fca8b2047808d9ba41e19fe164760a20fa6cf6ec4867c",
    "DIZI_ILK_GUN_HIPOTEZLERI": "58aa5a36a4ef429dcf92ff82fdf4dcabb43c70a462f8cf502f0ba23de8e385fa",
    "IZLEMELI_HIPOTEZLER": "2e1cb47dbf7ad96300d52cf2df143ebcd5d9c336764ec7a6b66ee46f5ab13a22",
    "KosulHesaplanamaz": "efd8fa91b651c1195b91ee2f49299628be06240a11f684bf4052f3a929855f2e",
    "Olay": "18d053f9b06e8ece8c780dc95374ecc83b38278d6aa267123ab07b4953843f2e",
    "_olay_imzasi": "ca5bd2b70a4ad74e5e3050bb9da2bcf05845ec014839c5c9ed0731da6801429f",
    "_olay_kur": "1f7ae6f85150886f5910e70ce2da5d44798926d2f2767caaf0e830fd90d2928c",
    "Ret": "6278dcb5e8430062827e1e6d2b6c667e633de13ce20a6fdcd3b01e1c99912478",
    "DiziSonucu": "a9d9e77dc0c97f595b7d098afb0ffc30da05f6a06affb1ed967e31a15d158c24",
    "bekleme_sonu": "7f438bcf87a1ccd4baf1697d41852a1ad4e4a326c3069fff418654aef3e39589",
    "beklemede_mi": "c614d1b00fc6e51f276cae6278ed1498eb2dd6d1c7befd2ff118c2184be6ba3c",
    "_zamanlar_dogrula": "f254942007323d9f863b64bfcd4777098a5be1871c465feb568cb318066928f4",
    "_kosul_sonucu": "cadfb252751c667b2c3515ab95591c547bad66b50fc431ff59b6b5377fa21447",
}


def _metin() -> str:
    return (KOK / "data" / "dizi.py").read_text(encoding="utf-8").replace("\r\n", "\n")


def _sha(metin: str, bas: int, son: int) -> str:
    return hashlib.sha256("".join(metin.splitlines(keepends=True)[bas - 1:son]).encode("utf-8")).hexdigest()


def _ust_duzey(agac) -> dict:
    tanim = {}
    for d in agac.body:
        if isinstance(d, (ast.FunctionDef, ast.ClassDef)):
            tanim[d.name] = d
        elif isinstance(d, ast.Assign):
            tanim.update({h.id: d for h in d.targets if isinstance(h, ast.Name)})
    return tanim


def kesit_araligi(fonk: ast.FunctionDef) -> tuple[int, int]:
    """(ilk satir, son satir): `dizi_kimligi` atamasindan fonksiyonun son ifadesine. Atama tek ve ust duzeyde olmali."""
    baslar = [d for d in fonk.body if isinstance(d, ast.Assign)
              and any(isinstance(h, ast.Name) and h.id == "dizi_kimligi" for h in d.targets)]
    assert len(baslar) == 1, "yuruyus kesitinin basi (`dizi_kimligi` atamasi) bulunamadi ya da birden cok"
    assert isinstance(fonk.body[-1], ast.Return), "yuruyus kesitinin sonu (`return`) bulunamadi"
    return baslar[0].lineno, fonk.end_lineno


def ozetler(metin: str) -> dict[str, str]:
    tanim = _ust_duzey(ast.parse(metin))
    sonuc = {KESIT: _sha(metin, *kesit_araligi(tanim["olay_dizisi"]))}
    for ad in BEKLENEN:
        if ad != KESIT:
            d = tanim[ad]
            bas = min([d.lineno] + [x.lineno for x in getattr(d, "decorator_list", [])])
            sonuc[ad] = _sha(metin, bas, d.end_lineno)
    return sonuc


def test_yuruyus_kesiti_ve_kullandigi_tanimlar_degismedi():
    bulunan = ozetler(_metin())
    degisen = sorted(ad for ad in BEKLENEN if bulunan[ad] != BEKLENEN[ad])
    assert degisen == [], (f"dizi yuruyusu degisti: {degisen}. Yuruyus F2'den F3'e birebir ayni kalir (on-kayit §9; "
                           "D-C1 (P2c-1)); degismesi gerekiyorsa dur.")


def test_kesit_testi_tek_karakterlik_degisikligi_gorur():
    """Ayirt edicilik: kesitin icindeki tek degisiklik ozeti degistirir; kesitten onceki degisiklik degistirmez."""
    metin = _metin()
    bozuk = metin.replace("        olaylar.append(_olay_kur(t, capa, pozisyon))", "        olaylar.append(_olay_kur(t, None, pozisyon))")
    assert bozuk != metin and ozetler(bozuk)[KESIT] != BEKLENEN[KESIT]
    once = metin.replace('    ad = sinyal_modulu._hipotez_dogrula(hipotez)\n', '    ad = sinyal_modulu._hipotez_dogrula(hipotez)  # x\n', 1)
    assert once != metin and ozetler(once)[KESIT] == BEKLENEN[KESIT]
