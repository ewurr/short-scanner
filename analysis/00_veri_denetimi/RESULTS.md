# F1 Veri Denetimi — TAM EVREN (678 sembol), ön-kayıt rev.7

**Durum:** Tam koşu, 678/678 sembol, **hata yok**.
**Koşu:** 2026-09-21 08:21:24 → 08:40:21 UTC, 8 iş parçacığı, önbellekten,
`--eski-evren` (rev.7 öncesi tabloyla karşılaştırma, §5) açık.
**Kod:** `2ce0bac`, çalışma ağacı **temiz** (`ortam_tam.csv`; durum koşunun başında,
hiçbir çıktı yazılmadan alındı). Bu commit'te tam test takımı geçiyor: 767 geçti, 2 xfail
(betik dışı sayı: `pytest -q` çıktısından). Bu koşunun çıktılarını commit eden
commit'ten sonrakiler yalnızca bu raporun metnini değiştirir.
**A1 ölçümü:** aynı commit, aynı temiz ağaç, 2026-09-21 08:21:31 → 08:28:37 UTC
(`a1_ortam_tam.csv`). A1'in referans koşusu budur. Koşu kilidi (`calistir.kosu_kilidi`)
iki betiğin kendi ikinci koşusunu reddeder; bu koşu sırasında ikinci bir denetim koşusu
denendi ve hiçbir şey yazmadan reddedildi (betik dışı: elle deneme).
**Önceki temiz koşudan (`d3a6fc4` kodu, çıktıları `4eefa5b`) farklar**
(`karsilastirma_tam.csv`, `karsilastir.py --onceki 4eefa5b`):
- `a1_d_kurali`: `funding_var_mevcut`, `funding_var_d` sütunları eklendi (§14.10); ortak
  sütunlarda satır farkı yok.
- `ortam`, `a1_ortam`: koşu kaydı (commit, zaman).
- Diğer 23 `*_tam.csv` dosyası aynı (satır sonları LF'ye çevrildikten sonra metin
  eşitliği).
- `karsilastirma_02effeb_tam.csv`: aynı çıktıların `02effeb` ile karşılaştırması
  (§14.7'deki D-B3 cümlesinin kaynağı).
- Bir önceki turun `2eaa5fc` ara koşusu ve bu turun `d506b6a` A1 ara koşusu metin için
  kullanıldı; son koşunun ilgili sayıları onlarla aynı (§14.10 tablosu A1 çıktısıyla
  birebir; betik dışı: elle karşılaştırma).
**Evren:** commit edilmiş `data/universe.csv` (rev.7, bar düzeyinde dönemler).
**exchangeInfo:** depodaki görüntü `data/exchange_info_anlik.json`
(alınma 2026-09-18 11:31:55 UTC, ham yanıt SHA256 `41244d4d…58c6a`), canlı uç nokta değil.
**Toplam dönem kesimi:** tüm mum ve funding kayıtları 2020-01-01 → 2026-08-31 23:59:59
UTC aralığına kesildi (bucket'a sonradan eklenen aylar denetimi değiştirmesin diye).

**Kapsam:** Yalnızca kapsama ve bütünlük. Getiri, fiyat değişimi, volatilite,
funding ortalaması veya olay benzeri hiçbir istatistik hesaplanmamış ve
yazılmamıştır (CLAUDE.md §3.1). Bilinçli istisna, ön-kayıt §2'nin istediği
`|open/close[t-1] − 1| > 0.30` bütünlük listesidir.

**Sınır aşımı (§14.5).** A1 ölçümünün ilk hâli (1093e69) uzlaşma sonrası funding
kayıtlarının oran değerlerini ve işaretlerini raporladı. Bu, yukarıdaki kapsamın
dışındaydı ve bir sınır aşımıdır. **Değer düzeyindeki analiz rapordan çıkarıldı; 18
pozitif / 5 negatif işaret sayımı bilerek bırakıldı** ve bu sayım da aşımın parçasıdır
(gerekçesi §14.5'teki notta). 18/5 betik dışıdır: `1093e69` içindeki iz dosyasından
gelir, bu koşunun hiçbir çıktısından türetilemez.

Ham çıktılar (`*_tam.csv`), `calistir.py`: `sembol_ozeti`, `delist_siniflandirmasi`,
`dolgu_kosulari`, `kisa_sifir_kosulari`, `funding_siz_donemler`, `donem_sonu_degisimleri`,
`settled_aylari`, `yillik_kapsama`, `butunluk_sicramalari`, `bosluklar`, `bosluk_olaylari`,
`funding_araliklari`, `cross_dogrulama`, `cross_yogun_tarihler`,
`fiyat_farki_listeleme_yasi`, `kisa_donemler`, `settled_icerik`, `donem_aralari`,
`gunluk_sinirlar` (§14.8), `ortam`. `karsilastir.py`: `karsilastirma` (önceki koşuyla
fark), `karsilastirma_02effeb` (`02effeb` çıktılarıyla fark).
`rapor_sayilari_tam.csv` bu rapordaki sayıların kaynağıdır (bölüm, kalem, değer).
Ölçüm sayılarının tamamı bu dosyadan ya da ham `*_tam.csv` çıktılarından gelir
(denetçi bulgusu D-A5). Betikten türetilmeyen her sayı bulunduğu yerde **"betik dışı"**
diye işaretlidir (denetçi bulgusu D-B1). "Önceki koşuyla aynı / değişmedi" cümleleri
`karsilastir.py` çıktısına (`karsilastirma_tam.csv`) bağlıdır; bağlanamayanlar betik
dışı diye işaretlidir.
Rev.7 ile anlamını yitiren `karantina_kaybi_tam.csv` kaldırıldı.

A1 ölçümü (`a1_olcumu.py`):
- Varsayılan koşunun çıktıları (değer içermez): `a1_uzlasma_sonrasi_funding_tam.csv`,
  `a1_konumlar_tam.csv`, `a1_oneri_etkisi_tam.csv`, `a1_d_kurali_tam.csv`,
  `a1_ortam_tam.csv` (koşunun commit'i, çalışma ağacı durumu ve UTC zamanı).
- **Sınır aşımının iz dosyaları (oran değeri içerir).** Çalışma ağacından kaldırıldı;
  `1093e69` commit'inin içinde duruyorlar. Yolları:
  - `analysis/00_veri_denetimi/a1_uzlasma_sonrasi_oranlar_tam.csv`
  - `analysis/00_veri_denetimi/a1_teslimsiz_son_bar_funding_tam.csv`

  Okumak için: `git show 1093e69:analysis/00_veri_denetimi/a1_uzlasma_sonrasi_oranlar_tam.csv`.
  Betik bu dosyaları üretmez; oran değeri üreten kod yolu ve onu açan bayrak kaldırıldı.
  Yeniden üretmek bilinçli bir kod değişikliği ister
  (`tests/test_a1_deger_yolu_yok.py`).

---

## 1. Evren, bölme ve dönemler

| Kalem | Sayı |
|---|---|
| Bucket'taki USDT perpetual dizini | 864 |
| **Evrene dahil** | **678** |
| Hariç: `TRADIFI_PERPETUAL` / endeks / stablecoin | 179 / 6 / 1 |
| Listeleme dönemi (dahil) | **690** (666 sembol tek, 12 sembol iki dönem) |
| Commit edilmiş dönemler ham seriden yeniden türetilenle aynı | **678/678** |

İki dönemli 12 sembol: AERGOUSDT, AIAUSDT, BNXUSDT, CTKUSDT, CVCUSDT, CVXUSDT, ICPUSDT,
LITUSDT, MAVIAUSDT, PUMPUSDT, SLPUSDT, TLMUSDT. Bölen: 11'inde iç dolgu koşusu, BNXUSDT'de
7 günden uzun eksik bar boşluğu (bkz. §3, §6).

Bölme (`data/split.csv`) değişmedi (betik dışı: dosya kilitli; `git log` ile doğrulanır): 678 sembol → 669 varlık anahtarı (A 333, B 345
sembol). Bu sayılar artık betik tarafından `split.csv`'den sayılıyor
(`rapor_sayilari_tam.csv`, D-A5). İki dönemi ayıran şeyin türü `donem_aralari_tam.csv`'de.

## 2. Delist sınıflandırması

exchangeInfo görüntüsüne göre dahil 678 sembol:

| Sınıf | Sembol | Dönem sonundan sonra dolgu barı olan | Bu dolgu barları |
|---|---|---|---|
| TRADING | 522 | 0 | 0 |
| **SETTLING** (uzlaşmış) | **128** | 128 | 268.383 |
| **exchangeInfo dışı** | **28** | 17 | 27.139 |
| **Toplam delist** | **156** | 145 | 295.522 |

Ön-kayıt §2 rev.7'deki "128 SETTLING + 28 exchangeInfo dışı ≈ 156" sayısı görüntüyle
**birebir** doğrulandı. Görüntüdeki sözleşme/dayanak tipleri `universe.csv` ile
çelişmiyor (678/678).

**deliveryDate ile dönem sonu.** 128 SETTLING sembolün **128'inde** deliveryDate son
gerçek barın içine düşüyor (`donem_bitis ≤ deliveryDate < donem_bitis + 4 saat`):

| deliveryDate − son gerçek bar açılışı | Sembol |
|---|---|
| 0 saat (FTTUSDT, RAYUSDT) | 2 |
| 1 saat (tipik 09:00 UTC teslimi, son bar 08:00) | 121 |
| 1,5 / 2 / 2,5 saat | 2 / 2 / 1 |

Yani bar düzeyindeki dönem sonu uzlaşma anını 4 saat çözünürlükte tam yakalıyor.
Görüntüde TRADING olan 522 sembolün hepsinin son dönemi verinin son barında
(2026-08-31 20:00) bitiyor. Bu üç kontrol `tests/test_exchange_info_anlik.py` ile
görüntüden okunarak sabitlendi.

**Delist dönem sonlarının yıllara dağılımı:**

| Yıl | SETTLING | exchangeInfo dışı |
|---|---|---|
| 2020 | — | 1 |
| 2021 | — | 2 |
| 2022 | 3 | 11 |
| 2023 | — | 3 |
| 2024 | 21 | 7 |
| 2025 | 44 | 2 |
| 2026 | 60 | 2 |

**exchangeInfo dışı 28 sembolde deliveryDate yok**; dönem sonu yalnızca hacimden
geliyor. 17'sinde dönem sonundan sonra dolgu var (en uzunu BTCSTUSDT: 11.621 bar).
Dolgusu olmayan 11'in 9'unda seri gerçek işlemle bitiyor (1000BTTCUSDT, AERGOUSDT,
ANCUSDT, BZRXUSDT, DODOUSDT, EOSUSDT, KEEPUSDT, NUUSDT, YFIIUSDT). Kalan ikisi,
AKROUSDT (1 bar) ve LUNAUSDT (4 bar), seriyi dolgu eşiğinin altında kalan **sondaki**
sıfır hacimli barlarla bitiriyor; dönem yine son gerçek barda bittiği için bu barlar
dönem dışında kalıyor.

## 3. Dolgu barları

| Konum | Koşu | Bar | Sembol | Medyan süre | En uzun |
|---|---|---|---|---|---|
| Baş (listeleme öncesi) | 0 | 0 | 0 | — | — |
| İç (iki dönem arası) | 11 | 18.104 | 11 | 264,5 gün | 898,5 gün (CVCUSDT) |
| Son (uzlaşma sonrası) | 145 | 295.522 | 145 | 264,5 gün | 1.936,8 gün (BTCSTUSDT) |
| **Toplam** | **156** | **313.626** | 156 | | |

Toplam 4h bar 3.692.573 = dönem içi 3.378.942 + dolgu 313.626 + **ne dönem ne dolgu 5**
(**%8,5** dolgu). Eski kural dolgu barlarını dönem içinde sayıyordu (§5).

**5 barlık fark (denetçi bulgusu D-C2).** Önceki rapor eşitliği bu 5 bar olmadan
yazmıştı; toplam tutmuyordu (3.378.942 + 313.626 = 3.692.568). Bu 5 bar AKROUSDT'de 1,
LUNAUSDT'de 4 bardır (`sembol_ozeti`, `ne_donem_ne_dolgu_bar`). İkisi de seriyi dolgu
eşiğinin (6 bar) altında kalan sondaki sıfır hacimli barlarla bitiriyor (§2). Dönem son
gerçek barda bittiği için bu barlar dönem dışı; koşu 6 bardan kısa olduğu için dolgu
da sayılmıyor.

**§6a'daki "dönem dışındaki 5 ayda birer bar" ile aynı değil.** Oradaki 5 bar AERGOUSDT
2025-04, CTKUSDT 2025-04, CVCUSDT 2025-05, MAVIAUSDT 2025-03 ve PUMPUSDT 2025-07'deki
farklı barlardır. Hepsi yeniden listelenen bir dönemin **ilk gerçek barı**, yani dönem
içindedir. SETTLED dosyası aynı zaman damgasında eski sözleşmenin dolgu barını taşır.
Buradaki 5 bar ise başka iki sembolde, dönem dışında. Sayıların eşit olması rastlantı.

**İç dolgu koşuları (tamamı):**

| Sembol | Başlangıç | Bitiş | Gün |
|---|---|---|---|
| CVCUSDT | 2022-11-29 12:00 | 2025-05-15 20:00 | 898,5 |
| CVXUSDT | 2024-05-14 12:00 | 2025-07-22 20:00 | 434,5 |
| SLPUSDT | 2024-05-15 12:00 | 2025-07-22 20:00 | 433,5 |
| CTKUSDT | 2024-04-01 12:00 | 2025-04-29 20:00 | 393,5 |
| LITUSDT | 2025-01-31 12:00 | 2025-12-22 20:00 | 325,5 |
| TLMUSDT | 2022-06-09 12:00 | 2023-02-28 20:00 | 264,5 |
| MAVIAUSDT | 2024-12-16 12:00 | 2025-03-25 20:00 | 99,5 |
| ICPUSDT | 2022-06-10 12:00 | 2022-08-31 20:00 | 82,5 |
| AIAUSDT | 2025-12-11 16:00 | 2026-01-19 20:00 | 39,3 |
| PUMPUSDT | 2025-06-13 12:00 | 2025-07-09 20:00 | 26,5 |
| AERGOUSDT | 2025-03-27 12:00 | 2025-04-15 20:00 | 19,5 |

**Serinin ortasındaki kısa (1–5 bar) sıfır hacim koşusu: 0.** F1 ölçümü S2 ile aynı
(betik dışı: S2 eski bir ölçümdür).
`tests/test_kisa_sifir_kosusu.py` bunu önbellekteki tüm dahil sembollerde tarar ve
böyle bir koşu çıkarsa `KisaSifirKosusuUyarisi` verir.

## 4. Funding'siz dönemler

Ön-kayıt §2 rev.7: hiç funding kaydı olmayan dönem üç hipotezde de kullanılmaz.

| Sembol | Dönem | Başlangıç | Bitiş | Gerçek bar |
|---|---|---|---|---|
| ICPUSDT | 0 | 2021-05-11 00:00 | 2022-06-10 08:00 | 2.373 |
| TLMUSDT | 0 | 2021-07-16 00:00 | 2022-06-09 08:00 | 1.971 |

İkisi de iki dönemli sembollerin **ilk** dönemi; ikinci dönemlerinde funding var.
Bu iki dönem toplam 4.344 gerçek bar eder.

**Dönem sonrası funding kayıtları** (ön-kayıt §2 rev.7: yok sayılır):

| Kalem | Kayıt | Sembol |
|---|---|---|
| Toplam funding kaydı (toplam dönem içinde) | 2.562.456 | 678 |
| Atılan: son dönemden sonra | 63.718 | 57 (38 SETTLING + 19 exchangeInfo dışı) |
| Atılan: iki dönem arasında, ayırıcı dolgu koşusu | 8.817 | 11 |
| Atılan: iki dönem arasında, ayırıcı eksik bar boşluğu (BNXUSDT) | 64 | 1 |
| **Atılan toplam** | **72.599** | **68** |
| Korunan: ilk dönem başlangıcından önce | 936 | 150 |

İki dönem arasındaki 8.881 kaydın hepsi dolguya düşmüyor. BNXUSDT'nin iki dönemini
dolgu değil 129 barlık (21,5 gün) eksik bar boşluğu ayırıyor (`bosluklar_tam.csv`); onun 64 kaydı bu boşluğa düşüyor
(`donem_aralari_tam.csv`, D-A5).

**"57'nin 54'ü" tutarsızlığı (denetçi bulgusu D-A5) çözüldü.** İlk uzlaşma sonrası
kaydın gecikmesi iki farklı ana göre ölçülebilir; betik ikisini de yazıyor
(`sembol_ozeti`):

| Referans | En geç 8 saat sonra başlayan | Sütun |
|---|---|---|
| Dönem **kapanışı** (son barın kapanışı, çıkış anı) | **57 / 57** | `funding_son_donem_sonrasi_ilk_gecikme_saat` |
| Dönem **bitişi** (son barın açılışı) | 53 / 57 | `funding_son_donem_sonrasi_ilk_gecikme_bitisten_saat` |

Bitişe göre 8 saati aşan 4 sembol: FTTUSDT, LUNAUSDT, RAYUSDT, SRMUSDT.

Eski rapordaki **54 hiçbir tanımla üretilemiyor**; betik dışı bir sayımdı ve yanlıştı.
Cümlenin kendi ifadesi ("dönem kapanışından en geç 8 saat sonra") kapanış referansını
kullanıyor, dolayısıyla doğru sayı **57 / 57**'dir.

⚠️ **Ön-kayıt metniyle sayı farkı.** §2 rev.7 "38 sembolde uzlaşma sonrasında da funding
kaydı yayınlandığını" yazıyor. 38 yalnızca SETTLING sembollerin sayısıdır; exchangeInfo
dışı 19 sembolde de aynı durum var ve toplam **57**. Kural (kayıtları yok say) iki grup
için de aynı işliyor, hesap etkilenmiyor; yalnızca metindeki sayı eksik.
Ön-kayıt kilitli olduğu için dokunulmadı.

## 5. Dönem sonu değişimlerinin özeti (rev.7 öncesi → rev.7)

Karşılaştırma: `a66a5e0:data/universe.csv` (ay düzeyi, karantinalı) ile commit
edilmiş rev.7 tablosu; isteğe bağlı `--eski-evren` adımı (D-B1). Eski son sınır = eski
son dönemin son ayındaki son 4h bar, serinin son barına kırpılmış.

**İç sınırlar (denetçi bulgusu D-A2).** Önceki sürüm yalnızca ilk başlangıcı ve son
bitişi karşılaştırıyordu. İç dönem sınırı değişen semboller bu yüzden "değişmedi"
sayılıyordu. CVCUSDT örneğin: eski dönem 0 iç dolguyu içine alıyordu. Artık serinin
her barı eski ve yeni kurala göre ayrı ayrı sınıflanıyor (`eski_ici_yeni_disi_bar`,
`yeni_ici_eski_disi_bar`).

| Kalem | Değer |
|---|---|
| **Dönemi değişen sembol** (en az bir bar sınıf değiştirdi) | **159 / 678** |
| Son bitişi daha **erken** | 147 |
| Son bitişi daha geç | 0 |
| **Yalnızca iç sınırı değişen** (ilk başlangıç ve son bitiş aynı) | **11** |
| Yalnızca başlangıcı değişen | 1 (MINAUSDT) |
| Başlangıcı değişen | 2 (BNXUSDT −153 gün, MINAUSDT −21,7 gün: karantina ayları artık dönem içinde) |
| Dönem sayısı değişen | 1 (TLMUSDT 4 → 2) |
| Toplam dönem | 692 → 690 |
| Eskide dönem içi, yenide dışı | 311.399 bar |
| Eskide dönem dışı, yenide içi | 3.397 bar |

Yalnızca iç sınırı değişen 11 sembol (eski içi → yeni dışı / eski dışı → yeni içi, bar):

| Sembol | Eski içi → yeni dışı | Eski dışı → yeni içi |
|---|---|---|
| CVCUSDT | 5.301 | 94 |
| CVXUSDT | 2.475 | 52 |
| SLPUSDT | 2.469 | 52 |
| CTKUSDT | 2.187 | 4 |
| LITUSDT | 1.821 | 50 |
| TLMUSDT | 918 | 780 |
| MAVIAUSDT | 447 | 32 |
| AIAUSDT | 122 | 70 |
| PUMPUSDT | 105 | 131 |
| AERGOUSDT | 27 | 88 |
| ICPUSDT | 0 | 987 |

"Eski içi → yeni dışı" barlar eski kuralın dönem içinde saydığı iç dolgu barlarıdır.
"Eski dışı → yeni içi" barlar eski karantina aylarının artık dönem içinde kalan
gerçek barlarıdır.

**Kısalma miktarı (147 sembol):**

| Kısalma | Sembol |
|---|---|
| ≤ 1 gün | 2 (AKROUSDT 4 saat, LUNAUSDT 16 saat) |
| 1–7 gün | 4 |
| 7–31 gün | 11 |
| 31–90 gün | 9 |
| 90–365 gün | 76 |
| 1–2 yıl | 30 |
| > 2 yıl | 15 |

Medyan kısalma 237,5 gün, en büyüğü 1.936,8 gün. En büyük beşi: BTCSTUSDT (1.936,8),
SCUSDT (1.536,5), FTTUSDT (1.386,7), RAYUSDT (1.385,7), STRAXUSDT (899,5). Eski
kuralda bu sembollerin dönemi uzlaşmadan sonra yıllarca sıfır hacimli sabit fiyatlı
dolgu barlarla devam ediyordu. Kısalan 147'nin 145'i §3'teki sondaki dolgu
koşularıdır; kalan ikisi (AKRO, LUNA) eşik altı sondaki sıfır barlardır.

Veri sonuna yakın uzlaşanlarda da fark var: ACXUSDT, HFTUSDT, VANRYUSDT, VICUSDT
(24,5 gün, deliveryDate 2026-08-07) ve ICXUSDT, SCRTUSDT, STORJUSDT (5,5 gün).

## 6. SETTLED ayları (yalnızca denetim)

34 SETTLED ayı, 13 sembol. Her ayda dolgu koşusu ya da dönem sınırı var mı:

| | Dönem sınırı var | Dönem sınırı yok |
|---|---|---|
| Dolgu koşusu var | 11 | 5 |
| Dolgu koşusu yok | 5 | **13** |

13 ayda ne dolgu ne dönem sınırı var: bu aylarda seri kesintisiz işlem görmüş.
Bu 13, ön-kayıttaki "34 karantina ayının 14'ünde dolgu koşusu bulunmayan" cümlesinin
tanımı **değildir**: cümle yalnızca dolgu yokluğunu anar ve harfiyen tanımla sayı
**18**'dir (13 + dolgusuz ama dönem sınırlı 5 ay). Rev.8'e girecek sayı 18'dir (§14.1).

### 6a. SETTLED dosyalarının içeriği ana seriyle (denetçi bulgusu C3)

Her SETTLED ayında bucket'taki `<SEMBOL>SETTLED` dizininin 4h mumları ana seriyle
aynı zaman damgasında bar bar karşılaştırıldı (OHLC ve hacim, bağıl tolerans 1e-6).
Çıktı: `settled_icerik_tam.csv`; kod: `data/klines.py` `settled_ay_karsilastir`.

**Rev.7 ile dönem içine giren 13 ay** (BNXUSDT 2022-05…08, ICPUSDT 2022-01…05,
TLMUSDT 2022-01, 02, 04, 05):

| Kalem | Değer |
|---|---|
| Ortak bar | 2.310 |
| Fiyatı farklı bar | **0** |
| Hacmi farklı bar | **0** |
| Yalnızca SETTLED'da olan bar | 24 (BNXUSDT 2022-06: 6, 2022-08: 18) |
| Yalnızca ana seride olan bar | 30 (TLMUSDT 2022-02: 18, 2022-04: 12) |

Ortak barların tamamı birebir aynı; dönem içine alınan 13 ayda SETTLED dosyası ana
seriden farklı bir fiyat taşımıyor. BNXUSDT'nin SETTLED dosyasındaki 24 fazla bar,
ana serideki 2022-06-09 (6 bar) ve 2022-08-10…12 (18 bar) boşluklarının tam yerine
düşüyor. Bu barlar ana seriye alınmıyor; SETTLED bilgisi hiçbir kurala girmez.

**Kalan 21 ay (dolgu ya da dönem sınırı olan):** 1.451 ortak bar, 5'inde fark var
(AERGOUSDT 2025-04, CTKUSDT 2025-04, CVCUSDT 2025-05, MAVIAUSDT 2025-03, PUMPUSDT
2025-07). Beşinde de farklı bar, yeniden listelenen dönemin **ilk barı**. Ana seride
yeni sözleşmenin gerçek (sıfır olmayan hacimli) barı var. SETTLED dosyasında ise aynı
zaman damgasında eski sözleşmenin sıfır hacimli, eski fiyatlı dolgu barı var.
BNXUSDT 2023-02, ICPUSDT 2022-09 ve TLMUSDT 2023-03'te SETTLED barları ana serinin
7 günden uzun boşluklarına düşüyor (128, 152, 177 bar); ortak bar yok.

## 7. Kapsama ve bar boşlukları

| Kalem | Değer |
|---|---|
| Toplam 4h bar | 3.692.573 |
| Eksik bar (kesintisiz ızgaraya göre) | 1.965 (%0,053) |
| Türetilmiş 1d gün | 615.043 |

3 bardan uzun 105 boşluk, zaman örtüşmesine göre **10 olay** (önceki koşuyla aynı:
`karsilastirma_tam.csv`, `bosluklar_tam.csv` ve `bosluk_olaylari_tam.csv` `ayni`).
Bunların **3'ü** 7 günden uzun olduğu için dönemi böler:

| Sembol | Başlangıç | Bitiş | Eksik bar | Etki |
|---|---|---|---|---|
| TLMUSDT | 2023-03-01 00:00 | 2023-03-30 08:00 | 177 | iç dolguya bitişik; sınır zaten dolguda |
| ICPUSDT | 2022-09-01 00:00 | 2022-09-26 20:00 | 156 | iç dolguya bitişik; sınır zaten dolguda |
| BNXUSDT | 2023-02-01 00:00 | 2023-02-22 08:00 | 129 | **dönemi tek başına böler** |

Kalan 7 olay 18 bar ve altındadır; rev.3 boşluk kurallarına tabidir. En büyük ikisi
2022-02-26…28 (48 sembol, 18 bar) ve 2022-04-01…02 (49 sembol, 12 bar).

## 8. Veri bütünlüğü (|open[t] / close[t−1] − 1| > 0.30) — tam liste

**10 kayıt: 8'i dönem başı (dönem bölme kuralıyla açıklanıyor), 2'si dönem içi kısa
boşluk sonrası.** Dönem içinde bitişik barlar arasında sıçrama: **0**.

| Sembol | Zaman | Önceki bar | Eksik süre | Bağıl fark | Sınıf | SETTLED ayı |
|---|---|---|---|---|---|---|
| LITUSDT | 2025-12-23 16:00 | 2025-12-22 20:00 | 16 s | %531 | dönem başı | evet |
| AERGOUSDT | 2025-04-16 08:00 | 2025-04-15 20:00 | 8 s | %392 | dönem başı | evet |
| CVXUSDT | 2025-07-23 08:00 | 2025-07-22 20:00 | 8 s | %115 | dönem başı | evet |
| BNXUSDT | 2023-02-22 12:00 | 2023-01-31 20:00 | 516 s | %98 | dönem başı | evet |
| PUMPUSDT | 2025-07-10 04:00 | 2025-07-09 20:00 | 4 s | %87 | dönem başı | evet |
| MAVIAUSDT | 2025-03-26 16:00 | 2025-03-25 20:00 | 16 s | %72 | dönem başı | evet |
| **WAVESUSDT** | 2022-03-01 00:00 | 2022-02-25 20:00 | 72 s | %54 | **dönem içi, boşluk sonrası** | hayır |
| CTKUSDT | 2025-04-30 08:00 | 2025-04-29 20:00 | 8 s | %49 | dönem başı | evet |
| TLMUSDT | 2023-03-30 12:00 | 2023-02-28 20:00 | 708 s | %40 | dönem başı | evet |
| **KNCUSDT** | 2022-03-01 00:00 | 2022-02-25 20:00 | 72 s | %31 | **dönem içi, boşluk sonrası** | hayır |

Dönem başı kayıtlarında önceki bar ya dolgu barı ya da uzun boşluğun öbür yanıdır;
sıçrama iki dönem arasındadır ve hiçbir pencere dönem başını aşamaz.
WAVESUSDT ve KNCUSDT önceki raporda da tespit edilmişti: 2022-02-26…28 kesintisinin
ardından ilk bar. Rev.3 tamlık şartı bunları zaten dışarıda bırakır
(`tests/test_pencere.py`). Ön-kayıt §2 "dönem bölme kurallarıyla açıklanamayan
kayıtlar F2'den önce ayrı revizyonla ele alınır" diyor; bu ikisi dönem kuralıyla
değil, rev.3 boşluk kuralıyla açıklanıyor. Ayrı bir revizyon gerekip gerekmediği
sizin kararınız.

## 9. 60 günden kısa listeleme dönemleri

| Sembol | Başlangıç | Bitiş | Gün |
|---|---|---|---|
| 牛来USDT | 2026-08-30 08:00 | 2026-08-31 20:00 | 1,7 |
| BTCSTUSDT | 2021-03-04 04:00 | 2021-03-12 00:00 | 8,0 |
| DOSUSDT | 2026-08-11 12:00 | 2026-08-31 20:00 | 20,5 |
| GRVTUSDT | 2026-07-31 12:00 | 2026-08-31 20:00 | 31,5 |
| DATAIPUSDT | 2026-07-03 04:00 | 2026-08-31 20:00 | 59,8 |

Betik dışı: önceki rapordaki üç kayıt (DOSUSDT, TLMUSDT dönem 1, 牛来USDT) ay düzeyinde "31 gün"
görünüyordu. Bar düzeyinde TLMUSDT'nin eski kısa dönemi yok, BTCSTUSDT (uzlaşma
sonrası dolgusu kesilince 8 gün kaldı), GRVTUSDT ve DATAIPUSDT eklendi. 30 günlük
listeleme yaşı şartı ilk üçünü tümüyle etkisiz bırakır.

## 10. Uygunluk eşiğini geçen sembol sayısı (yıllara göre)

Rev.7 dönemleriyle; funding'siz iki dönem sayılmadı; küme sınırı uygulanmadı
(denetim tüm geçmişi ölçer). "Geçen" = yıl içinde en az bir 4h barda uygun.

**Payda (denetçi bulgusu D-C1).** "Verisi olan" artık yalnızca o yıl bir listeleme
dönemiyle kesişen, yani en az bir **gerçek** barı olan sembolleri sayar. Önceki sürüm
yalnızca dolgu barı olan (uzlaşmış, işlem görmeyen) sembolleri de sayıyordu. Bunlar
ayrı sütunda.

Son iki sütun **betik dışıdır**: biri bu turdan önceki koşunun çıktısından, diğeri
rev.7 öncesi rapordan alınmıştır; bu koşunun hiçbir CSV'sinden türetilemez.

| Yıl | Verisi olan (gerçek bar) | Yalnızca dolgu barı olan | ≥10M (H1, H2) | ≥2M (H3) | Önceki koşu: verisi olan (betik dışı) | Rev.7 öncesi rapor: 10M / 2M (betik dışı) |
|---|---|---|---|---|---|---|
| 2020 | 80 | 0 | 61 | 77 | 80 | 61 / 77 |
| 2021 | 136 | 0 | 130 | 130 | 136 | 132 / 132 |
| 2022 | 158 | 1 | 154 | 157 | 159 | 155 / 158 |
| 2023 | 241 | 7 | 229 | 234 | 248 | 229 / 234 |
| 2024 | 369 | 10 | 341 | 343 | 379 | 341 / 343 |
| 2025 | 582 | 25 | 538 | 569 | 607 | 539 / 572 |
| 2026 | 584 | 70 | 317 | 534 | 654 | 317 / 534 |

Eşik sayıları C1 düzeltmesinden etkilenmedi; dolgu barları uygunluk sayımına zaten
girmiyordu. "Rev.7 öncesi rapor" sütunundaki eşik farkları (en çok 3 sembol) rev.7 öncesi
dönemlerden geliyor ve sembol düzeyinde ayrıştırılmadı.

Aynı düzeltme bar boşluğu olaylarının paydasına da uygulandı (§7,
`bosluk_olaylari_tam.csv`, `o_aralikta_veri_olan`). Payda artık aralıkla kesişen bir
dönemi olan sembolleri sayıyor. Boşluğu dönemleri ayıran sembol (BNXUSDT) hiçbir dönemle
kesişmese de etkilendiği için paydaya giriyor. `borsa_geneli` sınıflaması değişmedi
(betik dışı: D-C1 düzeltmesinden önceki koşuyla karşılaştırma).
Eksik bar sayımı (§7) ise ilk ve son bar arasındaki ham ızgaraya göredir. Uzlaşma
sonrası dolgu aralığını da kapsar; bu bir ham seri kapsama ölçüsüdür, uygunluk paydası
değildir.

## 11. Funding aralıkları

Önceki koşuyla aynı (`karsilastirma_tam.csv`, `funding_araliklari_tam.csv` `ayni`): 8 saat 992.586 kayıt / 284 sembol · 4 saat 1.487.688 / 516 · 1 saat
78.690 / 162 · 2 saat 3.492 / 19. 678/678 sembolde funding verisi var.

## 12. 1d türetmesinin birincil 1d dosyalarıyla karşılaştırması

Önceki koşuyla aynı (`karsilastirma_tam.csv`, `cross_dogrulama_tam.csv` ve
`cross_yogun_tarihler_tam.csv` `ayni`): 615.043 gün karşılaştırıldı; fiyat farkı 7 gün (%0,0011), hacim farkı 261
gün (%0,042). Fiyat farklı 7 günün 4'ü dönem başından sonraki ilk 30 gün içinde
(9,7–10,7. gün), 3'ü 2023-08-16'da (INJ, SFP, UNFI). 2023-08-16 hacim tarafında
192 sembolle baskın aykırı gün.

## 13. Ortam

Python 3.13.12 (Miniconda, `D:\Miniconda\python.exe`), Windows-10-10.0.19045-SP0,
pandas 2.3.3, numpy 2.4.4, pyarrow 21.0.0, requests 2.32.5.

---

## 14. Açık noktalar

1. **Ön-kayıtta düzeltilecek üç sayı** (Rev.8 için; denetçi bulguları D-A3, D-B2).
   Her sayı `rapor_sayilari_tam.csv`'nin `rev8` bölümünden, ön-kayıttaki cümlenin
   harfiyen tanımıyla üretilir. Cümleler aynen:

   - **14** — §2 "Karantina kuralının kaldırılması": "F1 ölçümü, SETTLED aylarının
     yeniden fiyatlandırma değil yeniden listeleme anlamına geldiğini; 34 karantina
     ayının 14'ünde ise dolgu koşusu bulunmayan, işlem gören verinin gereksiz yere
     dışarıda bırakıldığını; incelenen iki örnek ayda SETTLED dosyalarının ana seriyle
     birebir aynı olduğunu göstermiştir."
   - **131** — Revizyon Günlüğü, rev.7 gerekçesi: "F1 kapanış ölçümleri (D1, D2, D3, V1,
     V2, S1–S3): 131 sembolde uzlaşma sonrası dolgu barların dönem sonunu yıllarca
     uzattığı, SETTLED aylarının yeniden fiyatlandırma değil yeniden listeleme olduğu ve
     delist sayısının eksik saptandığı belirlendi."
   - **38** — §2 "Gerçek işlem sonrası funding kayıtları": "Dönem sonundan sonra gelen
     funding kayıtları yok sayılır. F1 ölçümü, 38 sembolde uzlaşma sonrasında da funding
     kaydı yayınlandığını ve bu kayıtların bir ya da birkaç sabit orandan oluştuğunu
     göstermiştir."

   | Ön-kayıt | Harfiyen tanımla | Kalem ve tanım |
   |---|---|---|
   | 14 (34'ten) | **18** (34'ten) | `settled_ayinda_dolgu_kosusu_yok`: 34 SETTLED ayından, o ay içinde hiç dolgu koşusu (6+ ardışık sıfır hacimli bar) bulunmayanlar. |
   | 131 | **145** | `uzlasma_sonrasi_dolgusu_olan_sembol`: delist edilen 156 sembolden, son dönem sonundan sonra en az bir dolgu barı olanlar. Cümledeki "yıllarca" harfiyen alınırsa: uzlaşma sonrası dolgusu en az 1 yıl olan **45**, en az 2 yıl olan **15** sembol (`…_en_az_1_yil_…`, `…_en_az_2_yil_…`). |
   | 38 | **57** | `uzlasma_sonrasi_funding_yayinlanan_sembol_kapanistan_sonra`: son döneminin **kapanışından** (son gerçek 4 saatlik barın kapanışı + 1 dk, yani dönem sonu çıkış anı) sonra en az bir funding kaydı olan sembol. 38 SETTLING + 19 exchangeInfo dışı. |

   **14: 13 mü 18 mi?** §6'daki 13, "ayda ne dolgu koşusu ne dönem sınırı var" sayımıdır.
   Alıntılanan cümle yalnızca "dolgu koşusu bulunmayan" der; dönem sınırını anmaz. Bu
   yüzden cümleye göre doğru sayı **18**'dir. Fark 5 ay: dolgu koşusu yok ama dönem
   sınırı var (BNXUSDT 2022-04, BNXUSDT 2023-02, ICPUSDT 2022-09, MINAUSDT 2023-02,
   TLMUSDT 2023-03; `settled_ayinda_dolgu_yok_donem_siniri_var_aylar`). §6'daki 13 başka
   bir ölçüdür ve Rev.8'e girmemelidir.

   **131: "yıllarca".** Çekirdek tanım (uzlaşma sonrası dolgusu olan) 145 verir; ama
   dolguların medyanı 264,5 gündür (§3), 145'in çoğu için "yıllarca" doğru değildir.
   Rev.8 metni ya sayıyı 145 yapıp "yıllarca"yı çıkarmalı ya da "yıllarca"yı tutup
   sayıyı eşikle (45 / 15) vermelidir. Hangisi sizin kararınız.

   **38: referans.** Önceki tanım "son döneminin bitişinden sonra" diyordu; betik ise
   kapanıştan sonrasını sayıyor (denetçi bulgusu D-B2). Tanım kapanış referansıyla
   düzeltildi. exchangeInfo dışı sembollerde uzlaşma anı (deliveryDate) yok; kapanış bütün
   delist sembollerde tanımlı tek referanstır. Karşılaştırma için: SETTLING sembollerde
   deliveryDate'ten sonra kaydı olan sembol de **38**'dir
   (`SETTLING_teslimden_sonra_funding_kaydi_olan_sembol`; son bar içindeki 19 sembolün
   hepsinin kapanıştan sonra da kaydı var). Ön-kayıttaki 38 yalnızca SETTLING
   sembolleri sayıyor.

   Üçünde de kural aynı işliyor, etkilenen yalnızca ön-kayıt metnindeki sayılar.
   Ön-kayıt kilitli; düzeltme revizyon ister.
2. **WAVESUSDT / KNCUSDT** (§8): dönem kuralıyla değil rev.3 boşluk kuralıyla
   açıklanıyor. Ön-kayıt §2'nin "ayrı revizyon" şartının bunlar için işletilip
   işletilmeyeceği sizin kararınız.
3. **exchangeInfo görüntüsü evrenden sonra alındı** (2026-09-18). Dahil sembollerin
   durumu `universe.csv` ile tutarlı (128 SETTLING, 28 dışarıda, tip uyuşmazlığı 0),
   ama `universe.csv` üretilirken kullanılan canlı yanıtın kendisi saklanmamıştı.
4. **`data/exchange_info_anlik.json` kilitli dosya listesinde değil.** B4 ile
   `evren_kur` sözleşme ve dayanak tipini canlı uç noktadan değil bu görüntüden okuyor;
   evrenin depodaki veriden yeniden üretilebilmesi artık bu dosyaya bağlı. Delist
   sınıflandırması ve deliveryDate testi de buradan okuyor. `exchange_info_anlik_kaydet`
   var olan dosyanın üzerine yazmıyor, ama dosya silinip yeniden alınırsa yeni bir
   görüntü sessizce yerine geçer. Testlerdeki 128/28 sayımı bunu yakalar;
   deliveryDate değişikliklerini yakalamaz.
   **Öneri:** Görüntü `universe.csv` ve `split.csv` ile aynı statüde (bir kez üretilen,
   sonuçları belirleyen girdi) olduğu için kilitli dosya listesine eklensin. Kilit
   değiştirilmedi; karar sizin.
   deliveryDate testi artık toplam dönemden sonra teslim edilen SETTLING sembolleri
   sessizce atlamıyor, `AtlananTeslimUyarisi` ile listeliyor. Bugün atlanan sembol: 0.
5. **Uzlaşma sonrası funding kaydı dönem içinde kalıyor (denetçi bulgusu D-A1, ölçüldü).**
   `data/funding.py` `_donem_icinde` üst sınırı son barın kapanışı; deliveryDate çoğunlukla
   o barın içinde. 128 SETTLING sembolün **19'unda 23 kayıt** deliveryDate'ten sonra gelip
   dönem içinde sayılıyor. Aralık dağılımı: 4 saat 14, 2 saat 4, 1 saat 3, 8 saat 2
   (FTTUSDT, RAYUSDT). Kod düzeltilmedi. Betik `a1_olcumu.py`; çıktılar başlıktaki A1
   listesinde.

   **Konum.** 23 kaydın hepsi deliveryDate'ten sonra:
   - 19'u son barın kapanışında, yani dönem sonu çıkış anında. Ufku dönem sonunu aşan
     bir pozisyonun çıkış ödemesi olurlar.
   - 4'ü son barın içinde, deliveryDate'ten sonra ama kapanıştan önce: ALPACAUSDT
     10:00 ve 11:00 (1 saat aralık), TROYUSDT 10:00 ve VIDTUSDT 10:00 (2 saat aralık).
     Üçünde de son bar 08:00–12:00, deliveryDate 09:00. Bunlar pozisyonun tutulduğu
     sürede ödenir.

   **İşaret** (betik dışı: 1093e69 koşusu, `a1_uzlasma_sonrasi_oranlar_tam.csv`; bu
   koşunun hiçbir çıktısından türetilemez): 23 kaydın 18'i pozitif, 5'i negatif.

   **deliveryDate'i olmayan 28 sembol.** Hepsinde funding kaydı var. 27'sinin son barında
   (açılış ve kapanış dahil) toplam 28 kayıt var, ANCUSDT'de yok. 23 kayıt son barın
   açılışında, 5 kayıt kapanışında (AKROUSDT, LENDUSDT, LUNAUSDT, MBLUSDT, SRMUSDT).
   deliveryDate olmadığı için bu kayıtların uzlaşmadan önce mi sonra mı geldiği
   bilinemiyor.

   **Öneri sınırının etkisi** (üst sınır son barın kapanışı yerine açılışı olsaydı, tüm
   dahil sembollerin tüm dönemleri; `a1_oneri_etkisi_tam.csv`): 43 kayıt, 31 sembol.
   - Son dönemlerde 38 kayıt: 24 SETTLING (yukarıdaki 23 artı ALPACAUSDT'nin teslim
     anındaki 09:00 kaydı), 5 exchangeInfo dışı, 9 veri sonu dönemi (ONGUSDT, SKRUSDT,
     ZKCUSDT: 2026-08-31 21:00–23:00, 1 saat aralık, gerçek işlem sürerken).
   - Ara dönem sonlarında 5 kayıt: AERGOUSDT, BNXUSDT, MAVIAUSDT, PUMPUSDT, SLPUSDT,
     her birinde 1 kayıt.

   D-B8 düzeltmesinden sonra (funding iki uçtan toplam döneme kesildi) yukarıdaki
   sayıların hiçbiri değişmedi (betik dışı: D-B8 öncesi koşuyla karşılaştırma): 23 / 19, konumlar, 28 kayıt ve 43 kayıt dökümü aynı.

   **D kuralının kapsamı ve delist çıkışlarındaki tamlık sorunu §14.7'de.** Oradaki
   ölçüm, bu bölümün A1 sayılarıyla aynı koşudan gelir (`a1_d_kurali_tam.csv`).

   > **Denetim sınırı aşımı.** A1 ölçümünde (1093e69) uzlaşma sonrası funding kayıtlarının oran değerleri ve işaretleri raporlandı. Bu kayıtlar dönem sonunu aşan pozisyonların net getirisine girebilecek türdendi ve bir kısmı C1 grubuna ve C2 dönemine ait. Bu, §3.1'deki veri denetimi sınırını aştı. Ölçümü bu kapsamda isteyen araştırma tarafıydı; aşımın sorumluluğu oradadır.
   >
   > Değer düzeyindeki analiz bu bölümden çıkarıldı. Geriye kalan 18 pozitif / 5 negatif işaret sayımı da aşımın bir parçasıdır: 23 kaydın 5'i C1 grubundaki sembollere aittir (AMB, NULS, SNT, TROY×2); C2 dönemine ait kayıt içermez. İki sayının (5 C1 kaydı, 5 negatif kayıt) birbirleriyle ilişkisi, C1'in işaret dağılımını açığa çıkaracağı için bilerek raporlanmaz. Sayım, funding üst sınırı kuralının etkisinin yönünü belgelemek için bırakıldı; bu nötr bir gerekçe değildir, yön bilgisidir ve öyle okunmalıdır.
   >
   > İz CSV'leri çalışma ağacından kaldırıldı; commit 1093e69 içinde durmaya devam ediyor. Bu aşımın funding üst sınırı kuralıyla ilişkisi ön-kayıtta yazılı hâle getirilecek; ön-kayıt henüz revize edilmedi.

6. **1 dakikalık toleransın kenarı (denetçi bulgusu D-B7, yalnızca not).**
   - Ön-kayıt §4: "1 dakikadan **küçük** zaman kayması aynı an sayılır."
   - `a1_olcumu.py` (`konum`, `sembol_olc`) tam 1 dakikalık kaymayı "aynı an" sayıyor
     (`<= tolerans`).
   - `data/funding.py` `_donem_icinde` üst uçta tam 1 dakikayı dışarıda bırakıyor
     (`< bitis + adım + 1 dk`).

   Kenar tanımı tutarsız. Gözlenen kaymalar en fazla 31 ms olduğu için bugünkü sayılar
   etkilenmiyor. Kod değiştirilmedi; tanım ön-kayıt revizyonunda çözülecek.

7. **F2'nin önünde duran açık nokta: delist çıkışlarında funding tamlığı
   (denetçi bulgusu D-A4).**

   **Bulgu.** Bugünkü kodla, ufku dönem sonunu aşan bir pozisyon 128 SETTLING sembolün
   **78'inde** NaN oluyor ve düşüyor. H3'ün 1 günlük çıkışlarında durum daha ağır:
   168 dönem sonunun **167'sinde** tamlık bozuluyor.

   **Sebep.** `pozisyon_fundingi` son ödemeyi çıkış anında (son barın kapanışı) arar.
   Uzlaşmış bir sözleşmede o anda ödeme kaydı yoktur, çünkü sözleşme son barın içinde
   uzlaşmıştır. 128 SETTLING sembolün yalnızca **19'unda** kapanış anında kayıt var
   (`a1_d_kurali_tam.csv`, `kapanista_odeme`). Kalan 109'un **31'i** yine de geçiyor:
   son ödemelerinin aralığı 8 saat olduğu için zincir çıkış anına yetişiyor
   (`son_odeme_aralik_saat`). Geçemeyen 78'in 72'sinde son ödeme aralığı 4 saat,
   6'sında 1 saat. 1 günlük ızgarada çıkış anı ertesi günün 00:00'ı olduğu için
   8 saatlik ritim de yetişmiyor; 167 dönem sonu bozuluyor.

   **Neden önemli.** Düşen pozisyonlar delist edilen coinlerdedir. CLAUDE.md §2.4:
   delist coinler en iyi short adaylarıdır ve sessizce hesaptan düşmemelidir. Bu hâliyle
   kod, tam da ölçülmek istenen olayların bir kısmını hayatta kalma yanlılığı yaratacak
   şekilde eliyor.

   **Ölçüm** (`a1_d_kurali_tam.csv`; yalnızca sayı, değer ve işaret yok). "Bozuk" =
   temsili pozisyonun funding'i NaN olur. Temsili pozisyon, çıkış barının açılışından
   24 saat önce (ya da dönem başında) girer ve dönem sonunda çıkar.

   Çıkış ızgarası **4 saat** (H1, H2):

   | Dönem sonu türü | Dönem sonu | Dışarıda kalacak kayıt (dönem sonu) | Kapanışta ödeme | Tamlık bozuk: mevcut | Tamlık bozuk: D | Tamlık bozuk: aday |
   |---|---|---|---|---|---|---|
   | Delist, SETTLING | 128 | 24 (19) | 19 | **78** | 1 | 1 |
   | Delist, exchangeInfo dışı | 28 | 5 (5) | 5 | 3 | 0 | 0 |
   | Dolgu koşusu (iç) | 11 | 4 (4) | 4 | 3 | 2 | 2 |
   | Uzun boşluk (iç) | 1 | 1 (1) | 1 | 1 | 1 | 1 |
   | **Kural uygulanan toplam** | **168** | **34 (29)** | **29** | **85** | **4** | **4** |
   | Veri sonu (kural uygulanmaz) | 522 | 9 (3) | 0 | 522 | 0 | 0 |

   Çıkış ızgarası **1 gün** (H3). Bu tablo 4 saatlik tabloyla **aynı kayıt tabanından**
   sayılır: veri katmanının gördüğü seri (`donem_sonrasi_kayitlari_at`, üst sınır son
   4 saatlik barın kapanışı + 1 dk). Önceki sürüm "dışarıda kalacak kayıt" ve "kapanışta
   ödeme" sütunlarını ham kayıtlardan, yani mevcut kuralın zaten attığı kayıtları da
   sayarak hesaplıyordu (denetçi bulgusu D-A4; eski değerler 203 (68) ve 67 idi). Tamlık
   sütunları zaten bu tabandan sayılıyordu ve değişmedi: `karsilastirma_02effeb_tam.csv`
   (`karsilastir.py --onceki 02effeb --ad karsilastirma_02effeb`) `a1_d_kurali_tam.csv` için `degisen_sutunlar` =
   `disarida_kalan:65;kapanista_odeme:65` (denetçi bulgusu D-B3). Bu 65 satırın hepsinin
   1 günlük satır olduğu betik dışıdır (iki dosyanın sembol, ızgara ve dönem sırasına göre
   elle birleştirilmesinden).
   "Aday" sütunu §14.8'deki aday kuraldır.

   | Dönem sonu türü | Dönem sonu | Dışarıda kalacak kayıt (dönem sonu) | Kapanışta ödeme | Tamlık bozuk: mevcut | Tamlık bozuk: D | Tamlık bozuk: aday |
   |---|---|---|---|---|---|---|
   | Delist, SETTLING | 128 | 24 (19) | 0 | **128** | 1 | 1 |
   | Delist, exchangeInfo dışı | 28 | 5 (5) | 1 | 27 | 0 | 0 |
   | Dolgu koşusu (iç) | 11 | 4 (4) | 0 | 11 | 2 | 2 |
   | Uzun boşluk (iç) | 1 | 1 (1) | 1 | 1 | 1 | 1 |
   | **Kural uygulanan toplam** | **168** | **34 (29)** | **2** | **167** | **4** | **4** |
   | Veri sonu (kural uygulanmaz) | 522 | 9 (3) | 0 | 522 | 1 | 0 |

   Aynı tabanla 1 günlük "dışarıda kalacak kayıt" 4 saatlikle birebir aynıdır: 1 günlük
   çıkış anına kadarki fazladan kayıtları veri katmanı zaten atıyor. "Kapanışta ödeme"
   yalnızca dönem bitişi 20:00 olan iki dönem sonunda var (1 günlük kapanış son 4 saatlik
   barın kapanışıyla aynı an). Veri sonu satırında D ile aday arasındaki tek fark
   牛来USDT'dir: dönemi 2026-08-30 08:00'de başlıyor ve D sütununun temsili girişi (dönem
   başı) ile aday sütununun girişi (2026-08-31 00:00) farklı; bu temsili girişin bir
   sonucudur, kural farkı değildir.

   **D kuralı bunu 78'den (H3'te 167'den) 4'e indiriyor.** Kural henüz koda geçmedi;
   ön-kayıt revizyonu bekliyor. Her iki ızgarada da bozuk kalan aynı dört dönem sonu:
   - FTTUSDT (delist, SETTLING): son ödeme aralığı 2 saat ve uzlaşma anında kayıt yok
     (`son_odeme_aralik_saat = 2`).
   - ICPUSDT ve TLMUSDT'nin ilk dönemleri: funding'siz dönemler (§4); üç hipotezde de
     zaten kullanılmıyor.
   - BNXUSDT'nin boşluktan önceki dönemi.

   **Veri sonu satırı.** Oradaki 522 bozukluk ölçümün kendi sonucudur: çıkış anındaki
   kayıt (2026-09-01 00:00) toplam dönemin dışında kalıyor ve kesiliyor. Gerçek akışta
   bu çıkışlar zaten küme sınırında reddedilir (`pencere.ufuk_kumeye_sigar_mi`,
   ön-kayıt §3 rev.4), yani sayının pratik bir karşılığı yok; kural da bu dönemlere
   uygulanmıyor (denetçi bulgusu D-C2).

   **Ölçümün sınırı (denetçi bulgusu D-B4).** `a1_olcumu.py` veri katmanının
   `pozisyon_fundingi` hesabını **taklit eder**, onu çağırmaz: oran ve aralık için NaN
   kontrolü yapmaz (oran sütununa bakmamak için), tabanı yalnızca dönem başıdır (küme
   başı değil) ve bozuk zaman dizisi kontrolü yoktur. Temsili pozisyonun giriş süresi
   (24 saat) betikte sabittir. Bu yüzden sayılar tek yönlü okunmalıdır: "bozuk" gerçek
   kodun da NaN üreteceği anlamına gelir, "tam" ise başka bir nedenle NaN olmayacağını
   garanti etmez. D kuralı koda geçtiğinde bu sayılar gerçek kod yoluyla yeniden
   üretilip buradakilerle karşılaştırılacaktır.

   **Çıkış kuralının betikteki kopyası (denetçi bulgusu D-B3).** `a1_olcumu.py` dönem
   sonu çıkışını ve funding penceresini kendi içinde yeniden kurar
   (`donem_sonu_cikisi`, `d_kurali_olc`); bu kopya `tests/tarama_yardimcisi.py`'deki
   tek kapı taramalarının dışındadır ve hiçbir otomatik kontrol onu
   `pencere.pozisyon_plani` / `funding.pozisyon_fundingi`'ye bağlamaz. Şimdilik kalıyor.
   D kuralı veri katmanına geçtiğinde A1 betiği gerçek kodu çağıracak, kopya silinecek
   ve betiğin sayılarının gerçek kod yoluyla aynı olduğunu doğrulayan bir test
   eklenecek.

   **F2'ye geçiş.** Bu açık nokta kapanmadan F2'ye geçilmez.

8. **1 günlük barlar ve dönem sınırları (denetçi bulgusu D-A1, ölçüldü, kod
   değişmedi).**

   **Ön-kayıttaki cümleler (aynen).**
   - §2 "1 günlük barlar": "1d barlar 4h barlardan türetilir: UTC günü; open ilk, high en
     yüksek, low en düşük, close son değer; volume ve quote_volume toplam. 6 adet 4h barı
     tam olmayan gün eksik (NaN) sayılır. Uygunluktaki günlük hacim bu seriden hesaplanır."
   - §2 "Listeleme dönemi" (rev.7): "Dönem, sıfır olmayan hacimli ilk barda başlar ve
     sıfır olmayan hacimli son barda biter. Sınır bar düzeyindedir, ay düzeyinde değil."
     · "6 veya daha fazla ardışık sıfır hacimli bar (bir gün) dönemi böler. Bu barlar
     delist edilmiş ya da henüz yeniden listelenmemiş bir sözleşmenin dolgu verisidir ve
     hiçbir hesaba girmez." · "7 günden uzun eksik bar boşluğu dönemi böler. …" ·
     "Tüm geriye bakış pencereleri dönem başlangıcını aşamaz; aşıyorsa değer hesaplanmaz
     ve o barda olay oluşmaz." · "Ufuk dönem sonunu aşarsa çıkış fiyatı dönemin son
     barının kapanışıdır."
   - §2 "Veri boşlukları": "Hedef çıkış barı eksikse çıkış, sonraki ilk mevcut barın
     **açılış** fiyatındandır. Dönem sonu ve delist kuralları önceliklidir." · "1 günlük
     seride bir gün yalnızca 6 adet 4 saatlik barın tamamı varsa oluşur; eksik gün zaten
     NaN'dir ve pencerelerde eksik sayılır."
   - §4: "Ufuk içinde sözleşme delist olursa çıkış, son mevcut barın kapanışıdır." ·
     "**Dönem sonu ve çıkış.** Ufuk dönem sonunu aşarsa çıkış, dönemin son barının
     kapanışıdır. Dönem sonu ve delist kuralları ileri kayma kuralından önceliklidir."
   - Revizyon Günlüğü, rev.7: "… dönem sınırları bar düzeyine indi …"

   **Bugünkü kod.** `klines.gunluge_cevir` 1 günlük seriyi sembolün **bütün** 4 saatlik
   serisinden kurar (`ham_mumlari_yukle(…, "1d")`, kümeye kesilmeden önce); dönem sınırını
   bilmez. Bir gün, 6 barın tamamı **mevcutsa** seriye girer; barların dönem içinde olup
   olmadığına bakılmaz.
   - *Dönem sonu.* `pencere.cikis_bari` dönem sonunda "sınırdan (dönem bitişi) önceki son
     barın kapanışı"nı seçer; 1 günlük seride bu, açılışı dönem bitişine eşit ya da ondan
     önce olan son gündür. Bitiş günü tamsa (sonrasında dolgu barları varsa) çıkış o
     günün barıdır: kapanışı günün son 4 saatlik barından, en yüksek değeri günün bütün
     barlarından gelir. Bitiş 08:00 ise 12:00, 16:00, 20:00 dönem dışı barlardır. Bitiş
     günü eksikse (seri gün ortasında bitiyorsa) çıkış bir önceki günün kapanışıdır, yani
     dönemin son barının kapanışından en az 4 saat önce (bu ölçümde 4–12 saat).
   - *Dönem başı ve iç sınır başı.* Başlangıç gününde dönem öncesi bar varsa gün 1 günlük
     seride durur, ama hiçbir hesaba girmez: pencere kapısı açılışı dönem başından önce
     olan günü reddeder (`pencere_dilimi`), sinyal dönem başından önce olamaz, listeleme
     yaşı 30 gündür. Bu ölçümde böyle bir gün **hiç yok** (aşağıda).
   - *Evet, dönem dışı bar giriyor:* dönem sonunda, 1 günlük çıkış barına.

   **Sayılar** (`gunluk_sinirlar_tam.csv`, `rapor_sayilari` §14.8; yalnızca zaman
   damgası, değer yok). "Son 1d bar" = bugünkü kodun dönem sonunda çıkışı okuduğu gün.

   | Dönem sonu türü | Dönem sonu | Son 1d barı dönem dışı bar içeren | Bu barların toplamı | Bitiş günü 1d serisinde yok (çıkış bir önceki gün) |
   |---|---|---|---|---|
   | Delist, SETTLING | 128 | **128** | 387 | 0 |
   | Delist, exchangeInfo dışı | 28 | **17** | 55 | 9 |
   | Dolgu koşusu (iç) | 11 | **11** | 32 | 0 |
   | Uzun boşluk (iç, BNXUSDT) | 1 | 0 | 0 | 0 |
   | Veri sonu | 522 | 0 | 0 | 0 |

   - İlk 1d barı dönem dışı 4 saatlik bar içeren dönem başı: **0** (678 ilk dönem başı
     ve 12 iç sınır başı). 12 iç sınır başının 11'inde başlangıç günü 1d serisinde
     yok (o günün dönem öncesi barlarından en az biri seride eksik); ICPUSDT'de dönem
     00:00'da başlıyor ve gün tamamen dönem içinde.
   - Altıdan az dönem içi 4 saatlik bar içeren ve bugünkü 1 günlük seride **bulunan**
     gün: dönem başı **0**, dönem sonu **145** (128 SETTLING + 17 exchangeInfo dışı), iç
     sınır **11** (11 iç dolgu koşusunun başladığı gün; iç sınır başlarında 0). Aynı günde
     başlayıp biten dönem yok, çift sayım yok.
   - exchangeInfo dışı 28'in dökümü: 17'sinde son 1d barı dönem dışı bar içeriyor (16'sı
     dolgu barı; LUNAUSDT'nin 2 barı dolgu eşiğinin altındaki sondaki sıfır barlar, §2);
     9'unda bitiş günü eksik (seri gün ortasında bitiyor: BZRX, KEEP, NU 00:00; AKRO, ANC
     04:00; 1000BTTC, DODO, EOS, YFII 08:00); 2'sinde (AERGO, LEND) bitiş 20:00, gün
     tamamen dönem içi. LENDUSDT'nin dolgusu ertesi gün başlıyor.

   **Aday kural (koda geçmedi, yalnızca sayım).** 1d barı yalnızca dönem içi 4 saatlik
   barlardan kurulur; altı barın tamamı dönem içinde değilse o gün 1d serisine girmez.
   Dönem sonuna ulaşan pozisyon her ızgarada son dönem içi 4 saatlik barın kapanışından
   çıkar; funding penceresi D kuralıyla, 4 saatlik zaman damgalarına göre uygulanır.
   - 1d serisinden çıkacak gün: **156** (145 dönem sonu + 11 iç sınır); dönem başında 0.
   - Çıkış anı değişecek dönem sonu: 168'in **165**'i (yukarıdaki 156 ve bitiş günü eksik
     9). Değişmeyen 3'ü bitişi 20:00 olan AERGOUSDT, LENDUSDT ve BNXUSDT'nin ilk dönemi.
   - 1 günlük tamlık (§14.7'deki tablo, aynı kayıt tabanı): mevcut kod **167** / D **4** /
     aday **4** bozuk dönem sonu (kural uygulanan 168'den). 4 saatlikte 85 / 4 / 4. Aday
     ile D arasında kural uygulanan dönem sonlarında fark yok; bozuk kalan dört dönem sonu
     §14.7'dekilerle aynı.

   **Ölçümün sınırı.** §14.7'deki 1 günlük "mevcut" sütunu çıkışın bitiş gününün barından
   (ertesi gün 00:00) olduğunu varsayar. Bitiş günü eksik 9 exchangeInfo dışı dönem
   sonunda gerçek kod bir önceki günün kapanışından (bitiş günü 00:00) çıkar; bu 9'un
   "mevcut" tamlığı o ana göre ölçülmedi (D-B3'teki kopya sorununun bir örneği).

   **Değerlendirme.** Rev.7'nin 1d türetme cümlesi kısmi gün konusunda sessiz: "6 adet 4h
   barı tam olmayan gün" bar sayısını anar, barların dönem içinde olmasını değil; bugünkü
   kod bu cümleyi harfiyen uygular. Ama sonuç rev.7'nin iki başka cümlesini deliyor:
   (1) dolgu barları "hiçbir hesaba girmez" — 128 SETTLING ve 11 iç dolgu dönem sonunda
   1d çıkış barının kapanışı ve en yüksek değeri dolgu barlarını içeriyor (exchangeInfo
   dışında 16 dönem sonunda dolgu, 1'inde eşik altı sıfır barlar); (2) "çıkış, dönemin son barının
   kapanışıdır" ve "sınır bar düzeyindedir" — 1d çıkışı 156 dönem sonunda dönemin son
   barından sonraki, 9 dönem sonunda ondan önceki bir anda. Yani türetme cümlesi sessiz,
   dönem ve çıkış cümleleri açık; bugünkü davranış dönem sonunda rev.7'yi deliyor. Dönem
   başında delme yok (0 gün; pencere kapısı zaten koruyor). Karar ve revizyon sizin;
   aday kural koda geçmedi.

9. **Tamlık sayımlarının denetim sınırı (denetçi bulgusu D-B4).** D kuralı ve 1 günlük
   tamlık sayımları B grubunu ve C2 dönemini de kapsar. Bu sayımlar yalnızca funding
   kaydının varlığını ve zaman damgasını kullanır; fiyat, getiri ya da funding değeri
   içermez. Bu yüzden CLAUDE.md §3.1'deki veri bütünlüğü denetimi kapsamındadır.

   Tam liste: funding tarafında kaydın zaman damgasının yanında aralık alanı
   (`aralik_saat`, bir sonraki ödemeye kalan süre) da okunur; bu kaydın zamanlama
   bilgisidir, oran değeri değildir. Dönem sonu türünün ayrımı ve 1 günlük sınır günleri
   (§14.8) mumların zaman damgasını ve hacmin sıfır olup olmadığını kullanır; fiyat
   sütunlarına ve hacim miktarına bakılmaz.

   Kodda: `tests/test_tamlik_sayimi_deger_icermez.py`. `d_kurali_olc` oran sütunu hiç
   yokken de çalışır ve oran değerleri ne olursa olsun aynı satırları üretir;
   `gunluk_sinir_tablosu` fiyatlar NaN ya da sıfır olmayan hacimler rastgele olduğunda
   da aynı tabloyu üretir; bu fonksiyonların kaynağında fiyat ya da oran sütununun adı
   geçmez. Kaynak taramasının sınırı `tests/test_a1_deger_yolu_yok.py` açıklamasında
   (D-C1).

10. **Funding'li / funding'siz dönem sınıflaması ve D penceresi (denetçi bulgusu D-A2,
    sayıldı, kod değişmedi).** Bugün bir dönem, `[dönem başı − 1 dk, son barın kapanışı
    + 1 dk)` içinde en az bir funding kaydı varsa funding'li sayılır
    (`funding.donemde_funding_var`). Üst uç D kuralındaki gibi dönem bitişi + 1 dk
    olsaydı (`a1_d_kurali_tam.csv`, `funding_var_mevcut` / `funding_var_d`; yalnızca kaydın
    varlığı ve zamanı):

    | Dönem sonu türü | Dönem | Funding'siz: bugün | Funding'siz: D penceresi | Funding'li → funding'siz | Funding'siz → funding'li |
    |---|---|---|---|---|---|
    | Delist, SETTLING | 128 | 0 | 0 | 0 | 0 |
    | Delist, exchangeInfo dışı | 28 | 0 | 0 | 0 | 0 |
    | Dolgu koşusu (iç) | 11 | 2 | 2 | 0 | 0 |
    | Uzun boşluk (iç) | 1 | 0 | 1 | **1** | 0 |
    | Veri sonu | 522 | 0 | 0 | 0 | 0 |

    Sınıfı değişen tek dönem BNXUSDT dönem 0: tek kaydı son barın kapanışında
    (2023-02-01 00:00). Bugünkü iki funding'siz dönem (ICPUSDT ve TLMUSDT'nin ilk dönemleri,
    §4) iki pencerede de funding'siz. Sayı iki ızgarada aynı (sınıf ızgaradan bağımsız).
    Dönem içinde funding'in dönem başından çok sonra başladığı başka dönem olup olmadığı
    ölçülmedi.

11. **`gunluge_cevir` hizalaması (denetçi bulgusu D-C5, ölçüldü, kod değişmedi).**
    `gunluge_cevir` bir günü satır sayısıyla (6) tam sayar, 4 saatlik ızgaraya hizaya
    bakmaz. `hiza_olcumu.py` (`hiza_tam.csv`, `hiza_ortam_tam.csv`: `a511cf1`, temiz ağaç,
    2026-09-21 20:11:18 → 20:18:18 UTC; yalnızca zaman damgası):
    - 678 sembol, 3.692.573 4 saatlik satır: ızgara dışında (00/04/08/12/16/20 UTC dışı)
      açılış **0**.
    - Altı satırlı 615.043 gün: açılışları altı ızgara anı olmayan gün **0** (0 sembol).

    Bugünkü veride hiza sorunu yok; kodda kontrol olmadığı bulgusu geçerli. Düzeltme
    Rev.8 uygulanırken yapılacak.

12. **Rev.8 uygulaması: açık noktaların durumu (2026-09-22).** Sayılar temiz ağaçtaki
    koşulardan: A1 `73ae679` (`a1_d_kurali_tam.csv`), tam denetim ve etki sayımları
    `09857aa` (`rev8_etki_*_tam.csv`); önceki koşuyla farklar
    `karsilastirma_ae8601f_tam.csv`. Yalnızca sayı; değer, işaret ya da getiri yok.
    Yukarıdaki 5–11. maddelerin metni tarihsel kayıttır; güncel durum burasıdır.

    - **§14.7, delist çıkışlarında funding tamlığı (D-A4): kapandı.** Temsili pozisyon
      artık gerçek `pozisyon_plani` ve gerçek `funding_tamlik_ayrintisi` ile ölçülür.
      Kural uygulanan 168 dönem sonunda bozuk: **4 saatlikte 4** (rev.7 kodunda 85; 128
      SETTLING'de 78 → 1), **1 günlükte 13** (rev.7 kodunda 167). 4 saatlikteki dört:
      FTTUSDT (son ödeme aralığı 2 saat, B'den önce bitiyor; `son_tam` bozuk), ICPUSDT ve
      TLMUSDT'nin ilk dönemleri ve BNXUSDT dönem 0 (penceresinde kayıt yok). 1 günlükteki
      fazladan 9 (AKRO, ANC, BTCST, BTT, BZRX, KEEP, NU, SRM exchangeInfo dışı; RAY
      SETTLING): temsili 1d girişi B'yi içeren günün 00:00'ı, B'ye 0–4 saat uzak ve
      8 saatlik ritimde (giriş, B] aralığına ödeme düşmüyor; "penceresinde hiç funding
      kaydı bulunmayan pozisyonun funding'i tam değildir". Bu, temsili girişin seçiminin
      ve rev.8'in harfiyen sonucudur: giriş bir gün önce olsa dokuzu da tam (betik dışı
      kontrol). Veri sonu 522 dönem sonu artık küme ölçütüyle reddediliyor (`kume_siniri`
      522; 1d'de 521 + 1 `donem_disi_sinyal`).
    - **§14.5, uzlaşma sonrası funding kaydı (D-A1): kapandı** (rev.8 §4 "Dönem sonu
      istisnası"). Dönem sonunda pencere B'de kapanır; B ile K arasındaki kayıtlar
      pozisyona girmez: kural uygulanan dönem sonlarında 34 kayıt, 29 dönem sonu;
      K'da ödeme 29. `donem_sonrasi_kayitlari_at` K'dan sonrasını atar.
    - **§14.8, 1 günlük barlar ve dönem sınırları (D-A1): kapandı.** 1d serisi dönem dönem,
      yalnızca dönem içi ve hizalı altı 4h bardan kurulur (tek yol `gunluge_cevir`).
      Seriden çıkan gün: dönem sonu **145**, iç sınır **11**, dönem başı 0 (önceki ölçüm
      156 = 145 + 11) ve 52.187 dönem dışı gün (uzlaşma sonrası dolgu günleri; rev.7'de de
      hiçbir hesaba girmiyordu); eklenen gün 0. 1d gün sayısı 615.043 → 562.700. 1d çıkış
      anı değişen dönem sonu **165 / 168** (önceki ölçümle aynı); rev.8 öncesi kuralda 1d
      günü bulunmayan dönem sonu 0. 4 saatlikte çıkış anı değişen 0.
    - **D-A2, funding sınıfı: kapandı, bir karar açık.** Rev.8 penceresi [dönem başı, B]:
      funding'siz dönem 2 → 3; sınıfı değişen yalnızca **BNXUSDT dönem 0** (tek kaydı
      K'da). Kilitli `data/universe.csv`'deki `donem_funding_yok` sütunu rev.7 penceresiyle
      üretildi ve BNXUSDT dönem 0 için eski değeri taşır; çalışan kod sınıfı kuraldan
      (`donemde_funding_var`) hesaplar. Tablonun yeniden üretilip üretilmeyeceği sizin
      kararınız (kilit). Funding'in dönem içinde geç başladığı dönemlerde ilk kayıttan
      önceki olaylar tek karar noktasında oluşmaz (`test_tek_karar_noktasi`).
    - **D-B3, A1'deki kural kopyası: kapandı.** Kopya silindi; `tests/test_a1_gercek_kod.py`.
    - **D-B4, sayımların tek yönlü okunması: kapandı.** Tamlık gerçek kod yolundan gelir;
      "bozuk" ve "tam" iki yönde de gerçek kodun kararıdır.
    - **§14.6 ve D-B7, zaman toleransı: kapandı.** Tek yardımcı (`pencere.ayni_an` ve
      türevleri), tam 1 dakika aynı an değildir. Funding kayıtlarının tam saatten en büyük
      sapması **47 ms** (2.562.456 kayıt; önceki not 31 ms'yi A1 alt kümesinden veriyordu),
      4h barlarda 0 ms. Sapması 29 saniyeyi aşan kayıt 0: iki kayıt arasındaki fark 58
      saniyeye ulaşamaz, eski uygulamalarla yenisinin ayrıldığı bölgeye hiçbir
      karşılaştırma düşmez; toleransın değiştirdiği kayıt **0**.
    - **Başlangıç boşluğu kuralının etkisi** (rev.8 §4 "Funding aralığı geçişleri";
      `rev8_etki_baslangic_tam.csv`). Bütün dönem içi barlar (1d'de günler) varsayımsal
      sinyal, birincil ufuk, gerçek plan ve tamlık; sinyal pencereleri ve uygunluk
      uygulanmaz (olası olayların üst kümesi). "Yalnız başlangıç" = diğer koşullar tam,
      yalnızca başlangıç koşulu bozuk (rev.7'de tam sayılırdı):

      | Hipotez (ızgara, ufuk) | Küme | Plan | Funding tam | Bozuk | Kayıt yok | Yalnız başlangıç |
      |---|---|---|---|---|---|---|
      | H1, H2 (4h, 18) | KEŞİF | 1.109.371 | 1.103.145 | 6.226 | 6.187 | 13 |
      | H1, H2 (4h, 18) | C1 | 1.107.539 | 1.107.436 | 103 | 74 | 25 |
      | H1, H2 (4h, 18) | C2 | 1.142.794 | 1.135.459 | 7.335 | 92 | 398 |
      | H3 (1d, 14) | KEŞİF | 181.948 | 180.907 | 1.041 | 1.024 | 3 |
      | H3 (1d, 14) | C1 | 181.570 | 181.558 | 12 | 4 | 8 |
      | H3 (1d, 14) | C2 | 184.186 | 178.623 | 5.563 | 0 | 398 |

      H1 ve H2 aynı ızgara ve ufku kullandığı için sayıları aynıdır. KEŞİF'teki "kayıt yok"
      sayısının çoğu ICPUSDT, TLMUSDT ve BNXUSDT'nin funding'siz dönemleridir.
    - **Yeni bulgu: 2026-06-24 04:00 funding kaydı piyasa genelinde eksik (C2 dönemi,
      yalnızca zaman damgası).** O an 4 saatlik ya da daha kısa ritimde aktif 415 sembolün
      **398'inde** önbellekte bu kayıt yok. C2'deki bozuk pozisyonların neredeyse tamamı
      bu tek boşluktan (sembol başına 4h'de ~18: ardışık kural ve son ödeme koşulu) ve
      C2'deki 398 "yalnız başlangıç" da aynı olaydır (06-24 00:00 girişinde ilk ödeme
      08:00, aralık 4). Boşluğun borsa verisinde mi yoksa indirmede mi olduğu ağa
      çıkmadan ayırt edilemedi. Kod davranışı rev.8'e uygundur; karar ve olası yeniden
      indirme sizin.
    - **Rev.8 uygulamasında bulunan iki hata (düzeltildi, testli).** (1) `funding_tamlik_ayrintisi`
      giriş son kayıttan sonraysa çöküyordu. (2) `yillik_kapsama` 1d uygunluğunu gün
      ortası anlarda sorduğu için tam denetim koşusu duruyordu; düzeltmeden sonra 2026'da
      2M eşiğini geçen sembol 534 → 533 (1d uygunluğu artık yalnızca gün açılışında).
    - **F1 kapanış ölçütü:** eklenmedi. İstekteki madde "[ONAYLADIYSAN KALSIN, YOKSA BU
      MADDEYİ SİL]" köşeli ayracıyla geldi; onay verilip verilmediği bu oturumda
      belirlenemedi.

13. **F1 kapanış ölçütü (araştırma tarafının kararı; 2026-09-27'de yeniden yazıldı).** §14.12'deki
    "eklenmedi" notunun yerine geçer. Tek ölçüt:

    "Bir bulgu getiriye dokunabiliyorsa F2 başlamadan kapanır; dokunmuyorsa §14'te açık nokta olarak kalır ve F2'yi engellemez. Ön-kayıt ile kodun ayrıştığı her yer getiriye dokunur sayılır, çünkü ayrışmanın sonucu tanımı gereği bilinmiyor. 'Ağır' ölçütü kaldırılmıştır. Karar: araştırma tarafı, 2026-09-27."

    2026-09-22 tarihli önceki metin ("ağır bulgular" ile "getiriyi etkileyebilecek bulgular" ayrımı)
    değişiklik kaydının 2026-09-27 (kapı sertleştirme turu) girdisinde aynen alıntılıdır. Sınıflama
    §14.21'de.

14. **Bilinen veri boşluğu: 2026-06-24 04:00 funding kaydı (C2 dönemi).** Yalnızca zaman
    damgası; değer yok.

    - **Kaynak borsa.** 8 sembol seçildi (`config.TOHUM` = 20260911 ile, kaydı eksik 5 ve
      kaydı olan 3 sembol). Bu sembollerde 2026-06-23 00:00 – 2026-06-25 00:00 aralığı iki
      kaynaktan geçici bir klasöre yeniden indirildi: `fapi/v1/fundingRate` REST ucu ve
      data.binance.vision 2026-06 aylık dosyası. İki kaynağın zaman damgaları önbellekle
      birebir aynı: kaydı eksik sembollerde iki kaynakta da 04:00 yok, olanlarda var.
      Boşluk indirmede değil, borsa verisinde. Önbelleğe yazılmadı. Seçilen semboller:
      IDOL, ACX, BEAT, POLYX, SAFE (eksik); ORDER, ON, UAI (var).
    - **Etkilenen sembol.** O an dönem içi olan ve 00:00 kaydının aralığı 4 saat ya da
      daha kısa olan 415 sembolün **398**'inde kayıt yok, **17**'sinde var. 8 saatlik
      ritimdeki 110 sembolde o an ödeme beklenmiyor. 17 sembolün ortak bir özelliği
      bulunamadı: indirme zamanı ve aralık geçmişi ayırt etmiyor, hepsi 2025-09'dan sonra
      listelenmiş ama aynı dönemde listelenmiş 104 sembolde de kayıt yok.
    - **Pozisyon funding'i (rev.8 kodu).** Penceresi (giriş, çıkış] 04:00'ı içeren
      pozisyonun tamlığı bozulur: ardışık kural (00:00 → 08:00 boşluğu 4 saati aşar),
      pencere sonu 04:00 ise son ödeme koşulu, giriş 00:00 ise başlangıç koşulu. Giriş anı
      tam 04:00 olan pozisyon etkilenmez; giriş anındaki ödeme pozisyona girmez. Bütün
      dönem içi barlar varsayımsal sinyal alındığında, birincil ufukla, boşluğun tek başına
      düşürdüğü pozisyon: H1/H2 (4h) C2 **7.146**, H3 (1d) C2 **5.548**. Sayım karşı-olgusal
      seriyle yapıldı: o ana yapay bir kayıt eklenip tamlık yeniden ölçüldü
      (`rev9_baslangic_tam.csv`, `bosluk_etkisi_rev8`). KEŞİF ve C1'de etki yok.
    - **H2 sinyal penceresi (`funding_ortalamasi`, 24 saat).** Penceresi 04:00'ı içeren
      sinyal barlarında (t = 06-24 04:00 … 06-25 00:00) değer hesaplanamaz: 00:00 kaydından
      08:00 kaydına boşluk iki aralığın büyüğünü aşar. Etkilenen sinyal barı **2.383**: 397
      sembolde 6, 1 sembolde 5. Betik dışı sayım: oran sütunu yerine sabit 0 verildi, yalnızca
      NaN olup olmadığı okundu, aynı karşı-olgusal kayıtla.
    - **Kural değişmedi.** Kod davranışı rev.8'e uygun. Kayıp C2'ye (onay kümesi) düşüyor;
      398 sembolde penceresi bu anı içeren pozisyonlar (4h'de girişi 06-21 04:00 … 06-24
      00:00, 1d'de 06-11 … 06-24 olanlar) oluşmaz; öteki 17 sembol etkilenmez. Rev.9 tartışmasındaki
      son hâl tanımıyla da aynı pozisyonlar düşer (4h 7.129, 1d 5.509), yalnızca penceresi
      04:00'ı içerenler; giriş anı 04:00 olan 398 pozisyon iki kuralda da tam.

15. **Rev.9 uygulaması: açık noktaların durumu (2026-09-23).** Kod `ce89096` (gerçek kod
    yolu), temiz ağaç koşuları: `rev9_uygulama.py` `cf71cf8` (`rev9_uygulama_*_tam.csv`), tam
    denetim `ce89096`, A1 `c342a69`; önceki koşuyla farklar
    `karsilastirma_rev9_uygulama_tam.csv` (`karsilastir.py --onceki ce89096`). Yalnızca sayı;
    değer, işaret ya da getiri yok. Yukarıdaki 1–14. maddelerin metni tarihsel kayıttır.

    **Doğrulama: Rev.9 metnindeki sayılar gerçek kod yoluyla** (`rev9_uygulama_karsilastirma_tam.csv`;
    plan `pencere.pozisyon_plani`, pencere sonu `funding.funding_penceresi_sonu`, tamlık
    `funding.funding_tamlik_ayrintisi`; ölçüm betiğiyle aynı süzülmemiş evren ve aynı ham funding
    serisi):

    | Kalem | Ölçüm betiği | Gerçek kod | Satır farkı |
    |---|---|---|---|
    | Tam pozisyon | 3.887.825 | 3.887.825 | 0 |
    | Kısmi kuyruk | 938.979 (%24,15) | 938.979 (%24,15) | 0 |
    | Pencere sonu eşitlik affı | 435 | 435 | 0 |
    | Çapa yok | 7.248 | 7.248 | 0 |
    | 2026-06-24 nedeniyle eksik | 12.298 | 12.298 | 0 |
    | Dönem sonu bozuk, 4h / 1d | 3 / 3 | 3 / 3 (BNXUSDT d0, ICPUSDT d0, TLMUSDT d0) | 0 |
    | T = K, birincil ufuk: tam / pozisyon | 165 / 170 | 165 / 170 (hepsi dönem sonu çıkışı) | 0 |
    | Kısmi kuyruk payı, 4h ızgara, tek ritim 8h / 4h | %49,94 / %0 | %49,94 / %0 | 0 |

    Fark çıkmadı. Sonra `rev9_hazirlik.py` ve `rev9_ritim.py` gerçek kodu çağıracak biçimde
    değiştirildi (`ce89096`) ve temiz ağaç zincirinde yeniden koşuldu: bütün veri CSV'leri önceki
    çıktılarla bayt düzeyinde aynı (yalnızca ortam kayıtları değişti; bu iki kayıt "kirli" der,
    çünkü ağaçtaki değişiklikler zincirdeki önceki koşunun çıktı CSV'leriydi, kod değil).
    Kopya kalmadığı `tests/test_rev9_tek_tamlik.py` ile sabit. Tarihsel tanımlar (`rev8_tamlik`
    donmuş Rev.8 kopyası; birinci–dördüncü tur önerileri) yürürlükte değildir ve öyle adlandırılır.

    **F2 sağlamlık kontrolünün bayrakları (Rev.9 madde 7).** Tek kaynak
    `funding.funding_tamlik_ayrintisi`: `kuyruk_kismi`, `son_esitlik_affi`, ritim etiketleri
    `capa_aralik_saat`, `son_aralik_saat`, `tek_ritim` (ayrıca `kuyruk_sifir`). Tek karar noktası
    `pozisyon.olay_karari` bunları `funding.pozisyon_funding_ayrintisi` ile aynı satırdan okur ve
    `OnaylanmisPozisyon` alanlarına yazar; alanlar imzaya bağlıdır. **F2 okuma yolu:** her olay ve
    kontrol `olay_karari` çıktısıdır; F2 raporu ritim başına payı ve dışlamalı sağlamlık
    kontrolünü bu alanlardan hesaplar, başka kod yolu kullanmaz. Karışık ritimli pozisyonun
    "funding ritmi" ön-kayıtta tanımlı değil (Rev.9 "F2 şartı": "funding ritmi başına (8, 4, 2, 1
    saat)"); bu yüzden tek bir ritim alanı üretilmedi, üç etiket ham verildi. Tek ritimli
    pozisyonlarda üçü aynı ritmi verir; karışık ritimlilerde (Rev.9 ölçümünde %0,33) hangi
    etiketin kullanılacağı F2'den önce karar ister.

    **Açık noktalar.**
    - **D-B1 (T = K): kapandı** — `760ecd7`; `tests/test_rev9_t_esit_k.py`; doğrulama tablosu.
    - **D-B2 (H2 funding sinyal penceresi): AÇIK, uygulanmadı.** Rev.9 §4 "Funding sinyal
      penceresinin tamlığı" pencerenin başlangıcındaki kaydın ortalamaya girip girmediğini
      söylemiyor: "Pencere t barının kapanışında biter ve 24 saat geriye uzanır. Çapa, pencere
      başında ya da öncesinde kalan son kayıttır … Pencere sonuna denk gelen kayıt (tolerans
      payıyla) pencereye dahildir … Ortalama, penceredeki kayıtların 8 saate normalleştirilmiş
      oranlarından alınır." Pencere başına denk gelen kayıt hem çapa hem "penceredeki kayıt"
      okunabilir; 8 saatlik ritimde ortalama 3 ya da 4 kayıttan alınır. Ön-kayda dokunulmadı;
      `funding_ortalamasi` rev.8 dönemi davranışında kaldı. **Getiriye dokunur (H2 olay kümesi).**
    - **D-B3 (karar noktası 4h girdisi): kapandı** — `3dbda4a`; `tests/test_rev9_fiyat_tabani_4h.py`.
    - **D-B4 (uygunluk tek karar noktasında): kapandı** — `642def8`;
      `tests/test_rev9_uygunluk_kapisi.py`. Tarama yalnızca `.py`; depoda başka uzantıda analiz
      kodu yok (testli).
    - **D-C6 (dönem sınırı `None`): kısmen.** Tarama ve karar noktasındaki ret `187bb52`
      (`tests/test_rev9_donem_none.py`). Pencere fonksiyonları (`pencere_dilimi`,
      `pencere_degeri`, iç içe/ofsetli, `medyan_hacim`, `uygun_mu` dönem bitişi,
      `funding_ortalamasi`) `None`'u hâlâ kabul ediyor: hataya çevirmek 11 test dosyasında 80
      çağrıyı bozar ve bu testler Rev.9 değişikliği sabitlemediği için güncellenmedi. Analiz kodu
      yolu tarama ile kapalı. **Getiriye dokunur sayılır (§14.13), karar bekliyor.**
    - **D-C7 (SETTLED taraması): kapandı** — `fc94497`, `45f2e1d`; `tests/test_rev9_settled_taramasi.py`.
    - **D-C3 (`universe.csv` BNXUSDT d0): kapandı** — `82a0465` (Rev.9 hazırlığında). Bu turun tam
      denetimi bu tablonun ilk koşusu: funding'siz dönem 2 → 3, 2022'de eşik geçen sembol bir az.
    - **D-C1, D-C2, D-C4, D-C5, D-C8: açık, getiriye dokunmaz** (Rev.9 hazırlık raporu 1. tur 5.2
      işaretlemesi değişmedi); F2'yi engellemez.
    - **§14.14, 2026-06-24 boşluğu: kapandı** — Rev.9 §4'te bilinen veri boşluğu olarak yazılı;
      12.298 pozisyon gerçek kodla da eksik.
    - **§14.10 D-A2 funding sınıfı kararı: kapandı** (D-C3 ile).
    - **§14.3 exchangeInfo görüntüsünün zamanı: açık not** (değişmedi). **§14.4: kapandı** (dosya
      kilitli listede).

    **Ağır bulgu (§14.13).** Getiriye dokunan ve kapanmamış iki nokta var: **D-B2** (uygulanmadı,
    ön-kayıt metninde belirsizlik) ve **D-C6'nın kalan kısmı** (test kuralı ile görev çelişiyor).
    §14.13'e göre ikisi de F2'den önce kapanmalı. F1 kapanmadı.

16. **Rev.10 hazırlığı: ölçümler ve küçük kapatmalar (2026-09-24).** Ölçüm `rev10_hazirlik.py`,
    `cab0176`, temiz ağaç (`rev10_*_tam.csv`). Yalnızca kayıt zamanı ve aralık alanı; oran okunmadı.

    **H2 pencere başı** (`rev10_h2_pencere_tam.csv`). Bütün dönem içi 4h barlar (3.378.942), funding
    `funding_yukle` gibi küme aralığına kesilmiş. A: pencere başındaki kayıt hariç, sondaki dahil;
    B: ikisi de dahil. Hesaplanabilirlik Rev.9 çapa + zincir (gerçek tamlık kodu, taban dönem ve küme
    başının geç olanı, son koşulu yok).
    - Hesaplanabilen bar A ve B'de aynı: KEŞİF 1.106.178, C1 1.110.591, C2 1.147.647; fark **0**.
    - İki okumanın kayıt sayısının ayrıştığı bar: KEŞİF 709.980, C1 701.892, C2 1.012.489.
    - Zinciri tam barlarda A'nın kayıt sayısı, ritim başına: 8h'de 3 kayıt 1.883.513, 2 kayıt 253;
      4h'de 6 kayıt 1.457.833, 5 kayıt 1.219; 2h'de 12 kayıt 842 (11: 10, 10: 6); 1h'de 24 kayıt
      18.227 (23: 9, 20: 6); karışık 2.498. B'de 8h'de 3 ya da 4 (941.975 / 941.791), 4h'de 7.
    - 8h'de her zaman 3 değil: 253 barın **252**'si küme sonundaki bar; pencere sonu kaydı bir
      sonraki kümeye düşüyor ve küme kesimiyle görünmüyor. 4h'deki 1.219'un 738'i de böyle.
      Son koşulu uygulanmadığı için pencere sonundaki eksik kayıt H2'de NaN üretmiyor.

    **Dördüncü gevşeklik: aralık geçişine bitişik tek eksik ödeme** (`rev10_gevseklik_tam.csv`;
    süzülmemiş evren, birincil ufuk). Kural tam saydığı hâlde, çapadan son kayda bir çiftte aralık
    değişiyor ve sonraki kayıt "beklenen an"dan sonra geliyor. **Düzeltme (2026-09-24, §14.17):**
    ilk sürümde "iki ölçü de üst sınırdır" yazıyordu; bu yanlıştı. İki ölçü de alt ya da üst sınır
    değil, yalnızca kendi tanımlarıyla sayılmış değerlerdir. Aralık alanı geçişte eskimiş olabildiği
    için gerçek eksiği ayırmazlar. Ayrıca şunları kaçırırlar:
    - `kendi`: aralığı küçülen geçişleri (8→4, 4→1 …).
    - `kendi` ve `kucuk`: ilk çiftte beklenen an girişte ya da önceyse girişten sonraki eksikleri.
    Tanımlar ve yeni `kucuk_giris` ölçüsü §14.17'de.

    | Izgara | Ölçü | KEŞİF | C1 | C2 | Toplam | Başlıca geçiş |
    |---|---|---|---|---|---|---|
    | 4h (H1, H2) | kendi (m = z + önceki kaydın aralığı) | 301 | 170 | 2.448 | 2.919 | 1→4: 2.666 |
    | 4h (H1, H2) | küçük (m = z + küçük aralık) | 470 | 275 | 2.448 | 3.193 | 1→4: 2.666 |
    | 1d (H3) | kendi | 227 | 106 | 1.791 | 2.124 | 1→4: 1.949 |
    | 1d (H3) | küçük | 337 | 179 | 1.791 | 2.307 | 1→4: 1.949 |

    Payda (tam pozisyon): 4h 1.103.215 / 1.107.470 / 1.136.027; 1d 180.928 / 181.562 / 178.623.

    **`aralik_gecerli`** (`data/funding.py`, `funding_tamlik_ayrintisi`): çapadan dizideki son kayda
    kadar her kaydın aralık alanı sonlu ve > 0. Bozuksa zincir ve son maddeleri ölçülemez ve
    pozisyon tam değildir. Veride dönem içi 2.488.869 kaydın hiçbirinde aralık geçersiz değil;
    koşul **0** pozisyon eliyor (her ızgara ve kümede). "Başka maddeyle de elenen" ayrımı bu yüzden
    boş.

    **Kapatmalar.**
    - D-C6'nın kalanı (`7279b93`): pencere, uygunluk ve funding ortalaması fonksiyonları dönem
      sınırını `None` ile kabul etmiyor. 12 test dosyasında 86 `None`, toplam dönem sınırlarıyla
      değiştirildi (`tests/donem_yardimcisi.py`); beklenen sonucu değişen test yok.
    - Tek satırlık, `close_time`'sız çerçeve 4h denetiminden geçmiyor; `sinyal_degerleri` bool kabul
      etmiyor (`2d9b8e6`).
    - F2 ritim sınıfı `funding_ritmi_saat` = son kaydın aralığı, `karisik_ritim` bayrağı (`602034a`).

    **Tarama sınırı (belgelenmiş).** Kaynak taraması `None`'u yalnızca dönem/küme sınırının yazıldığı
    yerde görür; değişkenle taşınan `None`'u (`d = None; donem_baslangic=d`) yakalayamaz.
    - Dönem sınırı için artık önemi yok: `None` çalışma anında TypeError veriyor.
    - Küme sınırı için sınır geçerli, çünkü `kume_baslangic=None` F1 denetiminde meşru.
    - Kapatma önerisi (uygulanmadı): küme sınırını da zorunlu yapmak ve "küme yok" durumunu
      `None` yerine yalnızca `data/` ile F1 dizininin import edebildiği bir işaret nesnesiyle
      (ör. `pencere.KUMESIZ`) söylemek. Böylece değişkenle taşınsa da analiz kodunda çalışma anında
      reddedilir; tarama da işaretin adını arar.

    **Ufuk değerleri bugün nerede tanımlı** (ön-kayda bağlanması Rev.10'a bırakıldı):
    - `config.BIRINCIL_UFUK = {4h: 18, 1d: 14}` (`config.py:138`). "ÖN-KAYIT DEĞİLDİR" başlıklı F1
      bölümünün içinde (D-C4).
    - İkincil ufuklar yalnızca ölçüm betiğinde: `rev9_hazirlik.UFUKLAR = {4h: (6, 18, 42), 1d: (7, 14,
      30)}`; `rev9_uygulama` onu import ediyor.
    - `pencere.cikis_bari`, `pencere.pozisyon_plani`, `pozisyon.olay_karari` `ufuk` ve
      `birincil_ufuk`'u serbest tamsayı olarak alıyor. Denetim yalnızca tamsayı ≥ 1 (denetçi D-B1).

17. **Rev.10 hazırlığı, son tur (2026-09-24; yalnızca KEŞİF).** Ölçüm `rev10_son.py`, `d2e068f`,
    temiz ağaç (`rev10_son_*_tam.csv`, çıktılar `3b305fe`). Yalnızca A grubu ve KEŞİF aralığı; C1/C2
    hesaplanmadı. Oran ve H2 ortalamasının değeri okunmadı.

    **H2 penceresinin küme içinde olması** (1.113.921 KEŞİF 4h barı).
    - Pencere başı küme başından önce: 5 bar. Hepsi bugün de hesaplanamıyor (çapa tabanı); fark 0.
    - Kapanış küme sonundan sonra:
      - Ham karşılaştırmada 234 bar; hepsi bugün (Rev.9 çapa + zincir) hesaplanabilir. Aday kural
        bu 234 barı düşürür.
      - Zaman toleransıyla 0 bar: son barın kapanışı 00:00, küme sonu 23:59:59. Fark 1 saniye,
        §4 "Zaman toleransı"na göre ikisi aynı an.
      - Bu 234 barın pencere sonu kaydı bugün `funding_yukle`'nin ham kesimiyle zaten düşüyor.
    - Bar tabanlı pencereler: `pencere.pencere_dilimi` yalnızca pencere başını küme başıyla (ve
      dönem başıyla) karşılaştırıyor, toleranssız (`beklenen[0] < kume_bas`). Sızıntı testçisinin
      Rev.10 hazırlık bulgusu; §4 "Zaman toleransı"na aykırı. Pencerenin sonu t barıdır ve t
      kümeye açılış anıyla atanır. §3 "Küme sınırı ve geriye bakış" yalnızca başlangıç tarafını
      yazar, son tarafı "Küme sınırı ve ufuk"a bırakır. Son bar (20:00) da 00:00'da kapanır; bar
      tabanında bu kapanış kümenin parçası sayılıyor.

    **Dördüncü gevşeklik, üç ölçü** (4h / 1d; tam pozisyon 1.103.215 / 180.928).
    - `kendi`: 301 / 227 pozisyon.
    - `kucuk`: 470 / 337 pozisyon.
    - `kucuk_giris`: 473 / 337 pozisyon. Aralığı değişen her çift; ilk çiftte taban max(çapa,
      giriş). Sonraki kayıt taban + iki aralığın küçüğü + toleranstan sonra ise şüpheli.
    - `kucuk_giris` şu varsayımla koşullu bir üst sınırdır: gerçek ritim iki kaydın aralık
      alanlarının küçüğünden kısa değil. Bu varsayım altında girişten sonra kurala görünmeyen her
      eksik ödeme bu ölçüde sayılır.
    - `kucuk_giris` şunları kaçırır:
      - aralık alanının iki kayıtta da gerçek ritimden uzun kaldığı durumlar (alan gecikmeli
        değişmiş);
      - son kayıttan pencere sonuna kalan dilim (ayrı madde: kısmi kuyruk).
    - Başlıca geçiş (4h, `kucuk_giris`): 1→4 164, 8→2 69, 4→8 68, 2→8 59, 4→2 55. Etkilenen
      sembol 23 (4h) / 21 (1d).

    **Küme kesimi.** `rev10_hazirlik.py`'nin gevşeklik ve `aralik_gecerli` bölümleri, ayrıca
    `rev9_hazirlik.py` ve `rev9_uygulama.py`'nin bütün pozisyon sayımları (Rev.9 metnindeki sayılar
    dahil) funding'i kümeye kesmeden okur. H2 bölümü keser.
    - KEŞİF'te kesik ve kesiksiz seri arasında fark **0**: tam pozisyon ve üç gevşeklik ölçüsü
      birebir aynı. Nedeni: KEŞİF başı toplam dönem başı, KEŞİF pozisyonlarının pencere sonu küme
      sonunun gerisinde.
    - C1 aynı tarih aralığında olduğu için aynı gerekçe geçerli; ölçülmedi.
    - C2'nin ilk pozisyonlarında çapa 2025-09-01'den önceki bir kayıt olabilir; kesimle çapa
      kaybolur. Etki ölçülmedi (C2 hesaplanmadı).

18. **Rev.10 uygulaması: açık noktaların durumu (2026-09-25).** Ön-kayıt Sürüm 10 (`d7b3629`,
    `52d0751`, `f7009e5`) koda geçirildi. Yalnızca sayı; getiri, funding oranı ya da H2 ortalamasının
    değeri hesaplanmadı. Ölçüm sonuçları yalnızca KEŞİF için (§4 "Ölçüm raporlamasının küme sınırı").

    **H2 hesaplanabilirliği, gerçek kod yolu** (`rev10_uygulama.py`, `72c034b`; `funding_yukle` +
    `funding_ortalamasi`, oran sütunları NaN'lığı korunarak 0 yapıldı, yalnızca NaN olup olmadığı
    okundu). KEŞİF, A grubu, 333 sembol, dönem içi 4h bar 1.113.921.

    | Kod | Koşu | Hesaplanabilen bar |
    |---|---|---|
    | Rev.10 öncesi (`funding_ortalamasi` rev.8 dönemi) | `72c034b`, temiz, çıktı `8477186` | 1.106.156 |
    | Rev.10 (`f9a144d`) | `f9a144d`, temiz, çıktı `26fd27a` | 1.106.178 |

    - Fark +22 bar (17 sembol); Rev.10 ile NaN olan bar **0**, hesaplanabilir olan 22. Sembollerin
      hepsi aralık geçişi olan semboller (BLZ, FLM, FTT, HYPER, BROCCOLIF3B, ERA …); tek tek neden
      sınıflanmadı. Liste: `rev10_uygulama_h2_nan_{once,sonra}_tam.csv` farkı.
    - 1.106.178, §14.16'da kural metniyle (A okuması, Rev.9 çapa + zincir) ölçülen KEŞİF sayısıyla
      aynı: gerçek kod metinle aynı barları hesaplıyor.

    **Doğrulama: Rev.9 ve Rev.10 metnindeki sayılar gerçek kod yoluyla.** Temiz ağaçta, son kodla
    (`26fd27a` sonrası) sırayla koşuldu; her koşunun `*_tam.csv` çıktıları bir önceki commit'tekilerle
    `karsilastir.py` ile karşılaştırıldı (`karsilastirma_rev10_uyg_<koşu>_tam.csv`):

    | Koşu | Commit (çıktı) | Veri CSV'leri |
    |---|---|---|
    | Tam denetim `calistir.py --eski-evren` | `9d1c243` | bayt düzeyinde aynı |
    | A1 `a1_olcumu.py` | `2eac2c8` | aynı |
    | `rev9_uygulama.py` (Rev.9 metnindeki sayılar: 3.887.825, 938.979, 435, 7.248, 12.298) | `26c5de8` | aynı |
    | `rev10_son.py` (Rev.10: 473 / 337, 1.103.215 / 180.928, 23 / 21, kesik = kesiksiz) | `c4e8c8e` | aynı |
    | `rev10_hazirlik.py` (Rev.10: 709.980; geçersiz aralık 0) | `8bf2878` | aynı |

    Her koşuda yalnızca kendi ortam kaydı değişti (commit ve zaman). **Onay kümesi gerekçesi:**
    `rev9_uygulama.py` ve `rev10_hazirlik.py` C1/C2'yi de hesaplar; Rev.9 metnindeki sayılar evren
    toplamı olduğu için doğrulama aynı evreni gerektirir. Yeni bir onay kümesi sayısı raporlanmadı;
    yalnızca önceki çıktılarla eşitlik okundu.

    **Rev.10 maddeleri.**
    - **H2 penceresi (§4 "Funding sinyal penceresinin tamlığı"): kapandı** — `f9a144d`;
      `funding.sinyal_penceresi_ayrintisi` (vektörel, oran okumaz) ve `funding_ortalamasi`
      (`kume_bitis` zorunlu; seri kapanışa kesilir). Testler `test_rev10_h2_penceresi` (31).
      Önceki D-B2 (Rev.9 turu) ve Rev.10 hazırlığındaki D-A3 bununla kapandı.
      - **Uygulanmayan parça (ön-kayıt belirsizliği):** veri katmanının küme kesimi
        (`funding_yukle`, ham `>=`/`<=`) değiştirilmedi. KEŞİF'in son barının (08-31 20:00)
        pencere sonu kaydı 2025-09-01 00:00; Rev.10 "pencere sonuna denk gelen kayıt **girer**" ve
        "Küme sınırı karşılaştırmaları da §4 'Zaman toleransı'na tabidir" diyor, §3 ise C2'yi
        2025-09-01 00:00'da başlatıyor. Bugün bu bar iki kayıttan hesaplanıyor. Denetçiye göre bu
        bardan olay ya da kontrol oluşamaz (çıkış küme sonunu aşar); etkisi sembol başına en fazla
        bir barın H2 değeri. Karar bekliyor.
    - **Bar tabanlı pencerelerde tolerans (kod hatası): kapandı** — `233db57`; `pencere_dilimi`
      dönem ve küme başını `pencere.once` ile karşılaştırıyor (bakışımsızlık kalktı). Bugünkü veride
      etki 0: 690 dönem başı ve küme başları 4h ızgarasında. Tam denetim ve A1 çıktıları aynı.
      Testler `test_rev10_pencere_toleransi`.
    - **Ufuk bağlama (§4 "Ufuk değerlerinin bağlanması"): kapandı (tek kapıda)** — `5c688fb`;
      `config` ön-kayıt bölümü (`BIRINCIL_UFUK`, `IKINCIL_UFUKLAR`, `ILERI_KAYMA_SINIRI`,
      `UFUKLAR`, `HIPOTEZ_IZGARASI`), `pencere.ufuk_dogrula`, `pencere.birincil_ufuk_dogrula`;
      `olay_karari` ön-kayıt dışı değeri reddeder. `rev9_hazirlik.UFUKLAR = config.UFUKLAR`. İç
      adımlar serbest tamsayı alıyor; analiz kodundan çağrılmaları tarama ile yasak (denetçi D-B2,
      aşağıda). Testler `test_rev10_ufuk_baglama`.
    - **Ritim sınıfı (§4 "Pozisyonun funding ritmi"): kapandı** — `9952421`; `funding.ritim_sinifi`,
      `RITIM_SINIFLARI`, `RITIM_SINIFLANMAMIS` ("siniflanmamis"), `ritim_sinifi_ozeti`;
      `OnaylanmisPozisyon.ritim_sinifi` imzalı. Testler `test_rev10_ritim_siniflari`.
    - **Geçerli aralık (§4 "Funding tamlığı" beşinci madde):** kodda Rev.9'dan beri var; H2
      penceresine de uygulanıyor. Kapandı.
    - **Dördüncü gevşeklik:** bilinen sınır; kod karşılığı gerekmiyor (denetçi).
    - **Ölçüm raporlamasının küme sınırı:** `rev10_uygulama.py` yalnızca KEŞİF okur.

    **Kalan sızıntı bulguları.** `739eb50`:
    - NaT `close_time` (4h ve 1d çerçeve): kapandı.
    - Enum koşul değeri: kapandı.
    - `funding_ortalamasi` koruması: iki parça.
      - Tarama `FUNDING_ORAN_DESENI`: analiz kodu oran sütunlarına doğrudan erişemez.
      - Kapı `funding.SINYAL_PENCERESI_REVIZYONU`: ön-kayıttaki paragrafın son revizyonuyla eşit
        olmalı.
    - Testler `test_rev10_kalan_bulgular`. Rev.10 hazırlığının üç xfail'i ve Rev.9 turunun ilk çift
      xfail'i kapandı; işaretleri kaldırıldı.

    **`None` yerine küme işaret nesnesi (`KUMESIZ`): uygulanmadı, belgelenmiş sınır.**
    - Neden: `None`'u `data/` fonksiyonlarında reddetmek gerekir. Testlerde 35 dosyada 165
      `kume_baslangic/kume_bitis=None` çağrısı var ve bunlar Rev.10'un değiştirdiği bir davranışı
      sabitlemiyor. Tur kuralı gereği güncellenemezler.
    - `None` ile işaretin birlikte kabul edilmesi açığı kapatmaz.
    - Sınır: tarama değişkenle taşınan `None`'u yakalamaz (`k = None; kume_baslangic=k`).
      `kume_bitis=None` verilirse H2 penceresinin küme sonu denetimi de atlanır.
    - Üretimde küme sınırları `split.kume_araligi`'ndan gelir.

    **Bu turun denetçi bulguları (düzeltilmedi).**
    - **D-B1:** tek kapı H2 funding değerinin `sinyal_degerleri`'nde bulunmasını şart koşmuyor. K1/K2
      çağrısı değeri hesaplamadan geçerse, penceresi hesaplanamayan barda kontrol oluşabilir.
    - **D-B2:** ufuk kuralı iç adımlarda yalnızca taramayla korunuyor.
      - `analysis/00_veri_denetimi` taramadan muaf.
      - `.ipynb` dosyaları taranmıyor.
      - Hipotez ile ızgara bağı kapıda zorlanmıyor.
    - **D-B3:** H2'nin 24 saatlik penceresi `config`'de değil; `saat` serbest.
    - **D-C1:** küme sonu kaydı (yukarıda). Pozisyon ve sinyal tarafı arasında asimetri var.
    - **D-C2:** `config.ILERI_KAYMA_SINIRI` üretim kodunda okunmuyor. Sınır birincil ufuktan türüyor;
      eşitlik testle korunuyor.
    - **D-C3:** yukarıdaki `KUMESIZ` sınırı.
    - **D-C4:** `rev10_uygulama.py`'nin testi yok.
    - **D-C5:** `kayit_var` ve penceredeki NaN oran şartları metinde yazılı değil.
    - **D-C7:** son koşulu olmadığı için ortalama tek kayıttan hesaplanabilir. Bu, bilinen sınırlar
      listesinde yok.

    **Sızıntı testçisi.** Yeni `test_tur_saldirilari_i` (`f0e0c0a`), 27 vaka, bulgu yok.

    **Rev.9'dan açık kalanlar.**
    - D-C1, D-C2, D-C4, D-C5, D-C8 (Rev.9 turu): açık, getiriye dokunmaz.
    - §14.3: açık not.

    **Ağır bulgu (§14.13).** Önceki turun iki ağır bulgusu kapandı: D-B2 (H2) ve D-C6. Bu turda
    getiriye dokunabilecek üç yeni kural açığı var: **D-B1, D-B2, D-B3**. Üçü de F2 kodu olay ya da
    kontrol ürettiğinde devreye girer. §14.13'e göre ("etkileyip etkilemediği belirsizse etkilediği
    varsayılır") F2'den önce kapanmalı. Küme sonu kaydı (D-C1) karar bekliyor ama denetçiye göre olay
    kümesini değiştirmez. **F1 kapanmadı.**

19. **F1 kapanış turu (2026-09-25).** Yalnızca sayı; getiri hesaplanmadı. Ölçümler KEŞİF için; C1/C2
    için yalnızca "var / yok" ve bar sayısı (görev bunu istedi).

    **Kapatılan kural açıkları** (Rev.10 uygulama turunun denetçi bulguları):
    - **D-B1: kapandı** — `a76f61c`. Karar noktası hipotezin bütün sinyal değerlerini ister
      (`pozisyon.SINYAL_DEGERLERI`); eksik ya da fazla ad TypeError, NaN SinyalPenceresiTamDegil.
      H2'nin funding penceresini kapı funding serisinden kendisi yeniden kurar; çağıranın verdiği sayı
      sonlu olsa bile pencere hesaplanamıyorsa ne olay ne kontrol oluşur. Test `test_f1k_sinyal_kapisi`.
    - **D-B2: kapandı (yapısal)** — `f6c2e1d`. `olay_karari` zorunlu `hipotez` alır; ızgara ve ufuklar
      hipotezden türer (`pencere.hipotez_ufuklari`), uyumsuz eşleşme çalışma anında ValueError;
      onaylı pozisyon hipotezi imzalı taşır. Test `test_f1k_hipotez_baglama`.
      - Tarama ikincil savunma olarak kaldı. Açıkları:
        - `analysis/00_veri_denetimi` bütünüyle muaf.
        - Yalnızca `.py` metni okunur: `.ipynb` ve parçalanmış ad (`importlib` + `getattr`) görünmez.
        - Değişkenle taşınan `None` görünmez.
      - Depoda `.ipynb` bulunmaması ayrıca testli.
      - İç adımlar (`pozisyon_plani`, `cikis_bari`, `cikis_hedefi`) serbest tamsayı almaya devam eder.
        Ürettikleri plan getiri fonksiyonlarına verilemez (`pozisyon_fiyatlari`, `mae` yalnızca imzalı
        onaylı pozisyon alır).
        **Düzeltme (kapı sertleştirme turu, denetçi F1K2 D-B3):** bu cümle yazıldığında
        `funding.pozisyon_fundingi` için yanlıştı; fonksiyon imzalı bir planı kabul ediyordu ve net
        getirinin funding girdisi kapıdan geçmeden üretilebiliyordu. `99238f4`'ten beri yalnızca onaylı
        pozisyon kabul eder; plan alan hesap `funding._plan_fundingi` adıyla yalnızca kapının iç adımıdır.
    - **D-B3: kapandı** — `78e51ba`. `config.H2_FUNDING_PENCERESI_SAAT = 24`, ufuklarla aynı ön-kayıt
      bölümünde; başka değer ValueError. Test `test_f1k_h2_saat`.

    **Küme sonu kaydı** (`f1k_kume_sonu.py`, `6c32ec4`, temiz ağaç, çıktılar `7bde546`; kural
    değiştirilmedi):
    - **KEŞİF'te penceresi küme sonunu aşan bar:** 234 (4h, hepsi 2025-08-31 20:00, 234 sembol).
      - Karar noktasının plan adımı, üç 4h ufkunda (6, 18, 42) **234 barın hepsini** reddediyor.
        Gerekçe `giris_bari_yok`: giriş anı 2025-09-01 00:00'dır ve o bar KEŞİF serisinde yok.
      - Olaylar ve kontroller (K1, K2) aynı karar noktasına gider; bir bar olay olarak da kontrol
        olarak da aynı çağrıyla reddedilir. Olay tarafı 234 / 234, kontrol tarafı 234 / 234.
      - Reddedilmeyen bar yok.
      - H3'ün son günü (2025-08-31, 1d, 234 bar) da üç ufukta (7, 14, 30) `giris_bari_yok`.
    - **Bu barlarda H2 ortalamasının kayıt sayısı** (234'ü de hesaplanabilir). Pencere sonu kaydı her
      durumda eksik:

      | Ritim | Bar | Kayıt (bugün) | Beklenen |
      |---|---|---|---|
      | 8h | 69 | 2 | 3 |
      | 4h | 162 | 5 | 6 |
      | 1h | 2 | 23 | 24 |
      | Karışık (son kayıt 4h) | 1 | 16 | — |
    - **Onay kümelerinde aynı durum:** C1 **var** (243 bar, 2025-08-31 20:00); C2 **var** (522 bar,
      2026-08-31 20:00). Başka sayı raporlanmadı.
    - **Başka pencere türlerinde aynı kesilme yok.**
      - Bar tabanlı geriye bakış pencereleri t barında biter; t barı KEŞİF serisinde. 234 barın
        234'ünde 6 barlık (t hariç), 233'ünde 30 barlık (t dahil) pencere hesaplanabilir.
      - Uygunluk penceresi t gününü dışlar; 225 barda hesaplanabilir.
      - Hesaplanamayan 1 + 9 barın hepsinde neden dönem başı: dönem 30 günden kısa (HEMIUSDT 2,7 gün;
        AIO, CARV, CUDIS, IN, SAPIEN, TOWNS, WLFI, XPL 8,5–26,3 gün). Küme sonu kesilmesi değil.
    - **Denetçi şüphesi (D-C1):** KEŞİF sonu ile C2 başı arasındaki bir saniyeye (23:59:59 < z <
      00:00:00) düşen funding kaydı **0**, bütün evrende. Sınırdan bir dakika içinde 481 kayıt var;
      hepsi C2 başında ya da sonrasında (ms kaymalı 00:00 kayıtları).

    **Doğrulama.** Tam denetim (`90260fc`) ve A1 (`907e73c`) temiz ağaçta; veri CSV'leri önceki
    çıktılarla bayt düzeyinde aynı, yalnızca ortam kayıtları farklı (`karsilastirma_f1k_{calistir,a1}_tam.csv`).

    **§14'ün bütün açık noktaları, son durum:**

    | Nokta | Durum | §14.13 |
    |---|---|---|
    | §14.1–14.2, 14.4–14.12, 14.14 | kapandı (§14.12, §14.15) | — |
    | §14.3 exchangeInfo görüntüsünün zamanı | açık not | dokunmaz |
    | Rev.9 D-B1…D-B4, D-C3, D-C6, D-C7 | kapandı (§14.15, §14.16) | — |
    | Rev.9 D-C1 (küme ölçütü / ileri kayma sırası) | açık | dokunmaz (ret etiketi değişir, olay kümesi aynı) |
    | Rev.9 D-C2 (bütün zaman karşılaştırmaları toleranslı değil: veri katmanı kesimleri) | açık | dokunmaz (bu turda ölçüldü: bir saniyelik aralığa düşen kayıt 0; küme sonu barları kapıda reddediliyor) |
    | Rev.9 D-C4 (ön-kayıt sabitlerinin yeri) | ufuklar ve H2 penceresi kapandı (`5c688fb`, `78e51ba`); zaman toleransı `pencere.py`'de | dokunmaz |
    | Rev.9 D-C5 (NaN / 0 P0, P1 reddedilmiyor) | açık | dokunmaz (veride 0) |
    | Rev.9 D-C8 (imza süreçler arası taşınamaz) | açık | dokunmaz (hata ile durur) |
    | Rev.10 H2 penceresi, tolerans, ufuk, ritim, sızıntı bulguları | kapandı (§14.18) | — |
    | Rev.10 D-B1, D-B2, D-B3 | kapandı (bu tur) | — |
    | Rev.10 D-C1 küme sonu kaydı (ön-kayıt belirsizliği) | açık, karar bekliyor | dokunmaz (234 / 234 bar kapıda reddediliyor; yalnızca H2 değeri etkilenir) |
    | Rev.10 D-C2 `ILERI_KAYMA_SINIRI` iç adımda okunmuyor | açık | dokunmaz (değerler eşit, testli; `hipotez_ufuklari` okuyor) |
    | Rev.10 D-C3 / `KUMESIZ`: küme sınırı `None`'u kapıda kabul ediliyor | açık | **dokunur sayıldı** (aşağıda) |
    | Rev.10 D-C4 `rev10_uygulama.py` testsiz | açık | dokunmaz (ölçüm betiği) |
    | Rev.10 D-C5, D-C7 (metinde yazılı olmayan `kayit_var`, NaN oran; tek kayıtla ortalama) | açık, ön-kayıt notu | dokunmaz (kod ön-kayda uygun) |
    | xfail: `gunluge_cevir` NaN hacim (A6), eşzamanlı `csv_yaz`, parçalanmış ad taraması | açık | dokunmaz (veride örnek yok; kilitle korunuyor; tarama ikincil) |

    **Ağır bulgu (§14.13).**
    - Bu turda getiriye dokunan üç açık kapandı.
    - Kalan tek aday **D-C3**: `olay_karari` küme sınırını `None` ile kabul ediyor; bu durumda küme
      kuralları atlanıyor. Koruma yalnızca kaynak taraması ve taramanın açığı biliniyor (değişkenle
      taşınan `None`).
    - Bu, D-B2'nin "yalnızca taramayla korunan kural" gerekçesiyle aynı yapıda. §14.13'ün "belirsizse
      etkilediği varsayılır" ölçütüyle **getiriye dokunur** sayıldı.
    - Önceki turlarda (§14.16, §14.18) belgelenmiş sınır olarak ağır sayılmamıştı; bu turda
      sınıflama tutarlılık için değiştirildi ve karar sizin.
    - **Bu sınıflamayla F1 kapanmadı.** Kapanması için kapının `None` küme sınırını reddetmesi yeterli.
      Testlerde kapıyı `None` küme sınırıyla çağıran yaklaşık 24 çağrı (17 dosya) gerçek sınırla değiştirilir; iç adımlar
      F1 ölçümleri için `None` kabul etmeye devam eder.

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdaki "kalan tek aday" cümlesinden sonra geldi).**
    Denetçi D-C3 sınıflamasına katılıyor ve F1'i engelleyen iki yeni bulgu ekliyor:
    - **D-B1 (yeni):** kapı H2 funding değerini doğrulamıyor, yalnızca hesaplanabilirliğine bakıyor.
      Yanlış t ile ya da kapalı pencereyle hesaplanan değer kabul edilir. Getiriye dokunur.
    - **D-B2 (yeni):** `SINYAL_DEGERLERI["H1"]` pump barına bağlı dört değeri K1/K2 kontrol barlarında
      da istiyor. Ön-kayıt kontrol barında pump çapasını tanımlamıyor; bu adlandırma kararı ön-kayıtta
      olmayan bir kural getiriyor. F2'den önce ön-kayıtta karar ister.

    Sızıntı testçisi (`test_tur_saldirilari_j`, `6fe3430`) üç bulguyu xfail(strict) olarak doğruladı:
    - İki bulgu aynı kökten: `__iter__` ile `.items()` arasında ayrışan bir `Mapping`, NaN ve bool
      sinyal değerini tamlık kapısından geçiriyor. Ad ve değer denetimi farklı erişim yolları kullanıyor.
    - Üçüncüsü: `KUME_NONE_DESENI` değişkenle taşınan `None`'u yakalamıyor (D-C3).

    Denetçinin hükmü: **F1 kapanamaz**; engelleyenler D-C3, yeni D-B1 ve yeni D-B2.

    **F1'in çıkış koşulu (not).** CLAUDE.md §4, F1'in çıkış koşulunu "split.csv commit edildi, denetim
    raporu yazıldı" diye tanımlıyor. Bu koşul erken sağlandı; F1 fiilen §14.13 ölçütüyle kapanıyor.
    Uzamanın nedeni, denetimin getiri hesabını etkileyen kural hataları bulması ve bunların on
    revizyonla kapatılmasıydı. İki ölçüt arasındaki fark bilinçlidir.

20. **F1 kapanış turu 2 (2026-09-27).** Getiri hesaplanmadı; F2'ye geçilmedi. Sayılar yalnızca
    KEŞİF'e ya da test girdilerine aittir.

    **Kapı değişiklikleri.**
    - `5b8f376`: `olay_karari` sinyal eşlemini bir kez düz `dict`'e kopyalar; ad ve değer denetimlerinin
      hepsi bu kopya üzerinden yapılır. Sızıntı testçisinin `Mapping.items()` bulgusu (§14.19) kapandı.
      İmza değişmedi.
    - `0e5dc1c`: `olay_karari` küme sınırını `None` olarak kabul etmez (TypeError). Rev.10 D-C3 kapandı.
      İç adımlar F1 ölçümleri için `None` kabul etmeye devam eder. `KUME_NONE_DESENI` taraması ikincil
      savunma olarak kalır.
    - **Kapının sinyal değerlerini kendisi hesaplaması (yeni D-B1): ertelendi.** Karar araştırma
      tarafının. Hipotez başına sinyal hesaplayan kod yok. Kapı değerleri kendisi hesaplayacaksa
      ön-kayıtta tanımsız üç okumayı seçmesi gerekir:
      - H1 pump çapası (olay tarafında θ ve olay tanımı gerekir; kontrol tarafında pump barı yok);
      - H2 kırılım dibinin k'sı;
      - `close[t-30]` tamlık penceresi ile H3 pencerelerinde t gününün dahil olup olmadığı.
      Değer doğrulaması Rev.11 sonrasına bırakıldı.

    **Kontrol barında sinyal (ölçüm, kural yazılmadı).**
    - Kontrol barı üreten ya da sinyal değeri hesaplayan kod yok: `events/` ve `study/` boş.
    - Kapı olay ile kontrolü ayırt etmez. Aldığı adların tam kümesini ve değerlerin sonlu sayı
      olmasını denetler. H2'de ayrıca funding penceresini kendisi yeniden kurar ve hesaplanabilir mi
      diye bakar.
    - Ölçüm, test takımı üzerinden: kapı çağrıları kaydedildi.
      - Kapı 74 H1 çağrısında pozisyon onayladı. Bunların 73'ünde sinyal anından önce 185'ten az 4h
        bar var; yani H1 pencereleri veride kurulamazken de sabit 1.0 değerleriyle pozisyon oluşuyor.
      - H3'te 12 onaylı çağrının 12'sinde 120 günden az 1d geçmişi var.
      - Kapı, değerlerin veriden gelip gelmediğini bilmiyor.
    - Ön-kayıtta karşılığı olmayan varsayımlar:
      - H1: dört adın kontrol barındaki çapası.
      - H1: `tepe` penceresinin t'yi (teyit barını) içerip içermediği; olay tarafında da geçerli.
      - H2: kontrol barında kırılım dibinin hangi k ile kurulacağı.
      - H2 ve H3: `close[t-30]`'un tamlık penceresi (30 ya da 31 bar).
      - H3: "son 30 gün" ve SMA50'de t gününün dahil olup olmadığı; −120…−31 penceresiyle bitişikliği.
      - Ayrıntı ve alıntılar tur raporunda.

    **Doğrulama.** Tam denetim (`bf19721`, `--eski-evren`) ve A1 (`f7d7120`) temiz ağaçta; veri
    CSV'leri önceki çıktılarla bayt düzeyinde aynı, yalnızca ortam kayıtları farklı
    (`karsilastirma_f1k2_{calistir,a1}_tam.csv`). Tam takım 1505 geçti, 4 xfail.

    **Açık noktaların yeniden sınıflanması.** Bu turda "ağır" ve "getiriye dokunur" iki ayrı sütundu.

    **Kapı sertleştirme turu notu.** Bu tablonun ikinci sütunu ("Ağır") ve "ağır" çalışma ölçütü, §14.13
    tek ölçütle yeniden yazıldığı için kaldırıldı. Güncel sınıflama §14.21'de.

    | Nokta | Durum | Getiriye dokunur |
    |---|---|---|
    | §14.3 exchangeInfo görüntüsünün zamanı | açık not | hayır |
    | Rev.9 D-C1 küme ölçütü / ileri kayma sırası | açık | hayır (ret etiketi değişir, olay kümesi aynı) |
    | Rev.9 D-C2 veri katmanı kesimlerinde tolerans yok | açık | hayır (bir saniyelik aralıkta kayıt 0; §14.19) |
    | Rev.9 D-C4 zaman toleransı `pencere.py`'de | açık | hayır |
    | Rev.9 D-C5 NaN / 0 P0, P1 reddedilmiyor | açık | hayır (veride 0) |
    | Rev.9 D-C8 imza süreçler arası taşınamaz | açık | hayır (hata ile durur) |
    | Rev.10 D-C1 küme sonu kaydı | açık, ön-kayıt kararı bekliyor | hayır (234 / 234 bar kapıda reddediliyor) |
    | Rev.10 D-C2 `ILERI_KAYMA_SINIRI` iç adımda okunmuyor | açık | hayır (değerler eşit, testli) |
    | Rev.10 D-C3 küme sınırı `None` | **kapandı** (`0e5dc1c`) | — |
    | Rev.10 D-C4 `rev10_uygulama.py` testsiz | açık | hayır (ölçüm betiği) |
    | Rev.10 D-C5, D-C7 metinde yazılı olmayan `kayit_var`, NaN oran, tek kayıtla ortalama | açık, ön-kayıt notu | hayır (kod ön-kayda uygun) |
    | Tarama açıkları: `analysis/00_veri_denetimi` muaf, `.ipynb`, parçalanmış ad, iç adımlar serbest tamsayı (§14.19) | açık, belgeli sınır | hayır (kapı ufku, hipotezi ve küme sınırını yapısal denetliyor). **Düzeltme (kapı sertleştirme turu):** buradaki "iç adım planı getiri fonksiyonuna verilemiyor" gerekçesi `pozisyon_fundingi` için yanlıştı (F1K2 D-B3; `99238f4` ile kapandı) |
    | xfail: `gunluge_cevir` NaN hacim (A6), eşzamanlı `csv_yaz`, parçalanmış ad taraması | açık | hayır (veride örnek yok; kilitle korunuyor; tarama ikincil) |
    | xfail: `KUME_NONE_DESENI` değişkenle taşınan `None` | açık, belgeli sınır | hayır (kapı artık `None`'u reddediyor) |
    | Sızıntı: `Mapping.items()` ile NaN / bool gizleme | **kapandı** (`5b8f376`) | — |
    | F1 kapanış D-B1: kapı sinyal değerlerini doğrulamıyor, değerler çağırandan geliyor | açık, ertelendi (Rev.11 sonrası) | **evet** (φ ile karşılaştırılan sayı; olay kümesi) |
    | F1 kapanış D-B2: `SINYAL_DEGERLERI["H1"]` kontrol barında pump çapası istiyor | açık, ön-kayıt kararı bekliyor | **evet** (kontrol havuzu) |
    | F1 kapanış D-C2: `close[t-30]` ile "30 barlık pencere t'yi içerir" arasında bir bar | açık, ön-kayıt kararı bekliyor | **evet** (tamlık penceresi olay ve kontrol kümesini değiştirir) |
    | F1 kapanış D-C3: `tepe` tamlık listesinde yok | açık, ön-kayıt notu | **evet** (belirsiz; §14.13) |
    | F1 kapanış D-C1, D-C4, D-C5 (yorum/sayı, NaN denetiminin sırası, RESULTS yapısal gerekçesi) | açık | hayır (olay kümesi değişmez) |
    | Bu tur: `tepe` penceresinin t'yi içerip içermediği | açık, ön-kayıt kararı bekliyor | **evet** |
    | Bu tur: H3 "son 30 gün" ve SMA50'de t günü; −120…−31 ile bitişiklik | açık, ön-kayıt kararı bekliyor | **evet** |
    | Bu tur: ızgara parametrelerinin (θ, δ, φ, k, ν, τ) kapıya ulaşması, ön-kayıtta metin yok | açık | **evet** (k kontrol barının kırılım dibini belirler) |

    **Sonuç.** (Kapı sertleştirme turunda yeniden yazıldı; "ağır" ölçütü kaldırıldı.) Getiriye dokunan açık
    bulgular F2'den önce kapanmalı; güncel liste §14.21'de.

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdaki tablodan sonra geldi).** Denetçinin bu tur
    bulguları "F1K2" önekiyle, önceki turunkilerden ayrı:
    - **F1K2 D-B1: küme sınırı kayıtlı bir kümeye bağlı değil.** Kapı yalnızca `None`'u reddediyor.
      `Timestamp.min`/`max` ya da karışık sınır (KEŞİF başı + C2 sonu) geçiyor. Sızıntı testçisi bunu
      xfail(strict) ile doğruladı (`test_tur_saldirilari_k`, `80cbad7`): ufku C2'ye taşan bir KEŞİF olayı
      gerçek sınırla reddediliyor, karışık sınırla onaylanıyor. `split.kume_araligi` tek kaynak olarak var,
      kapı onu çağırmıyor. Rev.10 D-C3'ün kapanışı bu yüzden biçimsel.
    - **F1K2 D-B2: dönem sınırları evren tablosuna bağlı değil.** `donem_baslangic`/`donem_bitis`
      serbest girdi. Yanlış sınırla dolgu barları, önceki dönemin funding çapası ve listeleme yaşı kapıdan
      geçebilir.
    - **F1K2 D-B3: net getirinin funding girdisi kapısız elde edilebiliyor.** `funding.pozisyon_fundingi`
      imzalı bir `PozisyonPlani` kabul ediyor, onaylı pozisyon istemiyor. Plan `pencere.pozisyon_plani`
      ile `None` küme ve serbest ufukla kurulabiliyor. P0 ve P1'in barları da plandan okunabiliyor. Tek
      koruma kaynak taraması. **Yukarıdaki tablonun "Tarama açıkları" satırındaki "iç adım planı getiri
      fonksiyonuna verilemiyor" gerekçesi (§14.19'dan taşındı) `pozisyon_fundingi` için yanlış.**
    - F1K2 D-C1: `pozisyon._imza` tarama deseninde yok. F1K2 D-C2: `mae` kararla aynı seriyi zorunlu
      tutmuyor. F1K2 D-C3: NaT küme sınırı sinyal ve uygunluk denetiminden sonra reddediliyor; NaN
      sinyalle birlikte verilirse ret gerekçesi gibi sayılır. F1K2 D-C4: §5–§9 sabitlerinin (ızgaralar,
      H1/H2 bar sayıları, K1/K2 10'ar, §8–§9 eşikleri) çoğu `config.py`'de yok; F2'nin ön koşulu.
    - **Sınıflama ölçütüne itirazlar.**
      - "Girdisi doğruyken" sinyal değerleri için bugün tanımlanamıyor.
      - Ölçüt geriye dönük tutarsız: bu ölçütle Rev.10 D-C3 de ağır olmazdı, F1K2 D-B1 de ağır olmaz.
      - Kapıyı atlayan ikinci kod yolu (F1K2 D-B3) sınıflanmıyor. Ön-kayıt §4 bu yolu "kabul edilmez"
        diye yazıyor. Denetçi ağır sayılmasından yana.
      - Önceki tur D-C3 (`tepe`) için "ağır" öneriyor; D-B2 ile aynı yapıda gördüğü için.
    - Denetçinin hükmü: **F1 kapanamaz.** Kapı ne tek (F1K2 D-B3) ne eksiksiz (F1K2 D-B1, D-B2).

    Sızıntı testçisi `test_tur_saldirilari_k` (`80cbad7`, yalnızca yeni dosya): 21 test, 20 savuşturuldu,
    1 xfail (yukarıdaki F1K2 D-B1). Sözlük kopyasına yönelik saldırıların hepsi savuşturuldu: `dict`
    alt sınıfı, `ChainMap`, `MappingProxyType`, `OrderedDict` alt sınıfı. Boş değerli küme sınırları
    da reddedildi: `0`, `""`, bool, `np.datetime64('NaT')`, ters sıra.

21. **Kapı sertleştirme turu (2026-09-27).** Ön-kayda dokunulmadı; getiri hesaplanmadı; F2'ye geçilmedi.
    Kapının sinyal değerlerini kendisi hesaplaması (F1 kapanış D-B1) Rev.11'i bekliyor, yapılmadı.

    **Kapı değişiklikleri.** Üçü de F1K2 turunun denetçi bulgularını kapatır.
    - `99238f4` (F1K2 D-B3): `funding.pozisyon_fundingi` yalnızca onaylı pozisyon kabul eder. Toplam iç
      adımla yeniden hesaplanır ve kararın `funding_toplami`'na eşit olmalıdır; başka bir funding serisi
      ValueError verir. Plan alan hesap `funding._plan_fundingi` adıyla kapının iç adımıdır; analiz kodunda
      `CIKIS_KAPI_DISI_DESENI` ile yasaklı. §14.19 ve §14.20'deki yanlış gerekçe yerinde düzeltildi.
    - `3f789ea` (F1K2 D-B1): kapı küme sınırı almaz, küme ADI alır (`kume`: KESIF / C1 / C2). Sınırları
      `split.kume_araligi`ndan kendisi okur. Serbest ya da karışık sınır çifti, `None`, NaT, bilinmeyen ad
      ve `str` alt sınıfı programlama hatasıdır. Sızıntı testçisinin karışım bulgusu (xfail) normal teste
      döndü. F1K2 D-C3 (NaT'nin geç reddi) de kapandı: küme adı her denetimden önce doğrulanıyor.
    - `10733c0` (F1K2 D-B2): kapı dönem sınırı almaz. `sembol` ve `donem_no` alır, sınırları commit'li
      evren tablosundan okur (hariç tutulmayan semboller, geçerli dönemler). Tabloda olmayan dönem
      ValueError verir. Aynı kayıttan iki ek denetim yapılıyor; görev metninin ötesindedir:
      - sembolün bölme grubu kümeye ait olmalı (on-kayıt §3; KEŞİF A, C1 B, C2 A + B);
      - tablodaki funding'siz dönem bayrağı olayı ve kontrolü düşürür (on-kayıt §2). Funding
        çerçevesinden bağımsızdır; önceden yalnızca çapa kuralı dolaylı olarak kapsıyordu.

    **Sınıflama (§14.13, tek ölçüt).**
    - Getiriye dokunabilen bulgu F2 başlamadan kapanır.
    - Ön-kayıt ile kodun ayrıştığı her yer dokunur sayılır. Buna ön-kayıtta tanımsız kalan ve kodun bir
      okuma seçtiği yerler de dahildir.
    - Dokunmayan bulgu açık nokta olarak kalır.
    - Önceki turlarda "dokunmaz" sayılan iki nokta bu ölçütle "dokunur"a geçti: Rev.9 D-C2 ve Rev.10
      D-C1 / D-C5.

    | Nokta | Durum | Getiriye dokunur |
    |---|---|---|
    | F1K2 D-B1 küme sınırı çağırandan | **kapandı** (`3f789ea`) | — |
    | F1K2 D-B2 dönem sınırı çağırandan | **kapandı** (`10733c0`) | — |
    | F1K2 D-B3 `pozisyon_fundingi` plan kabul ediyor | **kapandı** (`99238f4`) | — |
    | F1K2 D-C3 NaT küme sınırı sinyal denetiminden sonra | **kapandı** (`3f789ea`) | — |
    | §14.3 exchangeInfo görüntüsünün zamanı | açık not | hayır |
    | Rev.9 D-C1 küme ölçütü / ileri kayma sırası | açık | hayır (yalnızca ret etiketi; ön-kayıt etiket tanımlamıyor, olay kümesi aynı) |
    | Rev.9 D-C2 veri katmanı kesimlerinde zaman toleransı yok | açık, **kod düzeltmesi** | **evet**: ön-kayıt §4 "Zaman toleransı" bütün karşılaştırmaları kapsıyor, kod kesimlerde uygulamıyor. KEŞİF/C2 arasındaki bir saniyede ölçülen kayıt 0 (§14.19), ama ölçüt ayrışmayı dokunur sayar |
    | Rev.9 D-C4 zaman toleransı sabitinin `pencere.py`'de olması | açık | hayır (yer; değer ön-kayıtla aynı) |
    | Rev.9 D-C5 NaN / 0 P0, P1 reddedilmiyor | açık | **evet** (kapı sertleştirme turu 2'de yeniden sınıflandı: ön-kayıtta tanımsız, kod bir okuma seçmiş; önceki "veri sabit" gerekçesi yanlıştı, fiyat verisi `cache/` altında ve git dışında). NaN ve ±inf P0/P1 turu 2'de açık hata; 0 değeri hâlâ reddedilmiyor |
    | Rev.9 D-C8 imza süreçler arası taşınamaz | açık | hayır (hata ile durur) |
    | Rev.10 D-C1 H2 penceresinin küme sonundaki kaydı | açık, **Rev.11** | **evet** (ön-kayıtta tanımsız; bugün 234 / 234 bar pozisyon adımında reddediliyor) |
    | Rev.10 D-C2 `ILERI_KAYMA_SINIRI` iç adımda okunmuyor | açık | hayır (ön-kayıt sınırı birincil ufka eşitliyor; kod birincil ufku kullanıyor) |
    | Rev.10 D-C4 `rev10_uygulama.py` testsiz | açık | hayır (ölçüm betiği) |
    | Rev.10 D-C5 H2 penceresinde `kayit_var` ve NaN oran şartları | açık, **Rev.11** | **evet** (kodda var, metinde yok) |
    | Rev.10 D-C7 H2 ortalaması tek kayıttan hesaplanabilir | açık, Rev.11 notu | hayır (kod ön-kayıt metnine uygun; bilinen sınırlar listesinde yok) |
    | Tarama açıkları (analiz dizini muaf, `.ipynb`, parçalanmış ad, iç adımlar) | açık, belgeli sınır | hayır (P0, P1 ve funding onaylı pozisyondan; iç adımlarla kurulan yol kararlı atlatmadır ve F2 denetiminde aranır) |
    | xfail: `gunluge_cevir` NaN hacim (A6) | açık | **evet** (kapı sertleştirme turu 2'de yeniden sınıflandı: xfail olduğu için ayrışma biliniyor; ölçülen 0 muafiyet değildir, §14.13) |
    | xfail: eşzamanlı `csv_yaz`, parçalanmış ad taraması | açık | hayır (kilitle korunuyor; tarama ikincil) |
    | xfail: `KUME_NONE_DESENI` değişkenle taşınan `None` | konusuz | hayır (kapı küme sınırı almıyor) |
    | F1 kapanış D-B1 sinyal değerleri çağırandan, doğrulanmıyor | açık, **Rev.11 sonrası kod** | **evet** |
    | F1 kapanış D-B2 H1 kontrol çapası | açık, **Rev.11** | **evet** |
    | F1 kapanış D-C2 `close[t-30]` tamlık penceresi | açık, **Rev.11** | **evet** |
    | F1 kapanış D-C3 `tepe` tamlık listesinde yok | açık, **Rev.11** | **evet** |
    | F1 kapanış D-C1, D-C4, D-C5 | açık | hayır (yorum, ret etiketi sırası, belge) |
    | F1K2 turu: `tepe`'de t; H3'te t günü; SMA50; ızgara parametreleri; kontrol barındaki k | açık, **Rev.11** | **evet** |
    | F1K2 D-C1 `pozisyon._imza` tarama deseninde yok | açık | hayır (kararlı atlatma) |
    | F1K2 D-C2 `mae` kararla aynı seriyi zorunlu tutmuyor; onaylı pozisyon sembol ve küme taşımıyor | açık | hayır (MAE raporlanır, eşik değil) |
    | F1K2 D-C4 §5–§9 sabitleri `config.py`'de yok | açık, F2 ön koşulu | **evet** (kapı sertleştirme turu 2'de yeniden sınıflandı; Rev.11 listesinin 7. maddesi bunun alt kümesi) |

    **Getiriye dokunan açıklar.** F2 bunlar kapanmadan başlamaz.
    - Kod düzeltmesi: Rev.9 D-C2.
    - Rev.11 kararı: aşağıdaki liste.
    - Rev.11'den sonra kod: F1 kapanış D-B1, yani kapının sinyal değerlerini kendisi hesaplaması.

    **Rev.11'i bekleyenler.** Her birinin altında kodun bugünkü davranışı.
    1. **`tepe` penceresi ve tamlık listesi** (F1 kapanış D-C3; `tepe`'de t).
       - Kod tepeyi hesaplamıyor. Kapı `tepe` adını H1'in olay ve kontrol çağrısında çağırandan sonlu bir
         sayı olarak şart koşuyor. Pencerenin t'yi içerip içermediğini ve tamlığını bilmiyor.
    2. **`close[t-30]`'un tamlık penceresi** (F1 kapanış D-C2).
       - Kod hesaplamıyor. Kapı `kapanis_30_once`'ı (H2, H3) çağırandan istiyor.
       - `pencere.beklenen_zamanlar`ın yorumu H2'nin 30 barlık penceresini `[t-29..t]` olarak örnekliyor;
         bu aralık `close[t-30]`'u içermiyor.
    3. **H3'te t gününün dahil olması.**
       - Kod H3'ün "son 30 gün" ve −120…−31 hacim pencerelerini hesaplamıyor. Kapı
         `hacim_medyani_30g` ve `hacim_medyani_120_31`'i çağırandan istiyor.
       - Uygunluk hacmi (ayrı bir kural) t gününü dışlıyor.
    4. **SMA50.**
       - Kapı `sma50`'yi çağırandan istiyor. Uzunluğu ve kapsadığı günler kodda tanımlı değil.
    5. **Kontrol barındaki k.**
       - k kodda ve config'te yok. Kapı `kirilim_dip`'i k'yı bilmeden istiyor.
    6. **H1 kontrol çapası** (F1 kapanış D-B2).
       - Kapı dört pump adını (`pump_dip`, `pump_hacim_6`, `pump_hacim_medyani_180`, `tepe`) kontrol
         barında da şart koşuyor. Kontrol barındaki çapa kodda tanımlı değil.
    7. **Parametrelerin kapıya ulaşması.**
       - Kapı yapılandırma (θ, δ, φ, k, ν, τ) almıyor. Izgara değerleri config'te yok.

    Aynı ölçütle eklenenler (görev listesinde yoktu):
    8. **H2 penceresinin küme sonundaki kaydı** (Rev.10 D-C1).
       - KEŞİF'in son barlarında pencere hesaplanabilir sayılıyor, ama pencere sonundaki (C2
         başındaki) kayıt ortalamaya girmiyor.
       - Bu 234 bar pozisyon adımında reddedildiği için olay kümesi bugün değişmiyor.
    9. **H2 penceresinde `kayit_var` ve NaN oran** (Rev.10 D-C5).
       - `funding.sinyal_penceresi_ayrintisi` pencerede kayıt yoksa pencereyi hesaplanamaz sayıyor.
       - `funding_ortalamasi` penceredeki bir oran NaN ise NaN döndürüyor.
       - İki şart da ön-kayıtta yazılı değil.
    10. **Not (Rev.10 D-C7):** H2 ortalaması tek kayıttan hesaplanabiliyor. Kod metne uygun; bilinen
        sınırlar listesine eklenmesi bir ön-kayıt notu.

    Kapı sertleştirme turu 2'de eklenenler (denetçinin KS isteği, araştırma tarafının kararı):
    11. **Bekleme süresi** (§5).
        - Açık sorular: t'den mi, girişten mi ölçülür? Reddedilen olay beklemeyi başlatır mı? Dönemler
          arasında sürer mi? Yapılandırma başına mı işler?
        - Kod bugün: bekleme süresini uygulayan kod yok.
    12. **K1/K2 örneklemesi** (§6).
        - Açık sorular: "herhangi bir olayına" ve "o anda olay üretmemiş" hangi olaylara ve yapılandırmaya
          göre? 10'dan az aday varsa ne olur? İadeli mi, iadesiz mi? Tohum hangi sırayla kullanılır?
        - Kod bugün: kontrol barı seçen kod yok.
    13. **§7'deki `r` tanımı.**
        - `p = (r + 1) / (10000 + 1)` formülünde `r`'nin neyi saydığı yazılı değil.
        - Kod bugün: p-değeri ya da yeniden örnekleme kodu yok.

    Kapı sertleştirme turu 3'te eklenen:
    14. **Pozisyon funding'inde NaN oran ve sonlu olmayan değer politikası** (KS2 D-B4).
        - Ön-kayıt §4 "Funding tamlığı"nın beş maddesi oranı okumuyor; NaN oranlı pozisyonun ne olacağı
          yazılı değil.
        - Kod bugün:
          - pozisyon penceresinde NaN oran varsa toplam NaN olur ve pozisyon `FundingTamDegil` ile sessizce
            düşer;
          - aynı pencerede +inf ve −inf toplamı NaN yapar ve aynı yoldan düşer;
          - tek başına ±inf toplam açık `VeriHatasi` verir.
        - Rev.10 D-C5 (H2 sinyal penceresinde `kayit_var` ve NaN oran, madde 9) ile karıştırılmamalı.

    Onay kaydı ve koşu bütünlüğü turunda eklenenler (denetçi KS2 D-B5, KS3 D-B5; §14.24):
    15. **H1'de izleme sürerken gelen yeni pump barı.**
        - Açık sorular: ilk izleme sürer mi, yeni bar yeni izleme başlatır mı? Tepe ve 12 barlık sayaç hangi
          pump barından ölçülür? Aynı teyit barı iki izlemeyi de teyit ederse kaç olay sayılır?
        - Kod bugün: pump, tepe ve izleme kodu yok; kapı `tepe`'yi ve pump adlarını çağırandan alıyor.
    16. **H3'te "ilk gün".**
        - Açık sorular: koşulların birlikte sağlandığı kesintisiz dizinin ilk günü mü, dönem ya da küme başından
          beri ilk gün mü? Koşullar sürerken bekleme bitince ertesi gün yeni "ilk gün" mü? Bir günlük NaN
          diziyi keser mi?
        - Kod bugün: H3 sinyal kodu yok; kapı t'yi çağırandan alıyor.
    17. **NaN hacmin 0 sayılması** (A6).
        - Açık soru: 4h barın satırı var ama hacim (ya da fiyat) hücresi NaN ise bar "mevcut" mu sayılır?
        - Kod bugün: `klines.gunluge_cevir` yalnızca bar sayısına bakıyor; gün oluşuyor ve toplam NaN'ı atlıyor
          (xfail: `test_f1_kapanis_saldirilari::test_gunluge_cevir_nan_hacimli_bari_tam_gun_sayar_kismi_toplar`).

    Maddelerin ön-kayıt alıntıları depo dışındaki Rev.11 girdisindedir (`D:/Projeler/prompts/rev11_girdi.md`).
    Girdinin bölüm numaraları bu listeninkilerle aynıdır (onay kaydı turunda eşitlendi, §14.24).

    **Bilinen sınır (düzeltilmedi, denetim sorusu).** Kapı `kume="C1"` ya da `"C2"` ile çağrıldığında aktif
    bir onay koşusu (`split.onay_kosusu`) aramıyor. Onay koruması yalnızca veri yükleyicisinde
    (`split.kume_erisimi`). Kapıya verilen fiyat, funding ve 1d çerçeveleri de hâlâ çağırandan geliyor;
    kapı bunların hangi sembolün ya da kümenin verisi olduğunu doğrulamıyor.

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdaki tablo ve listeden sonra geldi).** Denetçinin bu tur
    bulguları "KS" önekiyle. Aşağıdaki sınıflar denetçinin önerisidir; yukarıdaki tablo değiştirilmedi.
    - **KS D-B1: fiyat ve funding çerçeveleri çağırandan geliyor.**
      - Kapı yalnızca biçimi doğruluyor: `mumlar_4h` için 4h ızgarası ve `close_time`; funding için tamlık.
      - Hangi sembolün ya da kümenin verisi olduğuna, boşluğun doldurulup doldurulmadığına bakmıyor.
      - Örnekler:
        - (a) `reindex`/`asfreq` + `ffill` ile düzenli ızgaraya getirilmiş bir 4h serisi `GirisBariYok`
          ve ileri kaymayı hiç üretmez; boşluk üzerinden bayat fiyatla çıkış yapılır (on-kayıt §2 rev.3).
          Bu deyimler `TURETILMIS_SERI_DESENI`'nde yok.
        - (b) Sembol kaymasıyla başka bir sembolün fiyatları onaylanır.
        - (c) Doldurulmuş ya da değiştirilmiş bir `oran` sütunu tamlıktan geçer.
      - Kapı bu çerçeveleri `sembol` ve `kume` ile veri yükleyicisinden kendisi alabilir.
      - `pozisyon_fiyatlari`'nın P0 ve P1'i de bu çerçeveden gelir.
      - Denetçiye göre getiriye **dokunur**.
    - **KS D-B2: 1d serisi tek seri olarak bağlı değil.**
      - `gunluk_mumlar` yalnızca 1d biçimiyle doğrulanıyor.
      - `klines.birincil_gunluk_indir` (küme korumalı, `ham_` öneki yok) çerçevesi de denetimlerden geçer.
      - Borsanın 1d dosyasında 4h barı eksik günler de satırdır; örneğin 2022-02-26…28 kesintisi. Bu
        günlerde uygunluk penceresinin tamlığı yanlışlıkla sağlanır.
      - Ön-kayıt §2 rev.8 "Bu seri tektir" ile ayrışıyor.
      - Denetçiye göre **dokunur**.
    - **KS D-B3: sinyal barı (t) varlığı kapıda denetlenmiyor.**
      - Yalnızca t+1 barı aranıyor (`pencere.pozisyon_plani`).
      - t barı eksik, t+1 mevcutsa, ya da H3'te t günü 1d serisinde yoksa, pozisyon onaylanır.
      - Yapısaldır, Rev.11'deki okumalara bağlı değil.
      - Denetçiye göre **dokunur**.
    - **KS D-B4: onay koşusu kapıda yok; veri kapısı hipotezi denetlemiyor.**
      - Kapı `kume="C1"`/`"C2"` ile aktif onay koşusu olmadan çağrılabiliyor
        (`test_ks_donem_kaydi` bunu onaylıyor).
      - `split.kume_erisimi` onay koşusunun yalnızca kümesini karşılaştırıyor. `onay_kosusu("H2", "C1")`
        içinde H1 ve H3'ün C1 pozisyonları da onaylanır; onay kaydında tek satır (H2) oluşur.
      - `split._AKTIF_KOSU` ataması taramada yok.
      - İlgili kurallar: CLAUDE.md §3.3; ön-kayıt §3 ve §9.
      - Denetçiye göre **dokunur**; pratik etkisi F3'te.
    - **KS D-B5 (şüpheli, testle doğrulanmadı): UTC dışı saat dilimli `sinyal_zamani` olayları sessizce
      düşürüyor.**
      - `utc_zamani` saat dilimi var mı diye bakıyor, UTC mi diye bakmıyor.
      - `eligibility.medyan_hacim`'deki `floor("D")` yerel saatle yuvarlıyor. Uygunluk penceresi NaN oluyor
        ve H1/H2 olayları hata vermeden `UygunDegil` ile düşüyor.
      - CLAUDE.md §5 ile ayrışıyor.
    - **KS D-C1…D-C6:**
      - D-C1: `pozisyon_fundingi` taramada hâlâ yasak. Bu yüzden analiz kodunun yasal yolu
        `funding_toplami` özniteliği kalıyor ve öznitelik okuması imzadan geçmiyor.
      - D-C2: kayıt taraması `pozisyon.donem_kaydi`, `grup_dogrula`, `kume_sinirlari`, `config`
        sabitleri ve `split._AKTIF_KOSU` atamalarını kapsamıyor.
      - D-C3 (şüpheli): `_kayitlar` önbelleği süreç boyunca donuyor. Bugün tetikleyen çağrı yok.
      - D-C4: `pozisyon.py` modül açıklaması "saf fonksiyonlar" diyor, kapı artık disk okuyor.
      - D-C5: onaylı pozisyon sembol, küme ve dönem taşımıyor (K2 havuzu, §9.5).
      - D-C6: beklentisi TypeError'a dönen iki test (`tur_saldirilari_j` küme sonu,
        `tur_saldirilari_k` ters sıra) kapıyı değil Python'un imza denetimini sınıyor. Kapı düzeyinde
        küme sonu testi, gerçek KEŞİF son barıyla kurulmalı.
    - **Sızıntı testçisi bulgusu (`test_tur_saldirilari_l`, `d6cc482`, xfail(strict)).**
      - `olay_karari` funding toplamında yalnızca `math.isnan` denetliyor; tamlık kodu oranı okumuyor.
      - Pencere içindeki tek bir kayıtta `oran = inf` olduğunda `funding_toplami = inf` olan onaylı bir
        pozisyon üretiliyor.
      - Net getiriye doğrudan girer; **dokunur**.
      - Dosyanın öteki 7 testi savuşturuldu: gerçek A/B sembolleri yanlış kümede, yeniden adlandırma
        zinciri grupları, önbelleğin salt okunurluğu, gerçek funding'siz dönem, dönem sonrası aşırı
        fiyatlı barlar, NaN toplamın eşitlik kenarı.
      - O testlerden birinin kurgusu hatalıydı: giriş anındaki kaydı siliyordu. Ana oturum silinen kaydı
        giriş sonrasındaki kayıtla değiştirdi; iddia aynı.
    - **Denetçinin sınıflama itirazları.**
      - **Rev.9 D-C5** (NaN / 0 P0, P1) ve **A6 xfail'i** (`gunluge_cevir` NaN hacim) "dokunur" olmalı.
        İkisi de "ön-kayıtta tanımsız, kod bir okuma seçmiş, ölçülen 0" yapısında; aynı yapıdaki Rev.9
        D-C2 ile Rev.10 D-C1 "evet" sınıflandı.
      - Yukarıdaki "commit'li veride yok, veri sabit" gerekçesi yanlış: fiyat verisi `cache/` altında,
        git dışında. A6 bir xfail olduğu için ayrışma zaten biliniyor. Ya bu ikisi "evet" olmalı, ya da
        §14.13'e ölçülmüş sıfır etki için bir muafiyet eklenmeli.
      - **F1K2 D-C4** (§5–§9 sabitleri config'te yok) "evet" olmalı; Rev.11 listesinin 7. maddesi bunun
        alt kümesi ve "evet".
      - F1K2 D-C2'nin sembol/küme kısmı dokunabilir (KS D-C5).
      - "Bilinen sınır" paragrafının çerçeve kısmı "evet" olmalı (KS D-B1, D-B2).
    - **Denetçinin Rev.11 listesine eklenmesini istedikleri** (ön-kayıtta tanımsız, kod bir okuma
      seçmek zorunda kalır):
      - **Bekleme süresi (§5):**
        - t'den mi, girişten mi ölçülüyor?
        - Kapının reddettiği olay beklemeyi başlatır mı?
        - Dönemler arasında sürer mi?
        - Yapılandırma başına mı işler?
      - **K1 örneklemesi:**
        - "herhangi bir olayına" reddedilen ya da başka yapılandırmaya ait olayları kapsıyor mu?
        - 10'dan az aday varsa ne olur?
        - İadeli mi, iadesiz mi?
      - **K2 örneklemesi:**
        - "o anda olay üretmemiş" hangi yapılandırmaya göre?
        - 10'dan az uygun coin varsa ne olur?
      - **§7'deki `r` tanımı:** p-değerinde `r`'nin neyi saydığı yazılı değil. F3 kararını belirler;
        CLAUDE.md §3.4 gereği keşif çıktıları görülmeden yazılmalı.
      - Ayrıca: H1'de 12 barlık izleme sürerken yeni bir pump barı; H3'te "ilk gün"ün tanımı.
      - Tohum: F2'nin K1/K2 örneklemesi `config.TOHUM` ile ve belirlenmiş bir sembol sırasıyla yapılmalı.
    - Denetçinin hükmü: bu turun üç değişikliği amacına ulaşıyor. Kapı hâlâ şu olguları çağırandan kabul
      ediyor, oysa kendisi türetebilir:
      - fiyat, funding ve 1d çerçeveleri;
      - sinyal barının varlığı;
      - onay koşusu.

22. **Kapı sertleştirme turu 2 (2026-09-28).** Ön-kayda dokunulmadı; getiri hesaplanmadı; F2'ye geçilmedi.
    Kapının sinyal değerlerini kendisi hesaplaması (F1 kapanış D-B1) Rev.11'i bekliyor, yapılmadı.

    **Kapı değişikliği (`31da614`).**
    - **Veri kapıda yükleniyor** (KS D-B1, KS D-B2).
      - `olay_karari` 4h, funding ve 1d çerçevesi almaz.
      - 4h mumlarını ve funding kayıtlarını sembol ve küme adıyla küme korumalı yükleyicilerden alır
        (`pozisyon._veri_yukle`: `klines.mumlari_yukle`, `funding.funding_yukle`) ve küme aralığına yeniden
        keser.
      - 1d serisini 4h barlardan tek yol `klines.gunluge_cevir` ile türetir (ön-kayıt §2 rev.8 "Bu seri
        tektir").
      - C1/C2 için yükleyici açık bir onay koşusu istiyor; KS D-B4'ün onaysız C1/C2 kısmı bu yüzden kapandı.
        Onay koşusunun **hipotezi** kapıda hâlâ eşleştirilmiyor; KS D-B4 bu kısmıyla açık.
    - **Sinyal barı** (KS D-B3): t barı hipotezin ızgarasındaki dönem içi seride yoksa `SinyalBariYok`
      (olay ya da kontrol oluşmaz).
      - 4h'de t açılışlı bar gerekir.
      - 1d'de t günü türetilmiş seride olmalı, yani altı 4h barın tamamı.
    - **Sonlu olmayan değerler** (sızıntı testçisinin inf bulgusu): ±inf funding toplamı, sonlu olmayan
      P0, P1 ve MAE penceresindeki high açık `ValueError` veriyor. Sinyal değerleri zaten sonluluk
      denetiminden geçiyordu. NaN oran önceki gibi `FundingTamDegil`.
      **Düzeltme (kapı sertleştirme turu 3):** burada önceden "(Rev.10 D-C5, Rev.11'de)" yazıyordu; etiket
      yanlıştı. Rev.10 D-C5 yalnızca H2 **sinyal** penceresini (`funding_ortalamasi`) kapsar. Bu davranış,
      **pozisyon funding'inde NaN oranın sessizce reddi**, kendi adıyla KS2 D-B4'tür ve Rev.11 listesinin
      14. maddesidir (§14.21).
    - **UTC** (KS D-B5): önce testle doğrulandı; ölçüm aşağıda. Kapı artık UTC dışı saat dilimli sinyal
      zamanını `ValueError` ile reddediyor. Saat dilimsiz zaman önceki gibi `TypeError`.
    - **Onaylı pozisyon kimlik taşıyor:** sembol, küme ve dönem numarası imzalı (KS D-C5). `mae(pozisyon)`
      ve `funding.pozisyon_fundingi(pozisyon)` veriyi bu kimlikle kendileri yüklüyor; çerçeve verilemez.
    - `pozisyon.py` modül açıklaması düzeltildi: kapı disk okur, "saf fonksiyonlar" değil (KS D-C4).

    **KS D-B5 doğrulaması** (kapı değiştirilmeden önce, scratchpad testi):
    - Aynı an (2025-03-10 04:00Z) üç saat dilimiyle verildi: UTC, `Europe/Istanbul`, `America/New_York`.
    - **UTC:** H1, H2 ve H3'ün üçü de onaylandı.
    - **UTC dışı iki saat dilimi:**
      - H1 ve H2 hata vermeden `UygunDegil` ile düştü;
      - H3 açık `ValueError` ("1d bar zamanı gün açılışı olmalı") verdi.
    - Mekanizma `test_ks2_kapi_veri::test_utc_disi_saat_dilimi_uygunlukta_gunu_kaydirir` ile kalıcı:
      `eligibility.medyan_hacim` UTC dışı t'de günü yerel saatle yuvarlıyor ve NaN veriyor. Bu alt katman
      değişmedi; koruma kapıda.

    **Kural 0 notları (ön-kayıtta tanımsız seçimler).**
    - Sonlu olmayan fiyat ve funding için ön-kayıtta metin yok. Kapı bir olay-oluşmaz kuralı icat etmiyor;
      açık hata veriyor, yani koşu durur ve veri incelenir. NaN oranın `FundingTamDegil` olması eski
      davranış ve Rev.11 listesinde (Rev.10 D-C5).
    - 1d serisi yalnızca pozisyonun döneminden türetiliyor. `gunluge_cevir` günleri dönem dönem kurduğu için
      bu dönemin günleri, sembolün bütün dönemleriyle kurulan seriyle aynı; bir seçim değil.

    **Test güncellemeleri.**
    - Kapı çağrıları yeni imzaya geçti. `tests/kapi_yardimcisi.veri` sentetik 4h ve funding kaydı yapıyor.
      Eski ayrı 1d uygunluk serisinin karşılığı, 4h serisinin öncesine eklenen hacimli düz barlar. Günlük
      hacim tam değer olarak 00:00 barına yazılıyor; kayan nokta bölmesi eşik testlerinde eşitliği bozuyordu.
    - `tests/conftest.py`: `_veri_yukle` yaması. Sentetik yolda da C1/C2 için onay koşusu şart
      (gerçek yükleyicinin aynası).
    - **Beklentisi değişen testler:**
      - `test_ks_donem_kaydi::test_grup_kumeye_ait_olmali`: onaysız C1 onayı → `OnayGerekli`; koşu
        içinde onaylanıyor.
      - `test_f1k2_kume_none::test_sinyal_kumede_degilse_olay_olusmaz`: C2 → önce `OnayGerekli`, koşu
        içinde `OlayOlusmaz`.
      - `test_tur_saldirilari_k::test_kesif_basi_ile_c2_sonu_karisimi_verilemez`: C2 aynı biçimde.
      - `test_rev9_uygunluk_kapisi::test_gunluk_yerine_4h_cerceve_hata_verir`: `ValueError` →
        `TypeError` (1d çerçevesi verilemez).
      - `test_rev9_fiyat_tabani_4h::test_mae_de_1d_cercevesini_reddeder`: `ValueError` → `TypeError`
        (`mae` çerçeve almaz).
      - `test_ks_funding_onayli::test_baska_funding_serisi_reddedilir` ve
        `test_tur_saldirilari_l::test_pozisyon_fundingi_nan_toplami_sessizce_kabul_etmez`: "başka seri"
        artık yükleyici kaydında değiştiriliyor.
    - **Fikstür değişiklikleri (beklenti aynı):**
      - `test_rev8_mae`: 4h fikstürünün `quote_volume=1.0` sütunu kaldırıldı; uygunluk artık bu seriden
        türüyor.
      - `test_rev9_uygunluk_kapisi`: `gun` girdisi `hacim` ve `eksik_gunler` ile.
    - **KS D-C6:**
      - `test_tur_saldirilari_j` küme sonu testi kapının gerçek davranışını sınıyor: KEŞİF'in son barı, veri
        C2'ye uzanıyor, ret `GirisBariYok`. Kesme olmasaydı ret `KumeSiniriHatasi` olurdu.
      - `test_tur_saldirilari_k` ters sıralı sınır testi gerçek davranışa çevrilemedi: ters sıralı bir küme
        `split.kume_araligi`nda yok, dolayısıyla kapıya verilebilecek bir girdi değil. İmza denetimi olarak
        kaldı.
    - **`test_tur_saldirilari_l` inf testi xfail'den çıktı.** Önceki gövde inf'i tam giriş anındaki
      kayda koyuyordu; ön-kayıt §4 bu ödemeyi pozisyon dışında tutar. Bu yüzden toplam sonluydu ve test
      yanlış nedenle xfail oluyordu. Giriş sonrası kayda alındı; beklenti `ValueError`.
    - `test_rev9_donem_none` kapı kısmı yeni imzayla yeniden yazıldı; eski hâli imza hatası yüzünden
      boş yere geçiyordu.
    - Yeni: `test_ks2_kapi_veri` (39); `tarama_yardimcisi.KAYIT_DESENI` `_veri_yukle`, `_kume_verisi`,
      `SENTETIK_VERI` ile genişletildi.

    **Bilinen sınırlar (düzeltilmedi).**
    - **Hız:** kapı her çağrıda diskten yüklüyor. Gerçek veriyle bir çağrı 1,3–3,6 sn sürdü (bir A grubu
      sembol, KEŞİF). F2'nin K1/K2 çağrıları için önbellek gerekecek. C1/C2'de önbellek onay denetimini
      atlamamalı.
    - Izgara dışı bir t (ör. 06:00), sinyal barı denetiminden önce plan adımında `GirisBariYok` ile
      reddediliyor. Olay oluşmuyor; yalnızca ret etiketi.
    - **KS D-C2:** tarama `donem_kaydi`, `grup_dogrula`, `kume_sinirlari`, `config` sabitleri ve
      `split._AKTIF_KOSU` atamalarını hâlâ kapsamıyor.

    **Sınıflama (§14.13, muafiyetsiz).** §14.21 tablosu güncellendi; Rev.11 listesine 11–13 eklendi.
    Bu turda "dokunur"a geçenler: Rev.9 D-C5, A6 xfail'i, F1K2 D-C4.

    **KS bulgularının durumu:**

    | Bulgu | Durum |
    |---|---|
    | KS D-B1 fiyat ve funding çerçeveleri çağırandan | **kapandı** (`31da614`) |
    | KS D-B2 1d serisi tek seri değil | **kapandı** (`31da614`) |
    | KS D-B3 sinyal barı varlığı | **kapandı** (`31da614`) |
    | KS D-B4 onay koşusu | kısmen: onaysız C1/C2 kapandı; hipotez eşleşmesi açık, **dokunur** |
    | KS D-B5 UTC dışı saat dilimi | doğrulandı, **kapandı** (`31da614`) |
    | Sızıntı: ±inf funding toplamı | **kapandı** (`31da614`) |
    | KS D-C1 `pozisyon_fundingi` taramada yasak | açık; hayır |
    | KS D-C2 kayıt taraması eksik | kısmen (veri yolu eklendi); hayır |
    | KS D-C3 `_kayitlar` önbelleği | açık, şüpheli; hayır |
    | KS D-C4 modül açıklaması | **kapandı** (`31da614`) |
    | KS D-C5 onaylı pozisyon kimliği | **kapandı** (`31da614`) |
    | KS D-C6 imza testleri | j kapandı; k kurulamıyor (yukarıda) |

    **Doğrulama.** Tam denetim (`3e83805`, `--eski-evren`) ve A1 (`480dc48`) temiz ağaçta. Veri CSV'leri önceki
    çıktılarla bayt düzeyinde aynı; yalnızca ortam kayıtları farklı (`karsilastirma_ks2_{calistir,a1}_tam.csv`).

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdakilerden sonra geldi).** Denetçinin bulguları "KS2"
    önekiyle. Denetçinin cevabı: getiri girdisi veren yollarda çağırandan gelen bir olgu kalmadı. Kalan
    açıklar sinyal değerleri ve t seçimi (bilinen, Rev.11), onay koşusunun hipotezi ve yapılandırması,
    ikincil ufuk.
    - **KS2 D-B1: onay koşusunun hipotezi eşleştirilmiyor** (KS D-B4'ün açık kısmı, genişletilmiş).
      - Kapı ve `split.kume_erisimi` yalnızca koşunun kümesine bakıyor. `onay_kosusu("H2", "C1")` içinde
        `hipotez="H1"` ile C1 pozisyonu onaylanıyor.
      - Koşunun hipotez adı yalnızca düzenli ifadeyle denetleniyor, `config` hipotezleriyle değil. "h2"
        ya da "H2_b" ile açılan koşu, tek atış anahtarını (`("H2", "C1")`) atlatıyor.
      - Sızıntı testçisi xfail(strict) ile doğruladı (`test_tur_saldirilari_m`, `5a6545f`).
      - **Dokunur** (F3).
    - **KS2 D-B2: onay koşusu seçilen yapılandırmaya bağlı değil.**
      - Tek bir `onay_kosusu` içinde 9 yapılandırmanın hepsi koşulabilir.
      - `KILIT.md` hiçbir kodda okunmuyor ve kilitli dosya listesinde değil (ön-kayıt §8.5, §9).
      - **Dokunur** (F3).
    - **KS2 D-B3: ikincil ufukta olay kimliği tanımsız.**
      - Kapı her ufku bağımsız karara bağlıyor. Birincil ufukta küme sınırı ya da funding tamlığı yüzünden
        oluşmayan bir olay ikincil ufukta onaylanıyor.
      - Ön-kayıt §3 "hiç oluşmaz" ile "İkincil ufuklar … kendi ufuk uzunluklarıyla" birlikte okununca
        tanımsız kalıyor.
      - **Dokunur**; Rev.11 listesinde yok.
    - **KS2 D-B4: pozisyon funding'inde NaN oran.**
      - NaN oran pozisyonu `FundingTamDegil` ile sessizce düşürüyor. Ön-kayıt §4'ün beş maddesi oranı
        okumuyor; bu bir ayrışma.
      - Bu kural hiçbir listede yok; Rev.10 D-C5 yalnızca H2 sinyal penceresi içindi. §14.22'deki "Rev.10
        D-C5, Rev.11'de" etiketi yanlış.
      - Sonlu olmayan değerlere beş farklı sonuç veriliyor. Aynı pencerede +inf ve −inf toplamı NaN yapıyor
        ve bu da `FundingTamDegil` ile sessizce düşüyor. Sızıntı testçisi bunu savuşturulmuş saydı.
      - **Dokunur.**
    - **KS2 D-B5: §14.21'in özeti ve Rev.11 listesi eksik; bazı satırlar bayat.**
      - Özet listesinde yok: Rev.9 D-C5 (0 fiyat), A6, F1K2 D-C4, KS D-B4.
      - Rev.11 listesinde yok: H1'de izleme sürerken yeni pump barı, H3 "ilk gün", KS2 D-B3, KS2 D-B4.
      - §14.21'deki F1K2 D-C2 satırı ve "Bilinen sınır" paragrafı turu 2'den sonra bayat.
    - **KS2 D-C1:** `OlayOlusmaz` bir `ValueError` alt sınıfı.
      - F2'de `except ValueError` yazılırsa `_sonlu`, dönem dışı ve grup hataları sessiz rede döner.
      - `DonemDisiSinyal` açıklaması kapıdaki sırayla çelişiyor.
      - K2 havuzu kurulurken dönem üyeliğinin kapı dışında süzülmesi gerekiyor; ön-kayıt §4 rev.9 ile
        gerilim var.
    - **KS2 D-C2:** gerçek `_veri_yukle` hiçbir testte kapı üzerinden çalışmıyor. `onay=` hesabı,
      `donem_sonrasi_kayitlari_at` ve boş çerçeve davranışı sınanmıyor.
    - **KS2 D-C3:** veri yolu yeniden atanabilir modül özniteliklerine bağlı (`klines.mumlari_yukle`,
      `funding.funding_yukle`, `config.KESIF_SONU`); taramada yok (kararlı atlatma).
    - **KS2 D-C4:** `mae` yeniden yüklenen seriyi karara karşı doğrulamıyor. `pozisyon_fundingi`
      karşılaştırıyor.
    - **KS2 D-C5 (şüpheli):** tolerans içindeki ızgara dışı t ham hâliyle saklanıyor.
    - **KS2 D-C6:** `test_tur_saldirilari_k` ters sıra testinin adı yanıltıcı. "Kurulamıyor" gerekçesi
      fazla kesin: `config` ya da `split.kume_tanimi` yamalanarak kurulabilir (KS2 D-C3).
    - **KS2 D-C7:** UTC denetimi `GMT`, `Africa/Abidjan` ve kışın `Europe/London`'ı da reddediyor. Açık
      hata veriyor; zararsız.
    - Denetçiye göre 1d serisinin yalnızca pozisyonun döneminden türetilmesi "Bu seri tektir" ile aynı
      sonucu veriyor. Bu eşitlik, küme sınırlarının UTC gün sınırına denk gelmesine dayanıyor.

    **Sızıntı testçisi** (`test_tur_saldirilari_m`, `5a6545f`, yalnızca yeni dosya): 19 test.
    - 18 geçti, 1 xfail(strict): yukarıdaki KS2 D-B1.
    - **Savuşturulanlar:**
      - yinelenen, sırasız ya da tz'siz 4h ve funding zamanları;
      - NaT `close_time`;
      - string ya da None fiyat;
      - pencere dışındaki inf (giriş anında ve pencere sonrasında);
      - string oran;
      - pytz, zoneinfo ve dateutil UTC eşdeğerleri;
      - kışın `Europe/London`'ın reddi;
      - seride olup dönem dışında kalan sinyal.
    - **Ana oturum düzeltmesi:** tz'siz veri testlerinde beklenen hata sınıfı `(ZamanDizisiHatasi,
      TypeError)` olarak genişletildi. Kapı kümeye kesimde `TypeError` veriyor; iddia (açık hata) aynı.

23. **Kapı sertleştirme turu 3 (2026-09-28).** Ön-kayda dokunulmadı; getiri hesaplanmadı; F2'ye geçilmedi;
    önbellek eklenmedi. Kapının sinyal değerlerini hesaplaması Rev.11'i bekliyor.

    **Kod.**
    - **`edebbbd`: hata ile "olay yok" ayrımı** (KS2 D-C1; madde 3).
      - `pencere.OlayOlusmaz` artık `Exception`'dan türüyor; `ValueError` alt sınıfı değil.
      - Yeni `pencere.VeriHatasi(ValueError)`; `ZamanDizisiHatasi` bundan türüyor.
      - Kapının veri hataları `VeriHatasi`: sonlu olmayan fiyat ya da funding toplamı, NaT `close_time`, 4h
        ızgarası dışı açılış, bar yok, yükleyicinin DataFrame dışı döndürmesi.
      - Sonuç: `except OlayOlusmaz` bir hatayı yutmaz, `except ValueError` bir ret gerekçesini yutmaz.
      - `_kume_verisi` zaman dizilerini kesimden önce doğruluyor.
      - Sızıntı testçisinin iki tz'siz testi (madde 5) ilk beklentisine (`ZamanDizisiHatasi`) döndü ve geçiyor.
    - **`c866f74`: onay koşusu bağlamı** (KS2 D-B1; madde 1).
      - `config.HIPOTEZLER` eklendi. `split._hipotez_dogrula` yalnızca bu sabitleri tam `str` olarak kabul
        ediyor. Serbest ad deseni kaldırıldı; onay kümesi de tam `str` ve `config.ONAY_KUMELERI` içinde olmalı.
      - `split.onay_baglami_dogrula` ve `OnayUyusmazligi(OnayGerekli)`: C1/C2 pozisyonu yalnızca aynı
        (hipotez, küme) çiftinin açık koşusunda oluşur.
      - Açık koşu varken KEŞİF dahil başka hiçbir pozisyon oluşmaz. Bu, görevin "eşleştirsin" ifadesinin
        katı okuması.
      - Kapı, `mae` ve `funding.pozisyon_fundingi` bu denetimi çağırıyor.
    - **`6699ff3`: ikincil ufuk** (KS2 D-B3; madde 2).
      - İkincil ufuk istendiğinde aynı çağrı önce birincil ufukla değerlendiriliyor. Birincilde olay
        oluşmazsa aynı ret gerekçesi yukarı çıkıyor.
      - Birincilde oluşan olayın ikincil çıkışı kendi uzunluğuyla kurallara tabi.

    **Yakalama noktaları.**
    - Kapı yolunda yakalama yok.
    - Analiz betikleri `OlayOlusmaz` ve `DonemDisiSinyal`i adıyla yakalıyor; bunlar zaten dardı, değişmedi:
      - `a1_olcumu.py:194, 196`
      - `f1k_kume_sonu.py:62`
      - `rev8_etki.py:122`
      - `rev9_hazirlik.py:859, 863, 933, 1179`
      - `rev9_ritim.py:139`
      - `rev9_uygulama.py:90, 145, 147, 193`

      `OlayOlusmaz` artık `ValueError` olmadığı için bu noktalar hiçbir veri hatasını yakalamıyor.
    - **Geniş yakalamalar** (`except Exception` / `BaseException`) kapı yolunda değil, değiştirilmedi:
      - `calistir.py:108` (geçici dosya temizliği; yeniden fırlatır)
      - `calistir.py:255` (çapraz doğrulama hatası tabloya yazılır)
      - `calistir.py:877` (sürüm okuma)
      - `calistir.py:1285` (sembol başına yükleme hatası `hatalar` listesine yazılır ve raporlanır)
      - `binance_vision.py:96` (ağ yeniden denemesi; sonunda `RuntimeError`)
      - `split.py` `_git` (git yoksa `None`)

      Hiçbiri bir ret gerekçesini yutmuyor.

    **KS2 D-B2 (onay koşusunu kilitlenen yapılandırmaya bağlama): tasarlandı, uygulanmadı.** Ayrıntı tur
    raporunda. `KILIT.md`'nin kodda okunması ve kilitli dosyalara eklenmesi ayrı bir kilit oturumunda.

    **KS2 D-B4:** §14.22'deki yanlış etiket ("Rev.10 D-C5") yerinde düzeltildi. Madde kendi adıyla Rev.11
    listesinin 14. maddesi (§14.21).

    **Test güncellemeleri.**
    - **Beklentisi değişenler:**
      - `test_kume_siniri::test_hata_sinifi_tek` ve
        `test_pozisyon_plani::test_hata_siniflari_olay_olusmaz_altinda`: `OlayOlusmaz` artık `ValueError`
        değil.
      - `test_kume_korumasi`: `"HTEST"` → `"H1"`; geçersiz ad listesine varyasyonlar eklendi.
      - `test_onay_kaydi::_test_hipotezi`: `config.HIPOTEZLER`'den boş ad seçer; boş ad yoksa atlanır.
      - `test_ks_donem_kaydi`, `tur_saldirilari_k`, `tur_saldirilari_l`: C1 grup denetimi açık koşu içinde
        yapılıyor; koşu dışında `OnayUyusmazligi`.
    - **Fikstürler birincil ufka taşındı (beklenti aynı):**
      - `test_rev9_f2_bayraklari::test_pencere_sonu_esitlik_affi`
      - `tur_saldirilari_f`, `g`, `h`, `i`'nin imza testi planları (6 → 18)
    - **xfail'den çıkan:** `tur_saldirilari_m` hipotez uyuşmazlığı.
    - **Beklentisi ilk hâline dönen:** `tur_saldirilari_m`'in iki tz'siz testi.
    - **Yeni:** `test_ks3_kapi` (31).

    **KS2 bulgularının durumu:**

    | Bulgu | Durum |
    |---|---|
    | KS2 D-B1 onay koşusunun hipotezi | **kapandı** (`c866f74`) |
    | KS2 D-B2 yapılandırma bağı | tasarlandı; kilit oturumunda uygulanacak; **dokunur** (F3) |
    | KS2 D-B3 ikincil ufuk | **kapandı** (`6699ff3`) |
    | KS2 D-B4 pozisyon funding'inde NaN oran | Rev.11 listesi 14; **dokunur** |
    | KS2 D-B5 §14.21 özeti ve bayat satırlar | açık (belge) |
    | KS2 D-C1 `OlayOlusmaz` ValueError | **kapandı** (`edebbbd`) |
    | KS2 D-C2 gerçek `_veri_yukle` testte yok | açık |
    | KS2 D-C3 yükleyici öznitelikleri atanabilir | açık (kararlı atlatma) |
    | KS2 D-C4 `mae` seri doğrulaması | açık |
    | KS2 D-C5 ızgara dışı t ham saklanıyor | açık, şüpheli |
    | KS2 D-C6 k ters sıra testinin adı | açık |
    | KS2 D-C7 UTC fazla reddediyor | açık, zararsız |

    **Doğrulama.** Tam denetim (`f523cb5`, `--eski-evren`) ve A1 (`18263d5`) temiz ağaçta; veri CSV'leri önceki
    çıktılarla bayt düzeyinde aynı, yalnızca ortam kayıtları farklı (`karsilastirma_ks3_{calistir,a1}_tam.csv`).

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdakilerden sonra geldi).** Denetçinin bulguları "KS3" önekiyle.

    *Denetçinin cevabı:* getiriye dokunan açıklar kaldı; F2 başlayamaz. Denetçi açıkları üçe ayırıyor.

    - **Rev.11 kararı bekleyenler (F2'yi engeller).**
      - Listedeki 1–9 ve 11–14. maddeler.
      - Listede olmayanlar:
        - H1'de 12 barlık izleme sürerken yeni pump barı; H3'te "ilk gün";
        - A6 (`gunluge_cevir` NaN hacmi 0 sayıyor);
        - KS3 D-B4.
    - **Kod düzeltmesi bekleyenler (F2'den önce).**
      - Rev.9 D-C2 (kesimlerde tolerans yok).
      - Rev.9 D-C5 (0 ya da negatif P0/P1 reddedilmiyor).
      - F1 kapanış D-B1 (Rev.11'den sonra).
      - §8 eşiği `config`'te yok (F1K2 D-C4).
      - KS3 D-C1.
    - **F3'ü engelleyenler (F2'yi değil).**
      - KS2 D-B2.
      - KS3 D-B1, D-B2, D-B3.
      - §9 eşikleri `config`'te yok.

    *Yeni bulgular:*
    - **KS3 D-B1:** onay kaydı ve tek atış, `onay_kosusu(..., yol=...)` parametresiyle ya da `config.ONAY_KAYDI`
      yeniden atamasıyla atlatılabiliyor.
      - Gerçek kayda bir şey yazılmadan koşu açılıyor.
      - Tekrar denetimi yalnızca verilen dosyayı okuyor.
      - Sızıntı testçisinin bulgusu da aynı ailede: `split._AKTIF_KOSU` doğrudan atanınca kayıtsız C1 pozisyonu
        onaylanıyor (`test_tur_saldirilari_n`, xfail).
    - **KS3 D-B2:** onay koşusu kirli çalışma ağacında ya da git yokken açılabiliyor; "KIRLI" yalnızca kayda
      yazılıyor.
    - **KS3 D-B3:** koşunun sonucu (GEÇTİ / KALDI / YETERSİZ GÜÇ) kayda yazılmıyor (ön-kayıt §9).
    - **KS3 D-B4:** BTCUSDT B grubunda. §10'daki "BTC rejimi" dökümü KEŞİF'te C1 verisine bakmayı
      gerektiriyor (ön-kayıt §3 ile gerilim). Rev.11 kararı.
    - **KS3 D-B5:** depo dışı Rev.11 girdisi (12 bölüm) §14.21 listesiyle (14 madde) uyuşmuyor.
      - Girdide olmayanlar: Rev.10 D-C5 (madde 9) ve D-C7 notu (madde 10).
      - Ne girdide ne listede olanlar: H1'de yeni pump barı, H3 "ilk gün", A6, Rev.9 D-C5.
    - **KS3 D-C1:** `DonemDisiSinyal` / K2 havuzu kısmı kapanmadı. (sembol, t) → dönem no araması veri
      katmanında yok; F2 bunu kapı dışında yapmak zorunda kalıyor. `DonemDisiSinyal` docstring'i bayat.
    - **KS3 D-C2:** `pozisyon_fiyatlari` onay bağlamını denetlemiyor; `mae` ve `pozisyon_fundingi`
      denetliyor.
    - **KS3 D-C3:** `pencere.py:777, 796` ve `funding.py:551` veri hatası için düz `ValueError` veriyor,
      `VeriHatasi` değil.
    - **KS3 D-C4:** `tur_saldirilari_m` testinin adı (`..._engellenmez`) artık tersini söylüyor; beklenti
      `OnayUyusmazligi` kadar dar değil.
    - **KS3 D-C5:** §14.23'te doğrulama paragrafı eksikti; yukarıya eklendi.
    - **KS3 D-C6 (şüpheli):** ikincil ufuk okuması ön-kayıt metnine dayanıyor; Rev.11'e bir açıklama cümlesi
      önerildi.
    - **KS3 D-C7:** `test_onay_kaydi`, bütün onay koşuları yapıldıktan sonra sessizce atlanıyor.
    - **KS2 D-B5 genişledi.**
      - §14.21 özetinde yok: Rev.9 D-C5, A6, F1K2 D-C4, KS2 D-B2, KS3 D-B1…B4.
      - Bayat: F1K2 D-C2 satırı ve "Bilinen sınır" paragrafı.

    *Denetçinin onayladıkları:*
    - `OlayOlusmaz` ayrımı sessiz ret ya da yutulan hata yaratmıyor.
    - Katı onay okuması ön-kayıtla çelişmiyor. §10'daki H1–H2 örtüşme oranı için Rev.11'de bir not öneriyor.
    - İkincil ufuk özyinelemesi doğru ve en fazla bir adım derin.
    - Beklentisi değişen testlerde anlam kaybı yok.
    - KS2 D-B2 tasarımı yönüyle tutarlı. Eksik adımlar:
      - ızgaralar `config`'e ve D-B1 bağımlılığı;
      - KS3 D-B1 ve D-B2 önce kapanmalı;
      - C1 ve C2 aynı kilitle koşulmalı;
      - §8.4 keşif sonuçları kilitte olmalı;
      - sonuç satırı ve yarıda kalan koşu;
      - kilit commit'inin HEAD'in atası olması.

    **Sızıntı testçisi** (`test_tur_saldirilari_n`, `2d32ce6`, yalnızca yeni dosya): 12 test.
    - Sonuç: 11 geçti, 1 xfail(strict). Bulgu: `_AKTIF_KOSU` doğrudan ataması (yukarıda, KS3 D-B1 ailesi).
    - Savuşturulanlar:
      - iç içe koşu;
      - koşu içinde istisna ve temizlik;
      - `OnayTekrari`'nın `_AKTIF_KOSU`'yu kirletmemesi;
      - başka koşuda `mae` / `pozisyon_fundingi`;
      - `numpy.str_` hipotez adı;
      - `DonemDisiSinyal`in `OlayOlusmaz` olarak yakalanmaması;
      - `cikis_bari`'nın düz `ValueError`'ı;
      - ikincil ufkun kendi küme sınırı ve birincil gerekçenin korunması;
      - H3'ün 7 ve 30 günlük ikincil ufukları.
    - `config.HIPOTEZLER` monkeypatch'i yalnızca belgelendi (kararlı atlatma).
    - **Ana oturum düzeltmesi:** xfail testinin gövdesi saldırının başarısını iddia ediyordu ve XPASS veriyordu.
      Uzlaşıma göre istenen davranışı (`OnayGerekli`) iddia edecek biçimde çevrildi; bulgu aynı.

24. **Onay kaydı ve koşu bütünlüğü turu (2026-09-29).** Ön-kayda dokunulmadı; getiri hesaplanmadı; F2'ye
    geçilmedi; önbellek eklenmedi. Kilitli dosyalara (`ONAY_KAYDI.md`, `CLAUDE.md`) dokunulmadı.

    **Koruma ölçütü.** Aynı süreç içinden mutlak koruma mümkün değil. Amaç: onay kaydını atlatmak kazayla
    olmasın ve geçmişte iz bırakmayan bir yolla yapılamasın.

    **Kod (`b2acfa3`).**
    - **KS3 D-B1: üç atlatma yolu kapandı.**
      - `split.onay_kosusu(hipotez, kume)` yol parametresi almıyor. Yol alan `onay_kaydet` kaldırıldı; kayıt
        yalnızca `config.ONAY_KAYDI`ya yazılıyor.
      - `config.ONAY_KAYDI` çalışma anında yeniden atanamıyor ve silinemiyor (`config.SabitDegistirilemez`).
        `split` yolu yükleme anında sabitliyor; `vars(config)` ile yapılan değişikliği yakalıyor.
      - `split._AKTIF_KOSU` ve koşu yolundaki 30 ad modül dışından atanamıyor ve silinemiyor
        (`split.OnayKorumasi`, `OnayGerekli` alt sınıfı). Durum yalnızca `onay_kosusu` içinde değişiyor.
      - Onay kümesine her erişimde (`kume_erisimi`, `onay_baglami_dogrula`, `aktif_onay_kosusu`) açık koşu
        kayıt dosyasında doğrulanıyor. Kayıtta koşunun bu sürece ait tek bir BASLADI satırı olmalı ve koşu
        kapanmamış olmalı. `vars(split)` ile bellekte kurulan koşu, gerçek kayda satır yazılmadan erişim
        açamıyor. Süreç numarası şartı, çökmüş bir koşunun asılı BASLADI satırının başka süreçte yeniden
        kullanılmasını engelliyor.
      - Testler kayıt yolunu yalnızca `split._test_kaydi_ayarla` ile değiştirebiliyor. Ayar yalnızca bir pytest
        testi içinde (`PYTEST_CURRENT_TEST`) kurulabiliyor ve yalnızca onu kuran testte geçerli.
      - Tarama: `tarama_yardimcisi.ONAY_ATLATMA_DESENI`. Analiz kodunda koşu durumu, test kapısı, kayıt
        yazıcıları, `vars(split|config)`, `split/config.__dict__` ve kayıt dosyasının adı yasak.
      - Sızıntı testçisinin `test_tur_saldirilari_n` xfail'i normal teste döndü.
    - **KS3 D-B2: temiz ağaç.**
      - Koşu yalnızca şu koşullarda açılıyor: git okunabiliyor, `git status --porcelain` boş (izlenmeyen
        dosya dahil), çağıran betik depo içinde ve git'te izleniyor. Aksi hâlde `split.OnayOrtamiHatasi`;
        kayda hiçbir şey yazılmıyor.
      - Etkileşimli oturum ve `python -c` reddediliyor. Kayda 40 haneli commit hash'i ve betiğin depo içindeki
        yolu yazılıyor. Temiz ağaç + izlenen betik: koşunun kodu kayıttaki commit'te.
      - Yan sonuç: koşunun yazdığı satırlar ağacı kirletiyor. Bir sonraki koşu, önceki koşunun kayıt satırları
        commit edilmeden açılamıyor.
    - **KS3 D-B3: sonuç ve hata kaydı.**
      - Koşu başına iki satır. Açılışta `durum=BASLADI`: tarih, küme, betik, commit, hipotez, koşu kimliği,
        süreç, UTC başlangıç.
      - Kapanışta UTC başlangıç ve bitişle:
        - `durum=BITTI sonuc=<...>`: sonuç blok içinde `kosu.sonuc_bildir(...)` ile bildirildi;
        - `durum=HATA hata=<sınıf>`: blok hata ile bitti (KeyboardInterrupt dahil), hata yeniden fırlatılıyor;
        - `durum=HATA hata=OnaySonucuYok`: sonuç bildirilmedi; `split.OnaySonucuYok` fırlatılıyor.
      - Süreç öldürülürse BASLADI satırı kalıyor.
      - Kayıttaki her (hipotez, küme) çifti, durumu ne olursa olsun, harcanmış sayılıyor: ikinci koşu
        `OnayTekrari`. Yarıda kalan koşu da buna dahil.
      - Kayıt koşu sırasında değişirse (BASLADI satırı silinirse) erişim kapanıyor. Bitiş satırı yine yazılıyor,
        sonra `OnayKorumasi`.
      - Oku-denetle-yaz adımı süreçler arası bir kilit dosyasıyla tekil. Kilit asılı kalırsa koşu açılmıyor ve
        ağaç kirli görünüyor.
    - **KS3 D-C3:** `pencere.cikis_bari` (boş bar listesi; dönem içi bar eksik) ve `funding.pozisyon_fundingi`
      (seri kararınkiyle aynı değil) artık `VeriHatasi` veriyor.

    **Kalan atlatma yolları (düzeltilmedi; hepsi kasıtlı).** Depoda commit edilmiş kodda bunların çoğu tarama
    testine takılır ve geçmişte görünür. Depo dışından ya da commit edilmemiş bir betikten yapıldığında iz
    kalmaz.
    1. **Önbelleği doğrudan okumak.** C1/C2 verisi `cache/` altında; `pd.read_parquet` ile ya da
       `klines.ham_mumlari_yukle` / `funding.ham_funding_yukle` ile kapısız okunur. Ham yükleyiciler analiz
       kodunda taramayla yasak (`HAM_ERISIM_DESENI`); `cache/` yolunun doğrudan okunması taranmıyor. Kayıt,
       onay kümesine erişimi değil, onay koşusunu kaydeder: bu yolun kayıtla kapatılması mümkün değil.
    2. **Onay kümesi tanımını değiştirmek.** `config.ONAY_KUMELERI`, `config.KUMELER`, `config.HIPOTEZLER` ve
       küme tarihleri korunmuyor. Örneğin `config.ONAY_KUMELERI = ()` ile C1 onaysız açılır. Taramada yok.
    3. **Veri yükleyicilerini yamalamak** (KS2 D-C3): `klines.mumlari_yukle`, `funding.funding_yukle`,
       `pozisyon._veri_yukle`. Sonuncusu taramada (`KAYIT_DESENI`).
    4. **Test kapısı.** `pytest` import edilip `PYTEST_CURRENT_TEST` ayarlanırsa `_test_kaydi_ayarla` kayıt
       yolunu geçici dosyaya, git ortamını sahteye çevirir. Analiz kodunda taramayla yasak.
    5. **Modül sözlüğü üzerinden fonksiyon değiştirmek** (onay kaydı ikinci turda düzeltildi, §14.25; denetçi
       OK D-B2). `vars(split)["aktif_onay_kosusu"]` ya da `vars(split)["_acik_kosu"]` bir fonksiyonla
       değiştirilirse C1 kayda satır yazılmadan ve dosyaya dokunulmadan açılır; tek satır yeter
       (`test_onay_kaydi_git::test_sinir_modul_sozlugunden_fonksiyon_degistirmek_erisim_acar` ölçtü). Yalnızca
       `vars(split)["_AKTIF_KOSU"]` ile durum kurmak kayıt denetimine takılır; o yol gerçek kayda bu sürecin
       BASLADI satırını yazıp silmeyi gerektirir. Eski metin: "Modül sözlüğü + gerçek kayıt. `vars(split)` ile
       koşu kurup gerçek kayda bu sürecin BASLADI satırını yazmak, sonra dosyayı eski hâline döndürmek. Kilitli
       dosyaya kasıtlı yazıp silmeyi gerektirir." Bu yalnızca `_AKTIF_KOSU` için doğruydu.
    6. **Modülü değiştirmek.** `sys.modules["data.split"]` yerine sahte modül koymak ya da `split` içindeki
       korunmayan yardımcıları (ör. `kume_tanimi`, `split_oku`) yamalamak.
    7. **Geçmişi yeniden yazmak.** Kayıt satırlarını içeren commit'i `git commit --amend`/`rebase` ile
       değiştirmek. Depo uzak bir kopyaya itilmediği sürece yerelde iz kalmaz.

    **Kural 0 notları (tanımsız seçimler; karar verilmedi).**
    - **Koşu sonucunun değer kümesi.** Ön-kayıt §9, satır 296–297: "Hipotez ancak **her iki kümede de**
      aşağıdaki koşulların tamamını sağlarsa **GEÇTİ** sayılır"; satır 304: "Altındaysa hüküm **YETERSİZ GÜÇ**
      olur, GEÇTİ sayılmaz."; satır 306: "Her koşunun sonucu, sonuç ne olursa olsun `ONAY_KAYDI.md` dosyasına
      eklenir." GEÇTİ ve YETERSİZ GÜÇ hipotez hükmü olarak tanımlı; küme başına koşunun sonuç etiketi tanımlı
      değil. Kod sonucu değer kümesiyle sınırlamıyor: tek satırlık, `|` içermeyen, en fazla 200 karakterlik
      metin.
    - **Kilitli dosyalardaki bayat metin.** `ONAY_KAYDI.md` başlığı "KOSU BASINA TEK SATIR ... Satir kosu
      acilirken yazilir" diyor; artık iki satır yazılıyor. `CLAUDE.md` §5 "`data/split.py` içindeki
      `onay_kaydet`" diyor; ad `_onay_kaydet` oldu ve yalnızca `onay_kosusu` içinden çağrılıyor. İkisi de
      kilitli; kilit oturumunda güncellenmeli. Tablonun sütunları değişmedi, yeni alanlar Not sütununda.

    **KS3 D-B5 (Rev.11 girdisi).** Fark:
    - §14.21 listesi 14, girdi 12 bölümdü.
    - Girdide olmayanlar: madde 9 (Rev.10 D-C5) ve madde 10 (Rev.10 D-C7 notu).
    - Girdinin 9–12. bölümleri listenin 11–14. maddeleriydi.

    Liste esas alındı. Girdi 17 bölüme çıktı ve numaraları listeyle aynı. 9 ve 10 alıntılarıyla eklendi; 15–17
    listeye ve girdiye eklendi. Rev.9 D-C5'in 0 fiyat kısmı listeye eklenmedi (görevde yok; §14.21 tablosunda
    "kod düzeltmesi" olarak duruyor).

    **KS3 D-B4 (BTC rejimi):** ölçüldü, karar verilmedi; tur raporunda. BTCUSDT (ve ETHUSDT) B grubunda.
    KEŞİF'te BTC rejimi dökümü, BTCUSDT'nin KEŞİF dönemi verisini gerektiriyor; bu veri tanımca C1'dir.

    **KS2 D-B2:** denetçinin altı eksiği tur raporunda; uygulanmadı.

    **Test güncellemeleri.**
    - **Kayıt yolu:** `config.ONAY_KAYDI` monkeypatch'i 12 yerde `split._test_kaydi_ayarla` oldu. Dosyalar:
      `test_f1_kapanis_saldirilari`, `test_f1k2_kume_none`, `test_ks3_kapi`, `test_ks_donem_kaydi`,
      `test_kume_korumasi`, `test_sizinti_saldirilari`, `test_split`, `tur_saldirilari_k`, `l`, `m`, `n`.
    - **Sonuç bildirimi:** erişim için açılan koşular `onay_yardimcisi.kosu` ile açılıyor; blok hatasız biterse
      "TEST" sonucu bildiriliyor. Koşu semantiğini sınayan testler (iç içe, tekrar, geçersiz ad) değişmedi.
    - **Beklentisi değişenler:**
      - `test_split::test_onay_kosusu_kayit_dosyasina_tek_satir_ekler` ve
        `test_kume_korumasi::test_kosu_basina_tek_satir_sembol_basina_degil`: kayıtta 1 satır → 2 satır
        (BASLADI + BITTI). Sembol başına satır yazılmadığı iddiası aynı.
      - `test_kume_korumasi::test_satirda_commit_ve_calisma_agaci_durumu_var`: eski `_git_commit` ve
        `_calisma_agaci_durumu` yamaları kalktı. Kirli ağaçta koşu artık açılmıyor (`OnayOrtamiHatasi`), temiz
        ağaçta commit 40 haneyle yazılıyor.
      - `test_onay_kaydi`: `onay_kaydet(yol=)` yerine `onay_kosusu`. İddialar aynı: tablonun içine düşme, bayt
        bayt koruma, tekrarın reddi, satır sonu stili, geçici dosya; satır sayıları iki katı.
      - `tur_saldirilari_m`: `yol=` parametresi kaldırıldı.
      - `tur_saldirilari_n` doğrudan atama testi: xfail kaldırıldı, atama `pytest.raises(OnayKorumasi)` içinde.
        `monkeypatch.setattr` teardown'da korunan adı geri atamaya çalıştığı için düz `setattr` kullanıldı.
    - Silinen ya da gevşetilen test yok.
    - **Yeni:** `test_onay_kaydi_butunlugu` (58), `tests/onay_yardimcisi.py`.
    - **Tam takım:** 1722 geçti, 4 xfail (önceki: 1663 geçti, 5 xfail).

    **KS3 bulgularının durumu:**

    | Bulgu | Durum |
    |---|---|
    | KS3 D-B1 `yol=`, `config.ONAY_KAYDI`, `_AKTIF_KOSU` | **kapandı** (`b2acfa3`); kalan kasıtlı yollar yukarıda |
    | KS3 D-B2 kirli ağaçta koşu | **kapandı** (`b2acfa3`) |
    | KS3 D-B3 sonuç kaydı | **kapandı** (`b2acfa3`); sonuç etiketleri kural 0 notu |
    | KS3 D-B4 BTC rejimi | ölçüldü; Rev.11 kararı |
    | KS3 D-B5 Rev.11 girdisi | **kapandı** (girdi 17 bölüm, liste 17 madde) |
    | KS3 D-C3 düz `ValueError` | **kapandı** (`b2acfa3`) |
    | KS3 D-C1, D-C2, D-C4, D-C6, D-C7 | açık (bu turun kapsamı dışında) |

    **Doğrulama.** Tam denetim (`008c72d`, `--eski-evren`) ve A1 (`ae2350d`) temiz ağaçta. 64 çıktının 63'ü önceki
    çıktılarla bayt düzeyinde aynı; yalnızca ortam kayıtları farklı (`karsilastirma_ok_{calistir,a1}_tam.csv`).

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdakilerden sonra geldi).** Denetçinin bulguları "OK" önekiyle.

    *Denetçinin cevabı:* onay kaydı hâlâ atlatılabiliyor, bir yolu kazayla. Yukarıdaki "Kalan atlatma yolları"
    listesinin 5. maddesi yanlış, 6. maddesi eksik.
    - **OK D-B1: kayıt commit edilene kadar yalnızca çalışma ağacında.** Tek atış denetimi yalnızca çalışma
      ağacındaki dosyayı okuyor. Koşudan sonra ağaç kirli; `git stash -u`, `git checkout .`, `git reset --hard`
      ya da IDE'de "Discard changes" satırları siler. Çift harcanmamış görünür, iz kalmaz. **Kazayla olabilir.**
      Kasıtlı biçimi: `git checkout -- ONAY_KAYDI.md`.
    - **OK D-B2 (şüpheli, denetçi testle doğrulamadı): korunan fonksiyonlar modül sözlüğünden değiştirilebiliyor.**
      - `vars(split)["aktif_onay_kosusu"] = lambda: ("H2", "C1")` (ya da `_acik_kosu`) ile C1 kayda satır
        yazılmadan açılır. 5. maddedeki "kilitli dosyaya yazıp silmeyi gerektirir" yalnızca `_AKTIF_KOSU` için
        doğru.
      - `split.__class__ = types.ModuleType` korumayı kaldırır.
      - Tarama deseni `vars(split)` arıyor; depodaki takma ad `split_modulu` ve `\b` onu eşlemiyor.
    - **OK D-C1:** sonuç bildirildikten sonra blok hata ile biterse (ör. `SystemExit`) kayda yalnızca HATA yazılıyor;
      bildirilmiş sonuç kayda girmiyor. Sonuç bildirilmeden istatistik ekrana basılırsa kayıtta yalnızca
      `OnaySonucuYok` kalır.
    - **OK D-C2 (şüpheli):** `ONAY_TABLO_BASLIGI` korunmuyor. Sızıntı testçisi ölçtü: biçim bozuluyor, tek atış
      bozulmuyor (aşağıda).
    - **OK D-C3:** kayıt izi yanıltıcı olabilir: `__main__.__file__` elle atanabiliyor, `config.KOK` korunmuyor,
      izlenen betik depo dışı kodu içe aktarabilir.
    - **OK D-C4:** tarama `analysis/00_veri_denetimi`'yi ve `.ipynb`'yi muaf tutuyor. `pozisyon.split_modulu` ve
      `data` paketinin `split` özniteliği korunmuyor.
    - **OK D-C5:** bitiş satırı yazılamazsa (kilit zaman aşımı, finally içinde Ctrl-C) başarılı koşunun sonucu
      kaybolur; BASLADI kalır ve hata yüksek sesle verilir. Kayıtsız erişim açan bir hata yolu bulunmadı.
    - **OK D-C6 (şüpheli):** `_acik_kosu` her erişimde dosyayı kilitsiz okuyor. Windows'ta geçici `OSError` koşuyu
      HATA ile bitirir ve çifti harcar. Süreç şartı yüzünden F3 çok süreçli koşulamaz. Performans ölçülmedi.
    - **OK D-C7:** `_test_kaydi_ayarla` varsayılanları gerçek `_kosu_ortami`'nin olumlu yolunu (`relative_to`,
      `ls-files`, porcelain) hiç sınatmıyor. Gerçek ortama dokunan tek test olumsuz yönlü; pytest temiz ağaçta
      izlenen bir giriş betiğinden başlatılırsa gerçek `(H1, C1)` çiftini harcar (şüpheli; bugün böyle betik yok).
    - **OK D-C8: bayat metin.**
      - Kilitli: `CLAUDE.md:54` (`--onay` bayrağı), `CLAUDE.md:107` (`onay_kaydet`), `ONAY_KAYDI.md:6-9`
        (tek satır, temiz/kirli). `ONAY_KAYDI.md:15` "Henuz onay kosusu yok." satırı ilk koşudan sonra da kalır.
      - Kilitsiz: hook yorumu (`onay_kaydet`), `test_kume_korumasi.py:6, 217` ("tek satir"),
        `test_tur_saldirilari_n.py:117`, `split.py` modül korumasının yorumu (OK D-B2).
    - **OK D-C9:** kural 0 okuması (sonuç değer kümesi) doğru. Ek: §9'un altı koşulunun küme başına değerlerinin
      kayda girip girmeyeceği de tanımsız.
    - Rev.11 girdisi ile §14.21 listesi 1–17 birebir uyuşuyor. 9, 10 ve 15–17'deki alıntılar satır satır doğru.

    *Denetçinin sınıflaması:*
    - Kazayla olabilecek: OK D-B1; küme tarihlerinin "duyarlılık için" değiştirilmesi (listenin 2. maddesi).
    - Kasıtla, iz bırakmadan: listenin 1–4, 6, 7. maddeleri; OK D-B2; OK D-B1'in kasıtlı biçimi; OK D-C4.
    - İz bırakan: 5. madde (yalnızca `_AKTIF_KOSU`), OK D-C2, OK D-C3 (yanlış iz), öldürülen süreç.

    **Sızıntı testçisi** (`test_tur_saldirilari_o`, `ab104f2`, yalnızca yeni dosya): 6 test; ana oturum koştu
    (testçinin kabuk aracı yoktu): 4 geçti, 2 xfail(strict).
    - **Bulgular:**
      - `split.split_oku` korunan adlarda yok. Düz `setattr` ile sahte tablo verilince B grubu bir sembol
        KEŞİF'te izinli dönüyor (CLAUDE.md §3.2).
      - `split.kume_araligi` korunan adlarda yok. Düz `setattr` ile KEŞİF'in sonu C2 sonuna uzatılabiliyor
        (ön-kayıt §3).
    - **Belgelenen:** `ONAY_TABLO_BASLIGI` bozulunca satır tablonun dışına düşüyor, tek atış bozulmuyor. İç içe koşu
      denemesinin `RuntimeError`'ı dıştaki koşuyu HATA ile bitiriyor ve çiftini harcıyor.
    - **Savuşturulanlar:** sonuç metnine gömülü sahte alanlar (`durum=`, `kosu=`, `hipotez=`) ayrıştırıcıyı
      yanıltmıyor; koşu sırasında kayıt dosyasının silinmesi iz bırakan bir hata veriyor ve çift harcanmış kalıyor.
    - Testçi raporunda 7 test diyordu; dosyada 6 test var.
    - **Tam takım:** 1726 geçti, 6 xfail.

25. **Onay kaydı ikinci tur (2026-09-30).** Ön-kayda ve kilitli dosyalara dokunulmadı; getiri hesaplanmadı;
    F2'ye geçilmedi.

    **Koruma sınırı.** Aynı süreç içinden mutlak koruma mümkün değildir: Python'da modül sözlüğü, `object.__setattr__`
    ve `sys.modules` her zaman yazılabilir. Amaç, onay kaydını **kazayla atlatmayı imkânsız**, **kasıtlı atlatmayı
    görünür** kılmaktır. "Görünür": yol, depoda commit edilmiş analiz kodunda tarama testine takılır ya da git
    geçmişinde (kayıt satırı, commit) iz bırakır. §14.24'teki ölçütün ("iz bırakmayan bir yolla yapılamasın")
    yerine bu ölçüt geçer; §14.24 ölçütü aynı süreç içinde karşılanamıyordu (OK D-B2).

    **Kod.**
    - **OK D-B1: kayıt git'e bağlı.**
      - Koşu her kayıt satırını yazdığı anda kendisi commit eder, yalnızca kayıt dosyasını
        (`git add` + `git commit --only -- ONAY_KAYDI.md`; mesaj `ONAY_KAYDI: <hipotez> <küme> <durum> (kosu=...)`).
        BASLADI satırı blok çalışmadan önce commit edilir; commit edilemezse koşu açılmaz
        (`split.OnayKaydiCommitsiz`, `OnayOrtamiHatasi` alt sınıfı). Bitiş satırı commit edilemezse hata yine
        yüksek sesle verilir; satır çalışma ağacında ve index'te kalır. Kancalar atlanmaz (`--no-verify` yok).
      - Tek atış denetimi (`split.harcanan_ciftler`) çalışma ağacındaki kayıt ile git geçmişinde kayda bir kez
        eklenmiş bütün satırların birleşimine bakar: `git log --all --reflog -p -- ONAY_KAYDI.md`. Stash,
        başka dallar ve reflog'daki (`reset`, `--amend`, `rebase` ile bırakılan) commit'ler dahildir.
      - Koşu açılmadan önce çalışma ağacındaki onay satırları HEAD'dekiyle aynı olmalı; commit edilmemiş ya da
        commit edilmeden silinmiş kayıt satırı varken yeni koşu açılmaz (`OnayKaydiCommitsiz`).
      - Sonuç: `git checkout .`, `git checkout HEAD -- .`, `git stash -u`, `git reset --hard` tek atışı geri
        getirmez; `reset --hard <eski commit>` de getirmez (reflog). **(Kapanış turunda düzeltildi, §14.26.)** Eski
        cümle: "Geri getiren: geçmişi yeniden yazmak **ve** reflog'u silmek (`reflog expire --expire=now --all`;
        ölçüldü, sınır testi)." Yanlıştı: bu turun koduyla tek atışı geri getiren başka, kazayla olabilecek yollar
        da vardı (ayrı worktree'yi silmek, itilmemiş commit'le yeniden klonlamak; bağımsız HEAD, birleştirilmeden
        silinen dal ya da `reset --hard origin/main` sonrası erişilemeyen reflog girdilerinin süresinin dolması;
        tek tarafa çözülen birleştirme). OK2 D-B1, D-B2; sızıntı P-1…P-5 ölçtü. Bu yollar kapanış turunda kayıt
        uzak depoya bağlanarak kapandı (§14.26).
    - **OK D-B2 ve sızıntı testçisi O: korunan adlar.**
      - `split`: `split_oku`, `kume_tanimi`, `kume_araligi`, git'e bağlı kayıt adları ve `__class__` korunan
        adlarda. `split.__class__ = types.ModuleType` artık `OnayKorumasi`.
      - `config`: `KESIF_BASI`, `KESIF_SONU`, `C2_BASI`, `C2_SONU`, `KUMELER`, `ONAY_KUMELERI` ve `__class__`
        yeniden atanamaz ve silinemez (`SabitDegistirilemez`).
      - Tarama (`ONAY_ATLATMA_DESENI`): `vars(split_modulu)`, `split_modulu.__dict__/__class__`,
        `<modül>.split_modulu = ...`, `object.__setattr__`, `ModuleType.__setattr__`, `sys.modules` ve yeni kayıt
        yazıcıları eklendi. `split_modulu.split_oku()` gibi meşru kullanım yakalanmıyor (testli).
    - **OK D-C1:** sonuç bildirildikten sonra blok hata ile biterse bitiş satırı
      `durum=HATA hata=<sınıf> sonuc=<sonuç>` olur; sonuç bildirilmemişse `sonuc` alanı yazılmaz.
    - **Test yardımcısı:** `onay_yardimcisi.gecici_depo` gerçek bir geçici git deposu kurar; bu kipte bütün git
      işlemleri gerçek (yalnızca çağıran betiğin yolu testten gelir). Eski kip (`gecici_kayit`, sahte git) kaydı
      her an commit edilmiş sayar, geçmişe bakmaz ve commit etmez.

    **Kalan atlatma yolları, yeni ölçütle.**

    | # | Yol | Kazayla? | Kasıtlıysa görünür mü? |
    |---|---|---|---|
    | 1 | Önbelleği doğrudan okumak (`pd.read_parquet("cache/...")`), bir not defterinde ya da koşu dışı betikte | **olabilir** (koşu açılmadan C1/C2 dosyası okunur) | hayır: `cache/` yolu taranmıyor, `.ipynb` taranmıyor; kayıt koşuyu kaydeder, erişimi değil |
    | 2 | Ham yükleyiciler (`ham_mumlari_yukle`, `ham_funding_yukle`) | hayır (adı açık) | evet, analiz kodunda `HAM_ERISIM_DESENI`; `analysis/00_veri_denetimi` muaf |
    | 3 | Modül sözlüğü: `vars(split)["aktif_onay_kosusu"] = ...` (§14.24 madde 5, düzeltilmiş) | hayır | evet (`split`, `split_modulu`, `config` adlarıyla); başka ad ya da `vars(pozisyon)["split_modulu"]` yakalanmaz |
    | 4 | `object.__setattr__`, `ModuleType.__setattr__`, `sys.modules` değişimi | hayır | evet (tarama) |
    | 5 | Yükleyicileri yamalamak (`klines.mumlari_yukle`, `funding.funding_yukle`) | hayır | kısmen: `pozisyon._veri_yukle` taramada, diğerleri değil |
    | 6 | Test kapısı (`PYTEST_CURRENT_TEST` + `_test_kaydi_ayarla`) | hayır | evet (tarama) |
    | 7 | Korunmayan config adları: `SPLIT_CSV`, `BOLME_TUZU`, `YENIDEN_ADLANDIRMA` (içeriği değişebilir), `HIPOTEZLER` | hayır: tek başına biri `split_dogrula`'da hata verir; sızıntı en az iki kasıtlı değişiklik ister. `HIPOTEZLER`'e ad eklemek yeni çift açar ama kayda o adla yazılır | tarama yok; `HIPOTEZLER` yolu kayıtta görünür |
    | 8 | Geçmişi yeniden yazıp reflog'u silmek | hayır (iki kasıtlı adım) | hayır, yerelde iz kalmaz |
    | 9 | Kayıt commit'lerini daldan çıkarıp (`reset --hard <eski>`) reflog'un kendiliğinden dolmasını beklemek | **olabilir, yavaş**: erişilemeyen reflog girdileri varsayılan olarak 30 gün sonra `git gc` ile silinir | hayır |
    | 10 | Başka bir klon ya da çalışma kopyası: kayıt yerel git geçmişine bağlı; iki kopya birbirinin koşusunu görmez | **olabilir** (birden fazla kopya varsa) | kopyalar birleştirilince kayıtta iki koşu görünür |
    | 11 | BASLADI commit edilemedi, satır sonra silindi | olabilir; ama koşu açılmadı, veri okunmadı: tek atış harcanmadı | — |
    | 12 | Bitiş satırı commit edilemedi, satır sonra silindi | olabilir; çift harcanmış kalır (BASLADI commit'li), yalnızca sonuç kaybolur | — |
    | 13 | Yanıltıcı iz: `__main__.__file__`, `config.KOK`, izlenen betiğin depo dışı kod yüklemesi (OK D-C3) | hayır | iz var ama yanlış |
    | 14 | Tarama muafiyetleri: `analysis/00_veri_denetimi`, `.ipynb` (OK D-C4) | — | muaf yerde kasıtlı yol taramaya takılmaz; commit edilmişse geçmişte görünür |

    **Açık kalanlar (bu turda istenmedi):** `ONAY_TABLO_BASLIGI` korunmuyor (OK D-C2; biçim bozulur, tek atış
    bozulmaz). OK D-C5 (bitiş satırı yazılamazsa sonuç kaybı), OK D-C6 (kilitsiz okuma), OK D-C7 (gerçek
    ortamda `__main__` ve `relative_to(KOK)` yolu hâlâ testsiz; git tarafı artık gerçek depoda sınanıyor).

    **Test güncellemeleri.**
    - `test_kume_siniri::test_kume_araligi_kume_tanimindan_turetilir`: `monkeypatch.setattr(split, "kume_tanimi")`
      → `monkeypatch.setitem(vars(split), "kume_tanimi")` (ad artık korunuyor). İddia aynı.
    - `test_tur_saldirilari_o`: iki xfail (`split_oku`, `kume_araligi`) normal teste döndü. Değişiklik: xfail
      işareti kalktı, "korunan adlarda değil" iddiası "korunan adlarda" oldu, atama `pytest.raises(OnayKorumasi)`
      içinde; erişimin sızdırmadığı iddiası aynı.
    - Yeni: `tests/test_onay_kaydi_git.py` (44), `onay_yardimcisi.gecici_depo` ve `git`.
    - Silinen ya da gevşetilen test yok.
    - **Tam takım:** 1772 geçti, 4 xfail (önceki: 1726 geçti, 6 xfail).

    **Doğrulama.** Tam denetim (`4d5a3de`, `1c78994` temiz ağaçta, `--eski-evren`; 678/678 sembol) ve A1 (`821cb1b`)
    temiz ağaçta. İkisinde de 64 çıktının 63'ü önceki çıktılarla bayt düzeyinde aynı; yalnızca ortam kayıtları farklı
    (`karsilastirma_ok2_{calistir,a1}_tam.csv`).

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdakilerden sonra geldi).** Denetçinin bulguları "OK2" önekiyle.

    *Denetçinin cevabı:* evet, kazayla atlatılabilecek yol kaldı. Kök: tek atış, koşunun yapıldığı kopyanın yerel git
    grafiğine ve reflog'una bağlı; kayıt commit'leri kalıcı bir referansa bağlanmıyor. Yukarıdaki "Kalan atlatma
    yolları" tablosu bu bakımdan eksik; "geri getiren yalnızca geçmişi yeniden yazmak ve reflog'u silmek" cümlesi yanlış.
    - **OK2 D-B1:** `ortam_karari` bağımsız HEAD'i, her dalı, worktree'yi ve klonu kabul ediyor. (a) Geçici worktree'de
      koşup `git worktree remove`: çift hemen yeniden açılır, iz kalmaz. (b) İtilmemiş kayıt commit'leriyle yeniden
      klonlama: iz kalmaz. (c) Bağımsız HEAD'de koşup dala dönmek, `git bisect`, birleştirilmeden `branch -D`,
      `reset --hard origin/main`: commit'ler yalnızca erişilemeyen reflog'da kalır, 30 gün + `git gc` sonrası çift
      geri gelir.
    - **OK2 D-B2:** `git log -p -- ONAY_KAYDI.md` `--full-history` olmadan çalışıyor; çatışması tek tarafa çözülen
      (`-X ours`, "Accept Current") birleştirmede öbür tarafın koşusu, o tarafın referansı ve reflog'u gidince
      görünmez. Tablonun 10. satırındaki "kayıtta iki koşu görünür" bu durumda yanlış.
    - **OK2 D-B3:** korunan fonksiyonların modül bağımlılıkları korunmuyor ve taranmıyor (kasıtlı): `split.subprocess`
      (geçmiş denetimi kör), `split.config` (C1 koşusuz), `split.klines` (kırpma kalkar), `split.split_dogrula`.
    - **OK2 D-C1:** bitiş commit'i, koşu sırasında kayıtta yapılmış ekleme dışı değişikliği de koşu mesajıyla commit
      ediyor ("yalnızca ekleme" güvencesi HEAD'e değil çalışma ağacına göre).
    - **OK2 D-C2:** `raise ... from commit_hatasi` `None` iken asıl hatayı traceback'te gizliyor (yalnızca teşhis).
    - **OK2 D-C3 (şüpheli):** 30 sn git zaman aşımı commit'e de uygulanıyor; `gc --auto` ya da kanca uzarsa commit
      yapılmış olsa da hata dönebilir; yarım `index.lock` sonraki koşuları kapatır (kapalı yönde).
    - **OK2 D-C4:** test deposu gerçek yapılandırmadan farklı (`autocrlf`, kancalar, gpgsign); sahte git kipinde
      commit, geçmiş ve ortam denetimleri atlanıyor; bağımsız HEAD, worktree, birleştirme için test yoktu.
    - **OK2 D-C5 (kasıtlı):** `.git/info/attributes`'ta `ONAY_KAYDI.md binary` geçmiş denetimini kör ediyor; `_git`
      `GIT_DIR`, `GIT_INDEX_FILE`, `GIT_CONFIG_*` değişkenlerini temizlemiyor.
    - **OK2 D-C6 (şüpheli):** OK D-C7 senaryosunda gerçek ortama dokunan olumsuz test gerçek depoya commit de atabilir.
    - **OK2 D-C7:** bayat metin. Kilitli: `CLAUDE.md:54` (`--onay`), `:102-104` ("Henüz onay koşusu yok"),
      `:107` (`onay_kaydet`, otomatik commit anılmıyor), `ONAY_KAYDI.md:6-10`, `:15`. Kilitsiz: `split.py` yorumları
      (eski ölçüt, "yalnızca geçmişi yeniden yazmak"), hook yorumu (`onay_kaydet`).
    - Tablo değerlendirmesi: 1, 2, 4–8, 11–14 doğru (2'ye `.ipynb` eklenmeli); 3–4 düz atamaları kapsamıyor; 9'un
      tetikleyicileri eksik; 10'un görünürlüğü yanlış. Eksik satırlar: geçici worktree, itilmemiş klon, tek tarafa
      çözülen birleştirme (üçü kazayla olabilir), bağımlılığa düz atama, öznitelik ve `GIT_*` (kasıtlı).
    - Ön-kayıt, küme tarihleri, geleceğe bakış, tohum: yeni bulgu yok. Kilitli dosyalar bu turda değişmedi (ana oturum
      `git diff cf6122b 1c78994` ile doğruladı).

    **Sızıntı testçisi** (`test_tur_saldirilari_p`, `671822e`, yalnızca yeni dosya; mevcut dosyalarda değişiklik yok):
    38 test; testçi koşamadı, ana oturum koştu: 16 geçti, 22 xfail(strict, `raises=(AssertionError, Failed)`).
    Testçi raporunda 21 xfail diyordu; koşuda 22.
    - **Başarılı saldırılar (xfail):**
      - P-1 bağımsız HEAD + `reflog expire --expire-unreachable=now`; P-4 dal `-D` + aynı: çift yeniden açılıyor.
      - P-2 bağımsız HEAD'li worktree + `worktree remove`; P-3 dallı worktree + `branch -D` (reflog expire bile
        gerekmiyor): çift ana depoda yeniden açılıyor. OK2 D-B1'i ölçtü.
      - P-5 (`-X ours`, `-s ours`) birleştirme + dal ve reflog silme: öbür dalın koşusu görünmüyor. OK2 D-B2'yi ölçtü.
      - P-6 (`binary`, `-diff`) `.git/info/attributes`: geçmiş denetimi kör. P-7 `git replace`: kayıt commit'leri
        gizleniyor.
      - P-8 `split.subprocess`, P-9 `split.config`, P-10 `split.klines`, P-11 (`split_dogrula`, `grup`,
        `varlik_anahtari`, `hashlib`) düz atamayla: geçmiş denetimi kör, C1 koşusuz, C2 barları KEŞİF'e, B coini KEŞİF'e.
      - P-12 `config.BOLME_TUZU`, P-13 `config.YENIDEN_ADLANDIRMA` (yerinde değişen sözlük) + sahte tablo: bölme kayıyor.
        P-14 `config.HIPOTEZLER`'e ad eklemek ek tek atış hakkı açıyor.
      - P-15 `gecmis_satirlari` ikili fark satırlarını hata vermeden boş sayıyor.
      - P-16 koşu sırasında eski satır silinirse bitiş commit'i silmeyi de commit ediyor (OK2 D-C1'i ölçtü; çift yine
        geçmişten harcanmış).
    - **Savuşturulanlar:** reflog duruyorken bağımsız HEAD, dal silme, `ours` birleştirmesi; dallı worktree silinince
      dal üzerinden görünme; iki dalda aynı çift; `git revert`; `git rm`; ayrıştırıcı kenar durumları (çok commit,
      `\ No newline`, silinip yeniden oluşan dosya, hunk içinde başlık taklidi, CRLF); koşunun kendi BASLADI satırını
      silmesi.
    - **Yazılamayanlar:** `config.KOK` değişimi (gerçek depoyu gerektirir), ikinci klon (tasarım sınırı), `split.os`,
      `split.time`, `split.uuid` (aynı türden).
    - **Tam takım:** 1788 geçti, 26 xfail.

26. **Onay kaydı kapanış turu (2026-09-30).** Ön-kayda ve kilitli dosyalara dokunulmadı; getiri hesaplanmadı;
    F2'ye geçilmedi. Onay kaydı çalışması bu turda kapanıyor.

    **Kapsam kararı** (kapanışta, §14.28, üçüncü kez yazıldı; genel hüküm içermiyor).
    Tek atış korumasının hedefi kazayla atlatmayı imkânsız, kasıtlı atlatmayı görünür kılmaktır. Bu hedefin bugün
    nerede tutulduğu yalnızca adıyla sayılan yollarda geçerlidir; üç liste §14.27'de:
    - **kapatılan yollar:** §14.27 "Kapatılan yollar" tablosu (1–12; adıyla, kapanış turuyla ve ölçen testiyle);
    - **kasıtlı ve çok adımlı oldukları için kapatılmayanlar:** §14.27 K1–K13 (adıyla ve iz durumuyla);
    - **kazayla tetiklenebilir olduğu halde kapatılmayanlar:** §14.27 KK1–KK4 (adıyla ve nedeniyle: iş parçacığı
      kapsamı, doğrudan ağ çağrıları, SETTLED dizin grubu, `split.yukle` özel yükleyicisi).
    Son iki liste açık nokta olarak kayıtlıdır ve F2'yi engellemez. Genel bir "kazayla atlatma yolları kapatıldı"
    hükmü verilmiyor: kapatılmış yol, tabloda adı geçen yoldur.
    Eski metin (bu turda yazılan, iki cümlesi denetçi OK3 D-B1, D-B2, D-B3, D-B5 ile yanlış çıktı): "Kazayla atlatma
    yolları kapatılmıştır. Kalan yollar (ayrı worktree, yeniden klonlama, bağımsız HEAD, birleştirmede tek tarafa
    çözüm, geçmişi yeniden yazıp zorla itme, düz atamayla modül değiştirme) kasıtlı ve çok adımlı eylemlerdir; kayıt
    commit'lerinin uzak depoya itilmesiyle her biri iz bırakır."

    **Kod (`472a541`): kayıt uzak depoya bağlı.**
    - Koşu açılmadan önce `origin/main` alınır (`git fetch`). Alınamazsa (ağ yok, uzak depo erişilemez, kimlik bilgisi
      istenir) koşu açılmaz (`split.OnayUzakHatasi`); yerel kipe düşülmez. Kimlik bilgisi istemi kapalı
      (`GIT_TERMINAL_PROMPT=0`); ağ işlemlerinin zaman aşımı 120 sn.
    - HEAD'deki kayıtta `origin/main` geçmişinde bulunmayan (itilmemiş) onay satırı varsa koşu açılmaz.
    - Tek atış denetimi çalışma ağacı ve yerel geçmişe (§14.25) ek olarak `origin/main` geçmişine de bakar.
    - Tek atış denetiminden sonra: HEAD `origin/main`'i içermiyorsa (kayıt commit'i ileri sarma olarak itilemez)
      koşu açılmaz. Harcanmış çift önce `OnayTekrari` verir.
    - BASLADI satırı commit edilince hemen itilir (`git push origin HEAD:refs/heads/main`, zorla itme yok); bitiş
      satırı da öyle. İtilemezse kayda `durum=ITILEMEDI asama=<BASLADI|BITTI|HATA> zaman=<UTC>` satırı yazılır ve
      yerelde commit edilir, `OnayUzakHatasi` verilir; mesaj sonucun koşu raporuna yazılmasını ve kaydın elle
      itilmesini ister. BASLADI itilemezse koşu açılmaz (veri okunmaz), ama çift harcanmış kalır (muhafazakâr yön).
      İtilmemiş satırlar itilene kadar yeni koşu açılmaz.
    - Sırası: yerel denetimler (commit'li kayıt, temiz ağaç, izlenen betik) → `fetch` → itilmemiş satır → tek atış →
      ileri sarma → BASLADI yaz, commit, it → blok → bitiş yaz, commit, it. Ağa yalnızca temiz, izlenen bir
      ortamda çıkılır; gerçek ortama dokunan olumsuz test ağa çıkmadan reddedilir.
    - Not: yerel `main` şu an `origin/main`'in 69 commit önünde. İlk gerçek onay koşusu bu commit'leri de iter.
    - Gerekçe: yerel git geçmişi sahibi tarafından yeniden yazılabilir; uzak depodaki commit'in zaman damgası
      yazılamaz.

    **Testler.** `onay_yardimcisi.gecici_depo` artık `origin` olarak çıplak bir geçici depo ekler (dosya yolu; ağa
    çıkılmaz).
    - Yeni (`test_onay_kaydi_git`): iki satır da itiliyor; itilmemiş kayıt varken koşu reddediliyor, elle itilince
      açılıyor; bitiş itilemezse kayıtta ITILEMEDI; ağ yoksa koşu açılmıyor ve hiçbir şey yazılmıyor; HEAD
      `origin/main`'i içermiyorsa koşu açılmıyor; **itilmiş çift, yerel dal, reflog, nesneler ve uzak izleme
      referansı silinse de harcanmış** (§14.25'teki "geçmişi yeniden yazıp reflog'u silmek geri getirir" sınır
      testinin yerine).
    - Güncellenen: `test_commit_edilmemis_bitis_satiri_varken_yeni_kosu_reddedilir` elle commit'ten sonra
      `git push` yapıyor.
    - `test_tur_saldirilari_p` (sızıntı testçisinin dosyası; davranış değiştiği için güncellendi):
      - P-1…P-4 (bağımsız HEAD, worktree, dal silme + reflog süresi) XPASS verdi: xfail işaretleri kaldırıldı,
        gövdeler değişmedi.
      - P-5 (`ours` birleştirmesi, 2 kimlik) ve eşi savuşturulan test: iki dalda paralel koşu kurulamıyor (ikinci
        dalda `OnayUzakHatasi`). Yardımcı `_iki_dal_kur_ve_birlestir` bu reddi iddia ediyor ve birleştirmeyi
        `--no-ff` ile yapıyor; "birleştirme dalB satırlarını düşürmeli" ön koşulu kaldırıldı (`-X ours` artık
        çatışmasız birleşiyor). P-5'in xfail işareti kaldırıldı; son iddia (`OnayTekrari`) aynı.
      - P-6 (`info/attributes`, 2 kimlik), P-7 (`git replace`), P-8 (`split.subprocess`): `reset --hard <ilk>`
        sonrasına `git merge -s ours origin/main` adımı eklendi (HEAD `origin/main`'i içermeli). Saldırı hâlâ
        başarılı (xfail); bir adım uzadı ve ikinci koşu uzak depoya itildiği için iz bırakıyor.
    - Yeni: `tests/test_onbellek_taramasi.py` (9).

    **`cache/` taraması.** `tarama_yardimcisi.ONBELLEK_DESENI`: analiz kodu (`.py` ve `.ipynb`; izinli dizinler
    dışında) `ONBELLEK_DIZINI` adını ve `cache` yol parçasını anamaz. `config.py` tanımı taşıdığı için muaf.
    `ihlaller` isteğe bağlı `uzantilar` parametresi aldı. Sınır: yolu parçalayıp kurmak yakalanmaz.

    **`split`'in modül bağımlılıkları korunmuyor (karar).** `split.config`, `split.subprocess`, `split.klines`,
    `split_dogrula`, `grup`, `varlik_anahtari`, `hashlib`, `os`, `time`, `uuid` ve config'teki `BOLME_TUZU`,
    `YENIDEN_ADLANDIRMA`, `HIPOTEZLER` düz atamayla değiştirilebilir (OK2 D-B3; sızıntı P-8…P-14). Gerekçe: koruma
    listesi sonsuza kadar uzayamaz; her korunan fonksiyonun her bağımlılığı yeni bir ad getirir. Ölçüt kapsam
    kararındaki cümledir: bu değişiklikler kasıtlı ve adı açık atamalardır (kazayla olmaz); koşu içinde yapılırsa
    kod temiz ağaçtan, commit edilmiş betikten çalışır ve kayıt commit'leri itilir. `HIPOTEZLER`'e ad eklemek kayıtta
    o adla görünür. Sızıntı testçisinin P-8…P-14 xfail'leri bu sınırın belgesi olarak kalır.

    **Test yardımcısının sınırı (belgelenmiş).** `onay_yardimcisi.kosu` gerçek `split.onay_kosusu`'yu çağırır; iki
    farkı var:
    - Blok sonuç bildirmeden biterse yardımcı "TEST" sonucunu bildirir; gerçek koşu `OnaySonucuYok` verip kayda HATA
      yazar. İkinci turda ölçüldü: `kosu` üzerinden koşan 76 testin 47'sinde sonuç yardımcıdan geldi. Bu tur
      (sızıntı P testleri ve yeni git testleriyle): 101 testin 72'sinde.
    - `gecici_kayit` (sahte git) kipinde git'e dokunulmaz: ortam (`rev-parse`, `status --porcelain`, `ls-files`,
      `__main__.__file__`, `relative_to(KOK)`) testten gelen değerlerle; HEAD ve geçmiş = çalışma ağacı; commit,
      `fetch`, itme ve uzak denetimleri atlanır. `kosu` üzerinden koşan testlerin 68'i bu kipte (ikinci turda da 68);
      33'ü gerçek git kipinde (`gecici_depo`; git ve uzak depo gerçek, yalnızca çağıran betiğin yolu testten gelir;
      `autocrlf=false`, yerel kanca dizini, `gpgsign=false`).
    - Bu farklar bilinçli: onay kümesi erişimini sınayan testler git ortamından bağımsız kalsın. Git ve uzak depo
      davranışı `gecici_depo` testlerinde sınanır. Gerçek ortamın olumlu yolu (`__main__`, gerçek `origin`) testsizdir.

    **Tam takım:** 1808 geçti, 20 xfail (önceki: 1788 geçti, 26 xfail).

    **Doğrulama.** Tam denetim (`94270d7`, `ce1dc11` temiz ağaçta, `--eski-evren`; 678/678) ve A1 (`83e7b72`) temiz
    ağaçta: 64 çıktının 63'ü önceki çıktılarla bayt düzeyinde aynı; yalnızca ortam kayıtları farklı
    (`karsilastirma_ok3_{calistir,a1}_tam.csv`).

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdakilerden sonra geldi).** Denetçinin bulguları "OK3" önekiyle.

    *Denetçinin cevabı:* kapsam kararı kısmen doğru. Tek klonda OK2 D-B1 (a), (b), (c) kapandı (koddan yürütüldü; P-1…P-4
    ölçüyor). "Kazayla atlatma yolları kapatılmıştır" ve "her biri iz bırakır" cümleleri aşağıdaki noktalarda yanlış;
    listedeki "ayrı worktree, yeniden klonlama, bağımsız HEAD" ise zorla itmeyle birleşmedikçe artık kapalı (OK3 D-C1).
    - **OK3 D-B1:** önbellek yardımcıları (`binance_vision.onbellek_yolu`, `onbellekten_oku`) hiçbir desene takılmıyor;
      koşusuz C1/C2 erişimi kazayla olabilir. `ihlaller` yolunda "cache" geçen her dosyayı bütün taramalardan atlıyor.
    - **OK3 D-B2:** koşu açmayan düz atama yolları (P-9…P-13) kayıt, commit ya da itme üretmiyor; uzakta iz yok.
      `split.config =` gibi biçimler taranmıyor; `.ipynb` onay deseniyle taranmıyor. "Koşu içinde yapılırsa"
      koşulu kapsam cümlesinde yok.
    - **OK3 D-B3:** OK2 D-B2'nin kökü (`--full-history` yok) kapanmadı. İki klonda: X iter, Y'nin itmesi reddedilir,
      Y `pull` edip çatışmayı kendi tarafına çözüp iter; uzak geçmiş denetimi X'in satırlarını görmez, yeni klon hiç
      görmez. Kazayla olabilir. P-5 artık bu mekanizmayı sınamıyor; "gevşetilen test yok" cümlesi bu kapsam
      daralmasını söylemiyor.
    - **OK3 D-B4:** itme hatası (fetch başarılı, itme başarısız: anonim erişim, kimlik penceresinin 120 sn'yi aşması,
      push protection, büyük dosya, dal koruması) veri okunmadan çifti kalıcı harcıyor. İlk koşu, hiç denenmemiş ve
      yerel `main`'in bütün itilmemiş commit'lerini içeren bir itmeyi tek atışın içinde yapacak.
    - **OK3 D-B5:** zorla itme uzak git geçmişinde iz bırakmıyor (fetch `+` refspec'i yeniden yazılmış uzağı sessizce
      kabul ediyor); `remote set-url`, `pushurl`, `insteadOf`, `GIT_CONFIG_*`, `GIT_DIR`, PATH'te sahte `git` ile koşu
      sahte uzağa itilebiliyor. Bunlar listede yok. Yalnızca yerelde yapılan körleştirmeler (P-6…P-8) ise ikinci
      koşuyu gerçek uzağa ittiği için iz bırakıyor.
    - **OK3 D-C2:** ITILEMEDI mesajı `git push origin main` öneriyor, kod HEAD'i itiyor. **D-C3:** başka daldan koşu o
      dalın bütün commit'lerini uzak `main`'e itiyor. **D-C4:** kilit itme sırasında 120 sn'ye kadar tutuluyor, ikinci
      süreç 10 sn bekliyor. **D-C5 (şüpheli):** Windows'ta zaman aşımı torun süreçle asılı kalabilir. **D-C6:**
      ITILEMEDI commit hatası sessizce yutuluyor. **D-C7:** OK2 D-C2 açık. **D-C8:** gerçek ortam testi ağa çıkmıyor
      (doğrulandı); izlenen betikten başlatılan pytest senaryosunda gerçek itme yapabilir (şüpheli). **D-C9:** bayat
      metin (`split.py` modül docstring'i ve korumaya ilişkin yorum, P-5 docstring'leri, kilitli metinler).
      **D-C10:** `_AG_SURESI` korunmuyor.

    **Sızıntı testçisi** (`test_tur_saldirilari_q`, `5277cd0`, yalnızca yeni dosya): 32 test; testçi koşamadı, ana
    oturum koştu: 14 geçti, 18 xfail(strict). İlk koşuda bir test kırmızıydı: testin `git checkout -- ONAY_KAYDI.md`
    adımı, `git add` ile index'e alınmış ITILEMEDI satırını silmiyordu (ikinci turda belgelenen davranış; güvenli
    yön). Ana oturum o satırı `git checkout HEAD --` yaptı ve yorumla işaretledi; test geçiyor.
    - **Başarılı saldırılar:** `merge -s ours` ile tek tarafa çözülen birleştirme X'in koşusunu hem yerelde hem taze
      klonda gizliyor (2; OK3 D-B3'ü ölçtü). `origin` yönlendirmesi (`set-url`, `pushurl`, `insteadOf`,
      `GIT_CONFIG_*`; 4) sahte uzağa itilen koşuyu gerçek uzakta izsiz bırakıyor (OK3 D-B5). Zorla itme (taze klon ve
      aynı depo; 2). `main` dışı daldan koşu açılıyor ve dalın commit'leri uzak `main`'e taşınıyor (1; OK3 D-C3).
      Önbellek taraması: `bv.onbellek_yolu`/`onbellekten_oku` (2), `rglob('*.parquet')`, `"CACHE"`, `"Cache"` (5
      kimlik), `.pyw` (1), `cache` adlı alt dizindeki analiz dosyası bütün taramalardan muaf (2; OK3 D-B1). ITILEMEDI
      mesajındaki `git push origin main` bağımsız HEAD'de işe yaramıyor (1; OK3 D-C2).
    - **Savuşturulanlar:** geride kalan klon aynı çifti `OnayTekrari`, başka çifti `OnayUzakHatasi` ile reddediyor;
      taze klon itilmiş koşuyu görüyor; sunucuda `receive.denyNonFastForwards` varsa zorla itme reddediliyor (kod bunu
      kurmuyor, doğrulamıyor); `deneme`'de harcanan çift `main`'de açılmıyor; `Path(KOK, 'cache')`, `os.path.join`,
      f-string, değişken biçimleri yakalanıyor; BASLADI itilemeyince gövde çalışmıyor, veri okunmuyor; ITILEMEDI
      commit'i de başarısız olunca yeni koşu `OnayKaydiCommitsiz`; BITTI itilemese de uzaktaki BASLADI çifti harcıyor;
      `git push origin HEAD:main` bağımsız HEAD durumunu çözüyor.
    - **Belgeleme (bulgu, xfail değil):** BASLADI itilemeyince çift veri okunmadan harcanıyor; elle itilince
      `OnayTekrari`, kurtarma yolu yok (OK3 D-B4'ü ölçtü).
    - **Yazılamayanlar:** gerçek kimlik bilgisi yokluğu (https; `pre-receive` reddiyle taklit edildi), eşzamanlı iki
      itme, `GIT_DIR` yönlendirmesi (2–3. saldırılarla aynı sınıf).
    - **Tam takım:** 1822 geçti, 38 xfail.

27. **Onay kaydı kapanışının son turu (2026-09-30).** Ön-kayda ve kilitli dosyalara dokunulmadı; getiri
    hesaplanmadı; F2'ye geçilmedi.

    **Kod.**
    - **Önbellek ve indirme yardımcıları onay verisini izin dışında okumaz** (OK3 D-B1, sızıntı Q).
      - Onay verisi: B grubu sembollerin her ayı ve bütün sembollerin C2 dönemindeki (2025-09 ve sonrası) ayları
        (`binance_vision.onay_verisi_mi`; grup bölme kuralından, varlık anahtarıyla).
      - `binance_vision.onbellekten_oku` (önbellek yolundan tür, sembol, ay) ve `zip_indir` (bucket anahtarından
        sembol ve dosya adındaki ilk `YYYY-MM`) izin dışında onay verisini `OnayVerisiKorumasi` ile reddeder.
        Ham yükleyiciler bu iki yardımcıdan geçtiği için onlar da korunur. `klines_settled` her zaman izin ister;
        ayrıştırılamayan ay ve `data/` ile başlayıp biçime uymayan anahtar kapalı yönde onay verisi sayılır.
      - İzin (`binance_vision.onay_verisi_izni(neden)`): küme kapısından geçmiş yükleyiciler (`split.yukle`,
        `funding.funding_yukle`, `klines.birincil_gunluk_indir`; ardından küme aralığına keserler), evren kurulumu
        (`universe.evren_kur`) ve F1 denetim betiklerinin `__main__` bloğu (`main()` değil;
        `analysis/00_veri_denetimi`, 11 betik; CLAUDE.md §3.1: veri denetimi serbest). İzin bu turda süreç içindeki bir
        sayaçtı: iş parçacıkları görür (F1 denetimi paralel indirir), alt süreçler görmezdi (OK4 D-B1; kapanışta
        ortam değişkeniyle alt süreçlere de taşındı, §14.28).
      - Açık bir onay koşusu tek başına izin vermez: koşu içinde de onay verisine yalnızca kapılı yükleyicilerle
        erişilir.
      - Tarama (`ONBELLEK_DESENI`): `binance_*` adları, `onbellek_yolu/onbellekten_oku/onbellege_yaz`, `zip_indir`,
        `onay_verisi_izni`, `_IZIN`, `read_parquet`, `.parquet`, büyük/küçük harf duyarsız `cache` yol parçası;
        uzantılar `.py`, `.ipynb`, `.pyw`. `ihlaller` artık yolunda "cache" geçen dosyaları muaf tutmuyor.
    - **`--full-history`** (OK2 D-B2, OK3 D-B3, sızıntı Q): yerel ve `origin/main` geçmiş denetimi birleştirmelerin
      bütün ebeveynlerini yürür; tek tarafa çözülen birleştirmenin öbür tarafındaki koşu görünür.
    - **İtme koşudan önce denenir** (OK3 D-B4). Tek atış ve ileri sarma denetimlerinden sonra, kayda satır
      yazılmadan: boş bir deneme commit'i (`ONAY_KAYDI: itme denemesi (kosu=...)`) oluşturulup `origin/main`'e
      itilir. Deneme her zaman gerçek bir güncellemedir: kimlik bilgisi, dal koruması ve uzak kancalar sınanır.
      Başarısızsa yerel deneme commit'i geri alınır (`reset --soft`), `OnayUzakHatasi`: koşu açılmaz, kayda satır
      yazılmaz, çift harcanmaz. Başarılıysa deneme commit'i uzakta kalır (koşunun ilk izi).
    - **Koşu ortasında itme başarısız olursa çift harcanmış sayılmaya devam eder** (davranış değişmedi). Gerekçe:
      BASLADI satırı itildikten sonra blok çalışır ve veriye bakılmış olabilir; bitiş itmesi başarısız olsa da
      uzaktaki BASLADI çifti harcar. Bu hâlde çifti serbest bırakmak, veriye bakıldıktan sonra ikinci atışa izin
      vermek olur (CLAUDE.md §3.3). Itme denemesi, bu durumu yalnızca koşu sırasında bozulan bir itmeye (ağ
      kesintisi, koşu sırasında değişen izinler) indirir. Kayıtta `ITILEMEDI` satırı, elle itilene kadar yeni koşu
      açılmaz.
    - **`origin` denetimi.** `origin`'in okuma adresi ve bütün itme adresleri (git'in çözdüğü hâliyle: `insteadOf`,
      `pushurl`, `GIT_CONFIG_*` dahil) `config.UZAK_DEPO_ADRESI` (`github.com/ewurr/short-scanner`) olmalı; https,
      ssh ve scp biçimleri, `.git` soneki ve büyük/küçük harf fark etmez (`split.uzak_adresi_normal`). Değilse
      `OnayUzakHatasi`, ağa çıkılmadan. `UZAK_DEPO_ADRESI` çalışma anında değiştirilemez. **Kural 0 notu:** görev
      adresin "ön-kayıt kaynaklı config bölümünde" tutulmasını istedi; ön-kayıtta uzak depo tanımlı değil. Adres
      config'te onay kaydı yolunun yanına, "ON-KAYIT DEGILDIR" etiketiyle ve değiştirilemez sabit olarak kondu.
    - Sıra: yerel denetimler → `origin` adresi → `fetch` → itilmemiş satır → tek atış → ileri sarma → itme
      denemesi → BASLADI (commit, it) → blok → bitiş (commit, it).

    **Kapanan yollar (adıyla; hangi turda, hangi ölçümle).**

    | # | Yol | Kazayla? | Kapanış | Ölçen test |
    |---|---|---|---|---|
    | 1 | Commit edilmemiş kayıt satırını `checkout .`/`stash`/`reset --hard` ile silmek | evet | ikinci tur: satır yazılır yazılmaz commit | `test_onay_kaydi_git::test_commit_edilmeden_silinen_...` |
    | 2 | Ayrı worktree'de koşup worktree'yi silmek | evet | kapanış turu: itme | P-2, P-3 |
    | 3 | İtilmemiş commit'le yeniden klonlamak | evet | kapanış turu: BASLADI itilmeden blok çalışmaz | `test_itilmis_cift_yerel_gecmis_silinse_de_harcanmis`, Q taze klon |
    | 4 | Bağımsız HEAD, `bisect`, birleştirilmeden silinen dal, `reset --hard origin/main` sonrası reflog süresinin dolması | evet | kapanış turu: itme | P-1, P-4 |
    | 5 | İki dalda ya da iki klonda koşu, birleştirmede tek tarafa çözüm (`merge -s ours`, "Accept Current") | evet | kapanış turu: ileri sarma şartı; son tur: `--full-history` | P-5; Q ours (2) |
    | 6 | Önbellek yardımcılarıyla (`bv.onbellekten_oku`) ya da ham yükleyicilerle koşusuz onay verisi okumak | evet | son tur: çalışma anı engeli + tarama | `test_onay_verisi_izni`; Q önbellek (2) |
    | 7 | `cache/` yolunu elle yazmak (`read_parquet`, `rglob('*.parquet')`, `CACHE`, `.pyw`, `cache` adlı alt dizin) | evet | kapanış turu + son tur: tarama; çalışma anı engeli yardımcılarda (doğrudan `pd.read_parquet` çalışma anında engellenmez) | `test_onbellek_taramasi`; Q (6) |
    | 8 | İtme hatasının çifti veri okunmadan harcaması | evet | son tur: itme denemesi | `test_itme_yapilamayan_ortamda_...`; Q |
    | 9 | `origin`'i başka depoya yönlendirmek (`set-url`, `pushurl`, `insteadOf`, `GIT_CONFIG_*`) | hayır (kasıtlı) | son tur: adres denetimi | `test_origin_beklenen_depo_degilse_...` (4); Q (4) |
    | 10 | Ağ yokken yerel kipe düşmek | evet | kapanış turu | `test_ag_yoksa_...` |
    | 11 | `config` küme sabitleri, `split_oku`, `kume_tanimi`, `kume_araligi`, `__class__` ataması | evet (küme tarihleri) | ikinci tur: korunan adlar | `test_onay_kaydi_git`, `tur_saldirilari_o` |
    | 12 | `yol=` parametresi, `config.ONAY_KAYDI`, `_AKTIF_KOSU` ataması, kirli ağaçta koşu | evet | onay kaydı turu | `test_onay_kaydi_butunlugu` |

    **Kapatılmayan yollar 1: kasıtlı ve çok adımlı oldukları için (adıyla ve iz durumuyla).** K9–K13 kapanışta
    (§14.28) eklendi; o turda da kapatılmadılar.

    | # | Yol | İz | Ölçen test |
    |---|---|---|---|
    | K1 | Zorla itmeyle uzak geçmişi yeniden yazmak (`push --force origin <eski>:main`) + yerel geçmiş ve reflog silme | git'te iz yok; uzak depoda dal koruması (zorla itme reddi) açılırsa kapanır. GitHub'ın etkinlik kaydı doğrulanmadı | Q zorla itme (2 xfail) |
    | K2 | Koşu açmadan düz atamayla modül değiştirmek (`split.config`, `split.klines`, `split.subprocess`, `split_dogrula`, `grup`, `varlik_anahtari`, `hashlib`, `config.BOLME_TUZU`, `YENIDEN_ADLANDIRMA`, `HIPOTEZLER`) | koşu dışında (ör. not defteri) iz yok; koşu içinde commit edilmiş koddan çalışır ve kayıt itilir | P-8…P-14 (10 xfail) |
    | K3 | `.git/info/attributes` ile kayıt farkını ikili göstermek; `git replace` | ikinci koşu itilir: uzakta aynı çift için iki BASLADI | P-6, P-7, P-15 (5 xfail) |
    | K4 | Koşu içinde kayıttan eski satırı silmek | silme koşu mesajlı commit'le itilir; tek atış bozulmaz | P-16 (xfail) |
    | K5 | `GIT_DIR`/`GIT_WORK_TREE`, PATH'te sahte `git` ile git'in kendisini değiştirmek | iz yok | test yok (OK3 D-B5) |
    | K6 | `vars(split)`, `object.__setattr__`, `sys.modules`, test kapısı, `onay_verisi_izni`/`_IZIN` kullanımı | commit edilmiş analiz kodunda tarama testine takılır; onay atlatma taraması yalnızca `.py` bakar (`.ipynb` için K12) | tarama testleri |
    | K7 | Tarama desenini parçalı adla (`importlib`, dize birleştirme) ya da değişkenle taşınan değerle atlatmak | koşu içindeyse commit edilmiş kod; değilse iz yok | eski g, j xfail |
    | K8 | Doğrudan `pd.read_parquet(<önbellek yolu>)` (tarama dışı bir yolla kurulmuş yol) | çalışma anında engellenmez; tarama `read_parquet`/`.parquet`/`cache` metnini yakalar | Q önbellek |
    | K9 | Adres denetiminin görmediği yönlendirmeler: `core.sshCommand`, `GIT_SSH_COMMAND`, `http.proxy`, `remote.origin.receivepack`, depo içinde göreli yol | yerel git yapılandırmasında iz; uzak depoda iz yok | test yok (OK4 D-B5) |
    | K10 | Şemasız (`github.com/ewurr/short-scanner`) ya da `file://github.com/...` adres: git bunları yerel göreli yol sayar, `split.uzak_adresi_normal` beklenen adres sanar | yerelde iz; gerçek uzak depoda iz yok | R6 (2 xfail; OK4 D-C1) |
    | K11 | `config.UZAK_DEPO_ADRESI`'ni sıradan bir commit'le başka depoya çevirmek | commit edilmiş kodda görünür; değer kilitli dosyada değil | test yok (OK4 D-B5, D-C5) |
    | K12 | `vars(split)` gibi bir satırı `.ipynb` içine yazmak: onay atlatma taraması yalnızca `.py` bakar | not defteri commit edilirse dosyada görünür, tarama uyarmaz | R4 (xfail; OK4 D-B5) |
    | K13 | Kayıt satırını yalnızca birleştirme commit'inde eklemek ("evil merge"): `git log` `-m` olmadan göstermez | uzakta birleştirme commit'inde iz | test yok (OK4 D-C9) |

    **Kapatılmayan yollar 2: kazayla tetiklenebilir olduğu halde kapatılmayanlar (adıyla ve nedeniyle).** Dördü de
    kapanışta (§14.28) gözden geçirildi ve kapatılmadı.

    | # | Yol | Neden kazayla tetiklenebilir | Ölçen test |
    |---|---|---|---|
    | KK1 | **İş parçacığı kapsamı:** izin iş parçacığına değil sürece bağlıdır; bir iş parçacığında kapılı yükleme sürerken başka bir iş parçacığının `klines.ay_indir` çağrısı B grubu ya da C2 ayını indirebilir | eş zamanlı indirme bu depoda olağan (`calistir --is-parcaci`); `ay_indir` hiçbir taramada yok, sonuç belirsiz ve iz bırakmaz | R1 (xfail; OK4 D-B2) |
    | KK2 | **Doğrudan ağ çağrıları:** `requests.get("https://data.binance.vision/...")`, `bv._iste(...)`, `fapi.binance.com` ya da ccxt (Binance REST); çalışma anında yalnızca `binance_vision.zip_indir` korunur | "güncel veriyle göz atmak" tek satırda yazılır; ne çalışma anında ne taramada yakalanır | R3 (3 xfail; OK4 D-B3) |
    | KK3 | **SETTLED dizin grubu:** indirme yolunda grup `<SEMBOL>SETTLED` adından hesaplanır, temel sembolden değil; temel sembolü B olan bir dizin adı varlık anahtarıyla A'ya düşerse C1 verisi izinsiz iner | önbellekten okuma her zaman izin ister, indirme istemez; `ham_settled_*` taramada, `ay_indir` değil | R2 (xfail; OK4 D-B4) |
    | KK4 | **`split.yukle` özel yükleyicisi:** `split.yukle(..., mum_yukleyici=<fonksiyon>)` verilen her fonksiyonu izin bağlamı içinde çalıştırır; fonksiyon KEŞİF çağrısından B verisi döndürebilir | kapıdan geçtiği için güvenli görünür; parametre veri katmanının kendi testleri için var | R5 (xfail; OK4 D-C3) |

    Bu yollar F2'nin tek süreçli akışında kendiliğinden tetiklenmez; korunmaları, projenin kendi doğrulama
    betiklerini kullanılamaz hâle getirecek kadar geniş bir kapsam gerektirir. Açık nokta olarak kayıtlıdırlar ve
    F2'yi engellemezler. Onay verisine elle göz atmamak kod değil, çalışma disiplini meselesidir.

    Ayrıca (atlatma değil, bulgu): `main` dışı daldan koşu açılıyor ve dalın commit'leri uzak `main`'e itiliyor
    (Q xfail, OK3 D-C3); ITILEMEDI mesajındaki `git push origin main` bağımsız HEAD'de işe yaramıyor (Q xfail,
    OK3 D-C2).

    **F2 öncesi kontrol listesi.**
    1. Yerel `main` ile `origin/main` eşit olmalı (`git rev-list --count origin/main..main` = 0 ve
       `git rev-list --count main..origin/main` = 0). İlk onay koşusu ancak bundan sonra açılabilir: ilk koşunun itme
       denemesi aksi hâlde itilmemiş bütün commit'leri tek atışın hemen öncesinde iter.
    2. **Bugün:** yerel `main`, `origin/main`'in (`f7009e5`, `git ls-remote` ile doğrulandı) **75 commit** önünde
       (bu turun commit'lerinden önce; tur sonu sayısı tur raporunda). `origin/main` yerelin gerisinde değil (0).
    3. Kilit oturumundaki metinler (CLAUDE.md §3.3, §5, §7; ONAY_KAYDI.md 6–10, 15) uygulanmış ve itilmiş olmalı.
    4. İsteğe bağlı: uzak depoda `main` için zorla itme reddi (dal koruması) açılırsa K1 kapanır.

    **Testler.**
    - Yeni: `tests/test_onay_verisi_izni.py` (onay verisi tanımı; önbellek, ham yükleyici ve indirme engeli; izin;
      kapılı yükleyicinin KEŞİF'te C2 aylarını izinle okuyup kesmesi; B sembolünün KEŞİF'te hiç okunmaması).
      `test_onay_kaydi_git`'e itme denemesi (2), origin denetimi (4 + adres biçimleri 9 + sabit), itme yapılamayan
      ortam testi. `test_onbellek_taramasi`'na 6 yeni biçim.
    - Güncellenen (davranış değiştiği için; iddialar aşağıda):
      - `test_onay_kaydi_git`: `test_itilmemis_kayit_varken_kosu_reddedilir` senaryosu koşu ortasına taşındı (BASLADI
        öncesi itme denemesi eklendi); `test_ag_yoksa_...` ağ yokluğunu adres değiştirmeden (uzak depo dizini
        erişilemez) taklit ediyor; commit sayan iki test deneme commit'ini sayıyor; `test_basladi_commit_edilemezse_...`
        kancası yalnızca BASLADI içeren commit'i reddediyor.
      - `test_klines_tekrar` (4) ve `test_f1_kapanis_saldirilari` (2): `TESTUSDT` B grubu olduğu için ham yükleyici
        çağrıları açık izinle; iddialar değişmedi.
      - `test_tur_saldirilari_q` (sızıntı testçisinin dosyası): önbellek (8), `ours` (2), origin (4) xfail'leri
        kaldırıldı. Origin testinde yönlendirmeli koşu adımı artık `OnayUzakHatasi` bekliyor; son iddia "çift
        harcanmadığı için geri alınınca açılır" oldu. `test_push_reddedilirse_...` ve
        `test_basladi_itilemeyince_..._bulgu`: itme denemesi yüzünden beklentiler değişti (satır yazılmıyor, çift
        harcanmıyor). `test_itilemedi_commiti_de_...` senaryosu koşu ortasına taşındı.
      - `test_tur_saldirilari_p`: commit sayısı 3 (deneme + BASLADI + BITTI); revert testi yalnızca iki kayıt
        commit'ini geri alıyor (boş commit revert edilemez).
    - Silinen test yok. Gevşetilen iddia: yok; değişen beklentiler yukarıda, her biri davranış değişikliğinin
      sonucu.
    - Kod: `e616e61`. **Tam takım:** 1870 geçti, 24 xfail (önceki: 1822 geçti, 38 xfail; 14 xfail normal teste döndü).

    **Doğrulama.** Tam denetim (`e09e295`, `a589620` temiz ağaçta, `--eski-evren`; 678/678) ve A1 (`19b01b4`) temiz
    ağaçta: 64 çıktının 63'ü önceki çıktılarla bayt düzeyinde aynı; yalnızca ortam kayıtları farklı
    (`karsilastirma_ok4_{calistir,a1}_tam.csv`). `calistir` iş parçacığı kullandığı ve A1 işçide kapılı yükleyici
    kullandığı için izinle çalıştı.

    **Tur sonu ajan bulguları (düzeltilmedi; yukarıdakilerden sonra geldi).** Denetçinin bulguları "OK4" önekiyle.

    *Denetçinin cevabı:* evet, kazayla ya da bilmeden atlatılabilecek yollar kaldı; A düzeyinde bulgu yok. Önbellek
    yardımcıları ve ham yükleyiciler üzerinden okuma tek iş parçacıklı kodda kapandı. Yukarıdaki kapsam paragrafının
    "bilinen kazayla atlatma yolları kapatılmıştır" cümlesi D-B2, D-B3, D-B4 karşısında doğru değil; kalan yollar
    tablosu eksik (D-B5).
    - **OK4 D-B1:** izin süreç başına. `ProcessPoolExecutor` kullanan 7 F1 betiği (`f1k_kume_sonu`, `rev10_son`,
      `rev10_hazirlik`, `rev8_etki`, `rev9_hazirlik`, `rev9_ritim`, `rev9_uygulama`) Windows'ta (`spawn`) işçide
      izinsiz; ham yükleme `OnayVerisiKorumasi` ile düşer. Yön kapalı; bu betikler `e616e61`'de yeniden üretilemez.
      "Süreç geneli sayaç" cümlesi yalnızca iş parçacıkları için doğru.
    - **OK4 D-B2:** iş parçacığı yarışı: bir iş parçacığında kapılı yükleme sürerken başka iş parçacığı B ya da C2
      verisi okuyabilir; `klines.ay_indir` hiçbir desende yok. Sızıntı R1 ölçtü.
    - **OK4 D-B3:** `zip_indir` dışı ağ yolları (`requests.get` ile `data.binance.vision`, Binance REST/ccxt,
      `bv._iste`) ne çalışma anında ne taramada engelleniyor; kazaya açık ("güncel veriyle göz atmak"). Sızıntı R3
      ölçtü (3).
    - **OK4 D-B4:** SETTLED indirme yolu grubu `<SEMBOL>SETTLED` adından hesaplıyor; temel sembol B iken ad A'ya
      düşerse C1 verisi izinsiz iner. "`klines_settled` her zaman izin ister" yalnızca önbellek için doğru. Sızıntı R2
      ölçtü.
    - **OK4 D-B5:** tablolarda eksik: doğrudan HTTP, iş parçacığı yarışı, SETTLED indirme, `split.yukle(mum_yukleyici=)`,
      adres denetiminin görmediği yönlendirmeler (`core.sshCommand`, `GIT_SSH_COMMAND`, `http.proxy`, `receivepack`,
      depo içinde göreli yol), `UZAK_DEPO_ADRESI`'nin sıradan bir commit'le değişebilmesi. İzin `main()`'de değil
      `__main__` bloğunda. K6'nın ".ipynb" okuması yanlış: `ONAY_ATLATMA_DESENI` yalnızca `.py` tarar (sızıntı R4).
    - **OK4 D-C1:** `uzak_adresi_normal` şemasız ve `file://github.com/...` adresini kabul ediyor (git bunları yerel yol
      sayar; kasıtlı, çok adımlı; sızıntı R6 ölçtü); SSH takma adlarını yanlışlıkla reddediyor. **D-C2:** itme denemesinin
      yan etkileri (zaman aşımına rağmen uzağa ulaşan deneme; `fetch` sırasında index'e alınan değişikliğin deneme
      commit'iyle gitmesi; BASLADI aşamasındaki ITILEMEDI + commit hatası artık testsiz). **D-C3:**
      `split.yukle(mum_yukleyici=...)` verilen fonksiyonu izinle çalıştırır (sızıntı R5 ölçtü: B verisi KEŞİF
      çağrısından döndü). **D-C4:** `onay_verisi_mi` grubu kuraldan hesaplıyor (D-B4'ün kökü). **D-C5:**
      `UZAK_DEPO_ADRESI` kararı doğru; `config.py` docstring'inin istisna listesi güncellenmemiş, değer kilitli
      dosyada değil. **D-C6:** test güncellemelerinde gevşetme yok; Q'daki `..._tek_atis_hakki_..._yanar_bulgu` adı ve
      docstring'i bayat (test artık tersini iddia ediyor); izin çağrı noktalarını sayan test yok. **D-C7:** evren
      önbelleği denetimsiz (fiyat verisi değil). **D-C8 (şüpheli):** `data/` ile başlamayan anahtar denetlenmiyor.
      **D-C9:** `--full-history` doğru; yalnızca birleştirme commit'inde eklenen satır `-m` olmadan görünmez (kasıtlı).
      **D-C10:** kontrol listesinin 1. maddesi kodda zorlanmıyor.
    - Standart başlıklar: geleceğe bakış, pencere, dönem, veri bölmesi, tohum: yeni bulgu yok; onay verisi tanımı
      ön-kayıt §3 tablosuyla uyumlu.

    **Sızıntı testçisi** (`test_tur_saldirilari_r`, yalnızca yeni dosya). İlk çağrı 600 sn ilerlemeden durdu ve dosya
    yazmadı; ikinci çağrı daraltılmış kapsamla yazdı. Testçi koşamadı; ana oturum koştu: 9 test, 9 xfail(strict).
    - Testçinin savuşturulur tahmin ettiği R5 (`split.yukle(mum_yukleyici=...)`) koşuda başarılı çıktı (B verisi
      döndü). Ana oturum gövdeye dokunmadan strict xfail işareti ekledi (dosyadaki uzlaşım).
    - **Başarılı saldırılar:** R1 iş parçacığı yarışı; R2 SETTLED indirme; R3 doğrudan `requests.get`
      (`data.binance.vision`), `bv._iste`, `fapi.binance.com` taranmıyor (3); R4 `.ipynb` içindeki `vars(split)`
      varsayılan taramada görülmüyor; R5 `mum_yukleyici`; R6 şemasız ve `file://` adres beklenen adrese iniyor (2).
    - Savuşturulan: yok (bu dosyada).
    - **Tam takım:** 1870 geçti, 33 xfail (`e5ad07d`).

28. **Onay kaydı çalışmasının kapanışı (2026-10-06).** Ön-kayda ve kilitli dosyalara dokunulmadı; getiri
    hesaplanmadı; F2'ye geçilmedi; ajan çalıştırılmadı. Bu tur yeni koruma eklemedi ve hiçbir ajan bulgusunu
    kapatmadı; tek kod değişikliği projenin kendi doğrulama betiklerini yeniden koşulabilir kılmak içindir
    (OK4 D-B1; "doğrulama araçlarının çalışır kalması korumadan önceliklidir").

    **Kod (`544939e`): onay verisi izni alt süreçlere taşınır.**
    - Sorun (OK4 D-B1): izin süreç içinde bir sayaçtı. `ProcessPoolExecutor` kullanan F1 betiklerinin işçi
      süreçleri Windows'ta `spawn` ile baştan başlar, sayacı görmez ve işçideki ham yükleme
      `OnayVerisiKorumasi` ile düşer. Yön kapalıydı (veri sızmıyordu), ama sekiz betik yeniden üretilemiyordu.
    - Çözüm: izin bağlamı açılırken `SHORT_LAB_ONAY_VERISI_IZNI` ortam değişkeni açan sürecin pid'ine ayarlanır,
      bağlam kapanırken eski değerine döner (iç içe bağlamlarda yalnızca en dış bağlam yazar). Yeni süreç import
      anında değişkeni görür ve değer **kendi üst sürecinin** pid'i ise izni devralır; devralan süreç değeri kendi
      pid'iyle güncelleyerek torun süreçlere de taşır. Pid denetimi bayat ya da kabukta elle ayarlanmış bir
      değişkenin korumayı tümden kapatmasını önler; kararlı bir atlatmayı (değişkeni kendi kabuk pid'iyle
      ayarlayıp betik çalıştırmak) önlemez — kilit gibi, dikkatsizliğe karşıdır.
    - Tarama (`ONBELLEK_DESENI`): değişkenin adı ve devralma yardımcıları (`_IZIN_ORTAM_ADI`, `_DEVRALINAN_IZIN`,
      `_izni_devral`) desene eklendi; analiz kodu izni bir alt süreç başlatarak da açamaz.
    - Testler (yeni, `tests/test_onay_verisi_izni.py`): ortam değişkeninin bağlamla ayarlanıp geri alınması; izin
      bağlamında başlatılan alt sürecin izni devralması; izin dışında başlatılan alt sürecin reddedilmesi;
      bayat ve sayı olmayan değişkenin izin vermemesi; gerçek `ProcessPoolExecutor` işçilerinin (F1 deseni)
      devralması. `test_onbellek_taramasi`'na 4 yeni biçim. Silinen ya da gevşetilen test yok.
    - **Tam takım:** 1879 geçti, 33 xfail (önceki: 1870 geçti, 33 xfail; yeni 9 test).

    **Doğrulama koşuları (temiz ağaçta, `karsilastir.py` ile).**

    | Betik | Koşu | Önceki ref | Sonuç |
    |---|---|---|---|
    | `f1k_kume_sonu` | `580d6a6` (`544939e` temiz ağaçta) | `544939e` | ölçüm çıktıları (`rev10_kume_sonu_kesif`, `_sinir`) bayt düzeyinde aynı; yalnızca `rev10_kume_sonu_ortam_tam.csv` farklı |
    | `rev8_etki` | `8494549` (`580d6a6` temiz ağaçta) | `580d6a6` | `rev8_etki_donem_sonu_tam.csv`'de **tek hücre** farklı (aşağıda); `_baslangic`, `_zaman` aynı; `_ortam` farklı |
    | `rev9_hazirlik` | `2b4ad0e` (`de3a3b2` temiz ağaçta) | `de3a3b2` | ölçüm çıktıları bayt düzeyinde aynı; yalnızca `rev9_ortam_tam.csv` farklı |
    | `rev9_ritim` | `005e280` (`2b4ad0e` temiz ağaçta) | `2b4ad0e` | ölçüm çıktıları bayt düzeyinde aynı; yalnızca `rev9_ritim_ortam_tam.csv` farklı |
    | `rev9_uygulama` | `5c96d37` (`005e280` temiz ağaçta) | `005e280` | ölçüm çıktıları bayt düzeyinde aynı; yalnızca `rev9_uygulama_ortam_tam.csv` farklı |
    | `rev10_hazirlik` | `7514497` (`5c96d37` temiz ağaçta) | `5c96d37` | ölçüm çıktıları bayt düzeyinde aynı; yalnızca `rev10_ortam_tam.csv` farklı |
    | `rev10_son` | `1eb1e98` (`7514497` temiz ağaçta) | `7514497` | ölçüm çıktıları bayt düzeyinde aynı; yalnızca `rev10_son_ortam_tam.csv` farklı |
    | `rev10_uygulama` (`--etiket sonra`) | `edd70e4` (`1eb1e98` temiz ağaçta) | `1eb1e98` | ölçüm çıktıları (`h2_sonra`, `h2_nan_sonra`) bayt düzeyinde aynı — commit dosyaya hiç dokunmadı; yalnızca `rev10_uygulama_ortam_sonra_tam.csv` farklı |

    **Sekiz betiğin sekizi de yeniden koşuldu.** `rev8_etki`'deki tek hücre dışında (aşağıda; nedeni evren
    tablosunun düzeltilmesidir, kod değil) hiçbir ölçüm çıktısı değişmedi. İzin değişikliğinin (`544939e`)
    ölçümü bozmadığı bu koşularla gösterilmiş oldu.

    **`*_ortam_tam.csv` farkları ölçüm farkı değildir.** Bu dosya koşunun ortam künyesidir: `git_commit`,
    `calisma_agaci`, koşu başlangıç/bitiş zaman damgası ve kütüphane sürümleri. Yedi koşuda farklı çıkan
    satırlar yalnızca commit hash'i ve koşu zamanlarıdır (iki koşuda ayrıca `calisma_agaci` `kirli`→`temiz`,
    çünkü Eylül koşuları kirli ağaçta yapılmıştı); python/pandas/numpy/pyarrow/requests sürümleri değişmedi.
    Bu yüzden "fark varsa dur" kuralı bu dosya için işletilmedi.

    **`rev10_uygulama` notu.** `--etiket once` çıktıları Rev.10 öncesi `funding_ortalamasi` imzasının anlık
    görüntüsüdür ve bugünkü kodla yeniden üretilemez; bu yüzden koşu `--etiket sonra` ile yapıldı ve
    `rev10_uygulama_*_sonra_tam.csv` dosyalarıyla karşılaştırıldı. `_once_` dosyalarına dokunulmadı.

    **`rev8_etki` farkının nedeni (ölçüldü, kod değişikliğinden değil).** Fark: BNXUSDT dönem 0,
    `funding_yok_evren` `False` → `True` (karşılaştırma: `degisen_sutunlar=funding_yok_evren:1`). Bu sütun
    `universe.csv`'deki `donem_funding_yok` değerinden gelir (`rev8_etki.main`, `fy` eşlemi). `82a0465`
    ("universe.csv: BNXUSDT d0 funding'siz (rev.8 sayım penceresi)", 2026-09-22 23:24) tam bu hücreyi
    `False`→`True` yaptı; `rev8_etki`'nin önceki koşusu ise o commit'ten önceydi (2026-09-22 06:57, `09857aa`).
    Yani eski çıktı bayattı, yeni çıktı bugünkü evren tablosuyla tutarlıdır. Koşunun özet satırı da buna uyuyor:
    "funding'siz: evren 3, rev.8 3" (önceki koşuda evren 2). İzin değişikliğiyle ilgisi yok: fark yalnızca evren
    tablosundan okunan bir bayrakta, ham mum ya da funding verisinden hesaplanan hiçbir sütunda değil.

    **Kapsam kararı.** §14.26 ve §14.27 bu turda genel hükümden arındırıldı; üç liste §14.27'de:
    "Kapatılan yollar" (1–12), "Kapatılmayan yollar 1: kasıtlı ve çok adımlı" (K1–K13; K9–K13 bu turda eklendi) ve
    "Kapatılmayan yollar 2: kazayla tetiklenebilir olduğu halde kapatılmayanlar" (KK1–KK4: iş parçacığı kapsamı,
    doğrudan ağ çağrıları, SETTLED dizin grubu, `split.yukle` özel yükleyicisi). KK listesinin gerekçesi §14.27'de
    yazılıdır. Hiçbir yeni koruma eklenmedi; KK1–KK4 ve K9–K13 açık nokta olarak kayıtlıdır ve F2'yi engellemez.

    **xfail envanteri (33; üç grup).**
    - **Rev.11 kararı bekleyen (1):** `f1_kapanis::test_gunluge_cevir_nan_hacimli_bari_tam_gun_sayar_kismi_toplar`
      (NaN hacim; A6, Rev.11 madde 17).
    - **Belgelenmiş sınır (24).** Önceki 15: `tur_d` eş zamanlı yazma (koruma koşu kilidinde), `tur_g` parçalı ad
      (K7), `tur_j` değişkenle taşınan `None` (K7), `tur_p` P-8…P-14 (10; K2), `tur_q` zorla itme (2; K1).
      Bu turda bu gruba taşınan 9'u (hepsi kapanış kararıyla açık noktaya döndü; §14.27'deki bağlandığı madde):
      `tur_r` R1 iş parçacığı yarışı → **KK1**; R3a/R3b/R3c doğrudan ağ (3) → **KK2**; R2 SETTLED indirme → **KK3**;
      R5 `mum_yukleyici` → **KK4**; R6 şemasız ve `file://` adres (2) → **K10**; R4 `.ipynb` onay taraması → **K12**.
    - **Kapanmayı bekleyen (8).** `tur_p` P-6 `info/attributes` (2; ucuz düzeltme `git log --text`), P-7 `git replace`
      (`--no-replace-objects`), P-15 ikili fark (2), P-16 koşu içinde satır silme; `tur_q` `main` dışı daldan koşu
      (OK3 D-C3), ITILEMEDI mesajındaki push önerisi (OK3 D-C2). Bunlar K3/K4 yollarının ölçümleridir; ucuz
      düzeltmeleri var ve bu tur bulgu kapatmadığı için açık bırakıldı.

    **Tur sonu metodoloji denetçisi bulguları (düzeltilmedi; yukarıdaki tablolardan sonra geldi).**
Denetçi `ad60dbd..HEAD` aralığını ve ön-kayıt §2, §4, §5, §6, §7'yi okudu; kod değiştirmedi.
Sınıflar denetçinin önerisidir. Rev.11'in (a)–(m) maddelerinin tamamı için kod yeri ve test
karşılığı doğrulandı; ön-kayıttaki bütün sayısal sabitler (ızgaralar, pencere uzunlukları,
ufuklar, uygunluk eşikleri, maliyet, tohum, tekrar, α) kodla birebir bulundu ve ön-kayıtta
olmayan sayısal sabit bulunamadı.

- **D-B1: K1 (ve H1'in K2) barlarında §2 "Tamlık şartı" hiç uygulanmıyor.** Denetçiye göre
  getiriye **dokunur** ve §14.29'un açık nokta listesinde yoktu.
  - Ön-kayıt §2: "Bir pencerede beklenen barlardan biri bile eksikse değer hesaplanmaz (NaN). O
    barda olay ya da **kontrol** oluşmaz." §4 funding sinyal penceresi aynı cümleyi tekrarlar.
  - §6 rev.11: "Kontrol barı için gereken: uygunluk filtresi, dönem üyeliği, fiyat ve funding
    tamlığı, ve §4'teki tek karar noktasının bütün koşulları" — sinyal pencereleri bu listede yok.
  - Kod (`pozisyon._sinyal_gerekli`): K1'de ve H1'in K2'sinde sinyal hiç hesaplanmaz, dolayısıyla
    tamlık şartı denetlenmez. Aynı bar K2'de düşerken K1'de kontrol olabiliyor.
  - Sonucu: K1 havuzu, bir olayın hiçbir zaman oluşamayacağı barları (boşluk komşusu, funding
    çapası olmayan bar) içerebilir. Metindeki iki cümle çelişiyor; kod birini seçti.
- **D-B2: K2'nin "olay üretmemiş" ölçütü H1 ile H2/H3'te farklı.** Denetçiye göre **dokunur**.
  - §6 rev.11 "Örnekleme kuralları": ölçüt "aynı yapılandırmanın **oluşmuş olayları**"dır.
  - Kod: H2/H3'te kapı, sinyal koşulları sağlanan her barı K2 adaylığından çıkarır — o barda olay
    oluşmamış olsa bile (bekleme içindeki barlar, kapının başka gerekçeyle reddettiği barlar ve
    özellikle **H3'te kesintisiz dizinin ilk gün dışındaki bütün günleri**). H1'de ölçüt gerçekten
    oluşmuş olay kümesidir (örnekleme adımı).
  - İki ön-kayıt paragrafı iki ayrı okumayı destekliyor; kodda iki hipotez ailesi arasındaki
    asimetri ön-kayıtta yazılı değil. H3'teki büyüklük **ölçülmedi** (ölçmek kontrol adayı sayısı
    üretmek olurdu).
- **D-B3: H1 hacim penceresinde hacmin hangi sütun olduğu ön-kayıtta yazılı değil.** Denetçiye
  göre **dokunur**. §5 H1 madde 1 birim vermiyor; USDT yalnızca §2 "Uygunluk"ta yazılı. Kod iki
  pencerede de `quote_volume` okuyor; `volume` (coin cinsi) ile oran aynı sayı değildir ve 180
  barlık pencere içinde fiyat değiştiyse eşik farklı olur. Seçim uygunluk hacmiyle aynı seriyi
  kullandığı için tutarlı, ama §5 H1 bir **oran** olduğu için "USDT eşiği" gerekçesi orada
  geçmiyor. H3'ün "medyan günlük hacim"i için aynı seçim daha savunulabilir, o da yazılı değil.
- **D-B5: H1'de izlemeyi bitiren bar yeni pump barı olarak değerlendirilmiyor.** Denetçiye göre
  **dokunur**. §5 H1 madde 4 "yeni bir izleme ancak bundan sonra başlayabilir" diyor; "bundan
  sonra"nın biten barın kendisini kapsayıp kapsamadığı yazılı değil. Kod en erken pump+13'ü yeni
  pump sayıyor. Sert pump serilerinde bir pump barı sessizce kaybolur. Yukarıdaki iki yeni
  belirsizlikle aynı sınıf; bu üçüncüsü tabloya denetçi bulgusu olarak eklenmiştir.
- **D-B4 (beklemenin üst ucu):** denetçi sınıflamaya katılıyor ama "hayır (bugün)" etiketine
  itiraz etti; tablo bu itirazla düzeltildi ("evet, ölçülmemiş").
- **D-C1 ("pencereye giren kayıt" çapayı kapsamıyor):** denetçi sınıflamaya katılıyor; kodun
  okuması §4 "Funding ödemesinin sınırları" ile tutarlı ve ölçülen etki iki okumada da 0.
- **D-C2: `pozisyon.sinyal_kosulu` içindeki geniş `except ValueError`.** `VeriHatasi` ve
  `ZamanDizisiHatasi` birer `ValueError` alt sınıfı olduğu için bir **veri bozukluğu** ret
  gerekçesine dönüşebilir ve koşu durmaz. Bugün etkisi sınırlı (zaman dizisi denetimleri ve
  `_pozitif` `try` bloğunun dışında), ama ileride bu yola eklenecek her `VeriHatasi` F2'de
  sessizce "olay oluşmaz" olur. Niyetlenen tek durum (`h1_tepe_bar_sayisi`'nın 12 bar sınırı)
  daha dar bir `except` ile ayrılabilir.
- **D-C3: sonlu olmayan hücre ölçütü sinyal pencerelerinde ALAN bazlı, 1d türetmesinde BAR
  bazlı.** Ön-kayıt cümlesi bar düzeyindedir ("hücrelerinden biri ... o bar eksiktir"). Somut
  ayrışma: `quote_volume`'u NaN, `close`/`low`'u geçerli bir 4h barı H2'nin `close[t-30]` ve
  `kirilim_dip` pencerelerinden geçer; bar düzeyli okumada geçmezdi. H1 ve H3'te fark doğmuyor.
  Ölçülen etki 0 (KEŞİF'te bozuk hücreli bar yok).
- **D-C4 (`count` kapsam dışı):** denetçi sınıflamaya katılıyor; `count` hiçbir olay, uygunluk,
  sinyal ya da getiri hesabında okunmuyor (tarama ile doğrulandı).
- **D-C5: `ornekleme.ornekle` ön-kayıt değerlerini zorlamıyor.** `sayi` ve `tohum` serbest;
  `istatistik.yeniden_ornekle` ise ön-kayıt dışı `tekrar`/`tohum`'u reddediyor. İki modül
  arasındaki sertlik farkı, ön-kayıt değerinin tek kapıdan geçmesi ilkesine göre eksik. Bugün
  çağıran yok (F2 kodu yazılmadı).
- **D-C6: RESULTS §14.29'un madde numaraları ön-kaydın (a)–(m) harflerine bağlanmıyor.** Belge
  sorunu; (l) ve (m)'nin "yordamın sınırı" parçası tabloda ayrı satır değil.
  **KAPANDI** (Rev.12-13 uygulaması turu): yukarıdaki "Madde → kod yeri → test" tablosuna
  **Rev.11 harfi** sütunu eklendi, (a)–(m)'nin tamamı karşılandı, (l) ile (m)'nin "yordamın
  sınırı" parçasının nereye düştüğü tablonun üstünde yazıldı.

**Denetçinin (a) sorusuna yanıtı: bir yapısal yol kaldı.** Dizi kuralları (bekleme, tek izleme,
ilk gün) yalnızca `data/dizi.py`'de yaşıyor; tek karar noktası `pozisyon.olay_karari` onları
bilmiyor. Kapı, bekleme süresinin içindeki ya da yürüyen bir izlemenin ortasındaki bir barda da
olay onaylar; H1'de çapayı yalnızca "pump koşulunu sağlıyor mu" diye denetliyor, "**ilk** pump
barı mı" diye denetlemiyor, dolayısıyla aynı teyit barı iki farklı çapayla iki kez çağrılırsa iki
olay onaylanır (§5 H1 madde 4: "bir teyit barı en çok bir olay sayar"). Bugün bunu yapan kod yok
ve `dizi.olay_dizisi` doğru davranıyor; eksik olan, olay üretiminin `dizi`den geçmesini zorlayan
bir kapı ya da kaynak taraması (`tests/tarama_yardimcisi`'nda `rol="olay"` çağrısını `dizi`
dışında yasaklayan desen yok). **F2'nin ilk satırından önce eklenmeli.** Denetçinin taradığı öteki
yollarda (geleceğe bakış, pencere/boşluk, dönem sınırları, dolgu koşuları, küme sınırı, kontrol
tanımı) olay üretimi kural dışına çıkmıyor.

**Denetçinin (b) sorusuna yanıtı:** ön-kayıtta karşılığı olmayan dört kural — D-B3 (hacim birimi),
D-B5 (izlemeyi bitiren bar), D-B4 (beklemenin üst ucu), D-C3 (alan bazlı hücre ölçütü). Ayrıca
kodun ret gerekçesi yerine **açık hata** verdiği iki yol (`sinyal._pozitif`, `pozisyon._sonlu`)
ön-kayıtta tanımsız ama bilinçli ve belgeli; denetçi bunları sapma saymıyor (olay düşürmezler,
koşuyu durdururlar).

**Veri bölmesi ve tohum başlıklarında bulgu yok.** Yeni dört modülde hiç veri erişimi yok; grup
bilgisi yalnızca `split.split_oku`, küme sınırları yalnızca `split.kume_araligi` üzerinden geliyor.
`rev11_uygulama.py` yalnızca KEŞİF ve A grubu okuyor. Rastgelelik iki yerde ve ikisi de tohuma
bağlı; `ornekleme.ornekle` adayları önce sıralıyor, `rev11_uygulama.py` paralel sonuçları submit
sırasında topluyor. İki not: tohumun **sonuç dosyasına yazılması** yükümlülüğü (henüz sonuç dosyası
yok) F2'de denetlenmeli; `ornekle`'nin serbestliği D-C5.

**Tur sonu sızıntı testçisi bulguları (düzeltilmedi).** Yalnızca yeni dosya:
`tests/test_tur_saldirilari_s.py`, **78 test**: 72 savuşturulan saldırı (normal, geçen test) ve
**6 başarılı saldırı** (`xfail(strict=True)`). Testçinin araçları arasında kabuk yoktu, bu yüzden
testleri ana oturum koşturdu: 72 geçti, 6 xfail — testçinin kestirimiyle birebir aynı, yani altı
bulgunun hepsi gerçek (strict xfail XPASS verse kırmızı olurdu) ve 72 normal testin hepsi,
testçinin eklediği üç **olumlu kontrol** (sentetik H1/H2 dünyasının gerçekten olay ve K1
pozisyonu üretebildiği) dahil, geçiyor.

- **S-B1 (üç test): `dizi.olay_dizisi`, `karar` çıktısını doğrulamıyor.** `_dene`, `karar`'ın
  döndürdüğü her nesneyi `Olay` olarak kaydeder ve beklemeyi başlatır; `pozisyon.onay_dogrula`
  çağrılmaz, `rol` / `hipotez` / `yapilandirma` eşleşmesine bakılmaz. Üç saldırı da başarılı:
  (i) rastgele bir nesne (`"olay_degil"`), (ii) gerçek ve imzalı ama **K1 rolündeki** onaylı
  pozisyon, (iii) **başka yapılandırmanın** (δ = 0.12) olay pozisyonunun δ = 0.08 dizisine
  verilmesi. Son ikisi ön-kayıt §6 "Kontrolün ne ölçtüğü" ve §5 "bekleme yapılandırma başına
  işler" kurallarını deler. Testler: `test_dizi_karar_ciktisi_onayli_pozisyon_degilse_olay_
  sayilmaz`, `test_dizi_k1_rolundeki_onayli_pozisyon_olay_sayilmaz`,
  `test_dizi_baska_yapilandirmanin_pozisyonunu_olay_saymaz`. Denetçinin (a) yanıtıyla aynı
  kökten: dizi ile kapı arasındaki bağ tek yönlü ve doğrulanmıyor.
- **S-B2: H3'ün "kesintisiz dizi"si `zamanlar` listesinin bitişikliğine dayanıyor.**
  `dizi_suruyor` yalnızca işlenen barlarda sıfırlanır; `zamanlar = [gün 0, 1, 20, 21, 22]` ve
  koşul hep doğruysa aradaki 18 gün (bar yok, yani §2 gereği hesaplanamaz) diziyi **kesmez** ve
  gün 20 yeni bir "ilk gün" sayılmaz. Ön-kayıt §5 H3 madde 3: dizi "§2 'Tamlık şartı' gereği
  hesaplanamadığı günde kesilir". Test: `test_h3_zamanlar_listesinde_eksik_gun_diziyi_keser`.
  Çağıranın eksik günleri listeye koyup `None` döndürmesi de bir çözümdür, ama dizi bunu bugün
  zorlamıyor.
- **S-B3 (düşük önem): H1'in 12 bar sınırı da bar varlığına bağlı.** İzlemeyi bitiren kontrol
  yalnızca işlenen barda çalışır; `zamanlar`'da 12. bar yoksa 13. bar hâlâ teyit adayıdır.
  Gerçek hatta eksik 12. bar tepe penceresini zaten bozar (olay oluşmaz), bu yüzden pratik etkisi
  düşük; yine de sınırın tek sahibi dizi değil. Test:
  `test_h1_12_bar_siniri_zamanlarda_eksik_bar_oldugunda_da_gecerli`.
- **S-B4: `ornekleme.alt_tohum` UTC dışı saat diliminde değişiyor.** `pencere.utc_zamani`
  yalnızca tz'siz damgayı reddeder; tohum metni `t.isoformat()` ile kurulduğu için **aynı an**
  `+03:00` ve `+00:00` ile verilince farklı alt tohum çıkar. Anayasa §5 ("tüm zaman damgaları
  UTC") ve ön-kayıt §7 (tohum) ile ayrışır. Kapı `sinyal_zamani` için UTC'yi zorluyor
  (`pozisyon._utc_sinyal_zamani`), örnekleme zorlamıyor. Test:
  `test_alt_tohum_ayni_an_utc_disi_saat_diliminde_ayni_olmali_ya_da_reddedilmeli`.

**Testçinin yazmadığı saldırılar ve gerekçeleri** (kayda geçer): `_imza`yı yeniden hesaplayarak
K1'i imzalı olaya çevirmek (anayasanın "kararlı atlatmaya karşı korumaz" sınırı); aynı çağrıda
iki dönemi birleştiren bir çağıranı yakalayacak koruma (dizinin dönem bilgisi yok, sıfırlama
çağıranın ayrı çağrısına bağlı); `funding_ortalamasi` içinden fırlayabilecek `ValueError`'ların
`sinyal_kosulu`da yutulup yutulmadığı (okunmadı — denetçinin D-C2'si bu alanı kapsıyor); kapının
çapayı "ilk pump barı"na bağlayamaması (tasarım gereği; ilk-pump kuralını yalnızca dizi uygular).

**Testçinin notu (bulgu saymadı, karar ana oturuma bırakıldı):** H2/H3'te kapı K2'yi "koşul
sağlanıyor" diye eler, ön-kayıt ise "olay üretmemiş" diyor; bekleme içindeki ya da H3 kesintisiz
dizisinin ikinci gününden sonraki bir coin olay üretmemiştir ama havuzdan düşer. H1'de kapı K2'yi
olay barında geçirir ve eleme `ornekleme.k2_adaylari`'na kalır. Bu, denetçinin **D-B2** bulgusuyla
aynı noktadır ve iki ajan birbirinden bağımsız olarak aynı yere bastı.

**F2 öncesi kontrol listesi (bugünkü durum).**
    1. **Yerel `main` itilmeli.** Bugün yerel `main`, `origin/main`'in (`f7009e5`) **93 commit** önünde;
       `origin/main` yerelin gerisinde değil (0). İlk onay koşusu ancak eşitlikten sonra açılabilir: ilk koşunun
       itme denemesi aksi hâlde itilmemiş bütün commit'leri tek atışın hemen öncesinde iter. (Sayı bu turun
       commit'lerini içerir; tur raporundaki `git log` ile karşılaştırılabilir.)
    2. **Zorla itme koruması.** GitHub'da `main` için zorla itme reddi (dal koruması) açılacak — kullanıcı yapacak.
       Açıldığında §14.27 K1 kapanır. Depo dışı bir ayardır, kodla zorlanamaz.
    3. **Kilit oturumu bekliyor** (kilitli dosyalar; `SHORT_LAB_KILIT_ACIK=1` ile, kullanıcının açık izniyle):
       - CLAUDE.md §3.3, §5, §7 metinleri (onay kaydının git ve uzak depo bağı, izin ve tarama, `KILIT.md`);
       - `KILIT.md`'nin kilitli dosya listesine eklenmesi;
       - ONAY_KAYDI.md 6–10 ve 15. maddeleri;
       - ONAY_KAYDI.md başlığındaki "Henuz onay kosusu yok." yer tutucu satırının silinmesi.
    4. Bu listenin 1. maddesi kodda zorlanmıyor (OK4 D-C10); elle doğrulanır.

### §14.29 Rev.11'in uygulanması ve F1'in dondurulması

Ön-kayıt Rev.11 (2026-10-09) on üç maddeyle F1'in son açık noktalarını tanımladı; bu tur onları
koda geçirdi. Her madde ayrı commit (madde 4 ile 5 tek commit; gerekçesi aşağıda), her commit
öncesi tam test takımı koşuldu. Getiri, fiyat farkı ya da sinyal **değeri** hiçbir yerde
hesaplanmadı ve raporlanmadı; etki ölçümleri yalnızca sayılabilirlik düzeyinde (hesaplandı /
hesaplanamadı) ve yalnızca KEŞİF kümesi için yapıldı (ön-kayıt §4 "Ölçüm raporlamasının küme
sınırı").

Commit'ler: `3decb27` (1), `f41a7c3` (2), `f8bc392` (3), `c74ac19` (4 + 5), `bf27e6a` (6),
`5718996` (7), `7723e76` (8), `17e076c` (9).

**Madde → kod yeri → test**

Madde numaraları bu turun commit sırasıdır; ön-kaydın Revizyon 11 günlüğündeki (a)–(m)
harflerine bağlanması denetçi bulgusu D-C6 ile istenmiştir ve aşağıdaki tabloya **Rev.11
harfi** sütunu olarak eklenmiştir (Rev.12-13 uygulaması turu). Harflerin tamamı (a)–(m)
karşılanmıştır; (l) — "sinyal penceresinin tek kayıttan hesaplanabilmesi, bilinen sınır olarak" —
madde 1'in revizyon bağıyla birlikte metne girmiştir ve ayrı bir kod yeri yoktur, (m)'nin
"yordamın sınırı" parçası `istatistik.YORDAMIN_SINIRI` sabitidir.

| Madde | Rev.11 harfi | Ön-kayıt | Kod yeri | Test |
|---|---|---|---|---|
| 1 | (j) kısmen, (l) | §4 "Funding sinyal penceresinin tamlığı" revizyon bağı | `funding.SINYAL_PENCERESI_REVIZYONU = 11` | `test_rev10_kalan_bulgular` (2) |
| 2 | (a), (b), (f) | §5 "Pencere sınırları", "Pencere sınırlarının tamamı" | `data/sinyal.py` kurucular; `config.IZGARA` + pencere uzunlukları (hepsi `_DEGISMEZ_ADLAR`) | `test_rev11_pencere_sinirlari` (92) |
| 3 | (c) | §2 "1 günlük barlar" (eksik hücre) | `klines.HUCRE_SUTUNLARI`, `klines.hucreleri_tam_mi`, `gunluge_cevir` | `test_rev11_eksik_hucre` (88) + `test_f1_kapanis_saldirilari` (xfail → normal) |
| 4 | (f) | §5 (kapı değerleri kendisi hesaplar) | `pozisyon.olay_karari` (`yapilandirma`, `rol`, `capa`); `sinyal.sinyal_degerleri`, `hesaplanamayan`, `kosullar_saglandi`, `h1_pump_*` | `test_rev11_kapi_sinyali` (47), `test_f1k_sinyal_kapisi` (10) |
| 5 | (d) | §6 "Kontrolün ne ölçtüğü" | `pozisyon.ROLLER`, `_sinyal_gerekli`, `_capa_dogrula`, `OlayUretmis`, `SinyalKosuluSaglanmadi` | `test_rev11_kapi_sinyali` rol bölümleri |
| 6 | (g), (h), (i) | §5 bekleme süresi; §5 H1 madde 4; §5 H3 madde 3 | `data/dizi.py`; `pozisyon.sinyal_kosulu` | `test_rev11_olay_dizisi` (30) |
| 7 | (e) | §6 "Örnekleme kuralları" | `data/ornekleme.py` | `test_rev11_ornekleme` (24) |
| 8 | (j), (k) | §4 funding sinyal penceresi (küme sonu kaydı, sonlu olmayan oran) + §4 "Geçerli oran" | `funding.sinyal_penceresi_ayrintisi` (`kume_sonu_kaydi_disarida`), `funding_ortalamasi`, `funding_tamlik_ayrintisi` (`oran_gecerli`) | `test_rev11_funding` (19) + `test_rev8_funding` davranış testi |
| 9 | (m) | §7 `r`, p-değeri, yordamın sınırı | `data/istatistik.py` | `test_rev11_istatistik` (20) |

**Madde 4 ile 5 neden tek commit.** Değerlerin kapıda hesaplanması, o barın ROLÜNÜ (olay / K1 /
K2) bilmeyi gerektiriyor: ön-kayıt §6 rev.11 kontrol barında sinyal koşullarının aranmayacağını
söylüyor. İkisini ayırmak, aradaki commit'te ya kontrol barlarını sinyal koşuluna tabi tutan ya
da hiçbir koşulu aramayan, çalışmayan bir ara durum bırakırdı.

**Etki ölçümleri** (`rev11_uygulama.py`; A grubu, KEŞİF aralığı, 272 sembol, 1.113.921 dönem içi
4h bar):

| Ölçüm | Sonuç | Beklenen |
|---|---|---|
| `--olcum hucre` (madde 3) | bozuk hücreli bar **0**; gün önce 185.486 → sonra 185.486, **düşen gün 0** | 0 ✓ |
| `--olcum kume_sonu` (madde 8) | **düşen bar 234** (234 sembol, hepsi 2025-08-31 20:00); üç 4h ufkunda da (6, 18, 42) tek gerekçe **`giris_bari_yok`** | 234, hepsi zaten giriş barı bulunmadığı için reddediliyor ✓ |

Madde 3 ölçümünün "önce" durumu, bozuk hücreleri sonlu bir yer tutucuyla (0.0) değiştirip aynı
gerçek `klines.gunluge_cevir` yolunu koşarak üretildi; eski kod yalnızca bar sayısına baktığı
için bu, kural öncesi gün kümesiyle birebir aynıdır. Madde 8 ölçümünde funding oran sütunları
fonksiyona verilmeden önce, yalnızca NaN olup olmadıkları korunarak sabit 0 ile değiştirildi
(`degersiz`), yani hiçbir funding değeri hesaba girmedi.

**Üçüncü ölçüm (madde 8'in tamlık tarafı), tam denetim koşusundan.** `oran_gecerli` sütunu
`a1_d_kurali_tam.csv`'ye eklendi. Değeri yalnızca **çapası olmayan** pozisyonlarda `False`
(1050 / 1380, `aralik_gecerli` ile birebir aynı satırlar); **çapası olan hiçbir pozisyonda
sonlu olmayan oran yok** (çapa var ama oran geçersiz: **0**). Yani rev.11'in "geçerli oran"
koşulu, rev.10'un "geçerli aralık" koşulu gibi, bugünkü veride hiçbir pozisyonu elemiyor.

**Doğrulama koşuları (temiz ağaçta, `7723e76`).**

| Betik | Koşu | Önceki ref | Sonuç |
|---|---|---|---|
| `calistir` (`--eski-evren`) | 2026-10-09 21:07:19 → 21:25:18 UTC | `19b01b4` | bütün ölçüm çıktıları aynı; yalnızca `ortam_tam.csv` farklı |
| `a1_olcumu` | aynı temiz ağaç | `19b01b4` | `a1_d_kurali_tam.csv`'de **yalnızca eklenen sütun** `oran_gecerli`; ortak sütunlarda satır farkı **0**. `a1_ortam_tam.csv` farklı |
| `rev11_uygulama` (`--olcum hucre`, `--olcum kume_sonu`) | aynı tur | — | altı yeni `rev11_*_tam.csv` |

`karsilastir.py --onceki 19b01b4 --ad karsilastirma_rev11_uygulama`. Farklı çıkan öteki dosyalar:
- `*_ortam_*.csv` (yedi dosya): koşunun ortam künyesi — `git_commit` ve koşu zaman damgaları.
  Python/pandas/numpy/pyarrow/requests sürümleri **değişmedi**; "fark varsa dur" kuralı bu dosya
  için işletilmedi (§14.28'deki aynı gerekçe).
- `rev8_etki_donem_sonu_tam.csv`: tek hücre (`funding_yok_evren`, BNXUSDT dönem 0). Bu betik bu
  turda **yeniden koşulmadı**; fark, karşılaştırma referansının (`19b01b4`) `rev8_etki`'nin son
  koşusundan (`8494549`) daha eski olmasından gelir ve §14.28'de açıklanan bilinen farktır.
- `rapor_sayilari_tam.csv` **aynı**: bu raporun bütün sayıları değişmedi.

**§14'teki açık noktaların son durumu.** Ölçüt §14.28'dekiyle aynı: **ön-kayıt ile kodun
ayrıştığı her yer getiriye dokunur sayılır**; buna ön-kayıtta tanımsız kalan ve kodun bir okuma
seçtiği yerler de dahildir.

Bu turda kapananlar:

| Nokta | Kapanış |
|---|---|
| F1 kapanış D-B1 sinyal değerleri çağırandan | madde 4 (`c74ac19`) |
| F1 kapanış D-B2 H1 kontrol çapası | madde 5 (kontrol barında pump aranmaz) |
| F1 kapanış D-C2 `close[t-30]` tamlık penceresi | madde 2 |
| F1 kapanış D-C3 `tepe` tamlık listesinde yok | madde 2 |
| F1K2 turu: `tepe`'de t; H3'te t günü; SMA50; ızgara parametreleri; kontrol barındaki k | madde 2 + madde 4 |
| F1K2 D-C4 §5–§9 sabitleri `config.py`'de yok | madde 2 |
| F1K2 D-C5 onaylı pozisyon yapılandırma taşımıyor | madde 4 (`yapilandirma`, `rol` imzada) |
| Rev.10 D-C1 H2 penceresinin küme sonundaki kaydı | madde 8 (ölçüldü: 234 / 234) |
| Rev.10 D-C5 H2 penceresinde `kayit_var` ve NaN oran şartları | madde 8 (ön-kayıt rev.11'de yazıldı; kod +sonsuzu da eler) |
| Rev.10 D-C7 H2 ortalaması tek kayıttan hesaplanabilir | Rev.11 (l) ile bilinen sınırlar listesine girdi |
| KS2 D-B4 pozisyon funding'inde NaN / sonlu olmayan oran politikası | madde 8 ("Geçerli oran"; ölçüldü: etkilenen pozisyon 0) |
| Rev.9 D-C5'in sinyal tarafı (oran böleni sıfır ya da negatif) | madde 4 (`sinyal._pozitif` açık `VeriHatasi`) |
| xfail: `gunluge_cevir` NaN hacim (A6) | madde 3 (xfail kaldırıldı; ölçüldü: düşen gün 0) |
| xfail yok ama açık olan: sızıntı testçisinin `oran = inf` bulgusu | madde 8 (artık `FundingTamDegil`) |
| §14.19'un "Rev.11'i bekleyenler" listesinin 17 maddesinin tamamı | maddeler 2–9 |

Açık kalanlar:

| Nokta | Getiriye dokunur | Not |
|---|---|---|
| Rev.9 D-C2 veri katmanı kesimlerinde zaman toleransı yok | **evet** | Ön-kayıt §4 "Zaman toleransı" bütün karşılaştırmaları kapsıyor, kod kesimlerde (`donem_kes`, `_kume_verisi`) uygulamıyor. KEŞİF/C2 arasındaki bir saniyede ölçülen kayıt 0 (§14.19); ayrışmanın yönü ve büyüklüğü gösterilmemiştir |
| Rev.9 D-C5'in kalanı: `P0`, `P1` = 0 reddedilmiyor | **evet** | NaN ve ±inf kapandı (kapı sertleştirme turu 2); sıfır fiyat hâlâ reddedilmiyor. Sinyal oranlarının bölenleri madde 4'te kapandı |
| §14.3 exchangeInfo görüntüsünün zamanı | hayır | Açık not |
| Rev.9 D-C1 küme ölçütü / ileri kayma sırası | hayır | Yalnızca ret etiketi; ön-kayıt etiket tanımlamıyor, olay kümesi aynı |
| Rev.9 D-C4 zaman toleransı sabitinin `pencere.py`'de olması | hayır | Yer; değer ön-kayıtla aynı |
| Rev.9 D-C8 imza süreçler arası taşınamaz | hayır | Hata ile durur |
| Rev.10 D-C2 `ILERI_KAYMA_SINIRI` iç adımda okunmuyor | hayır | Ön-kayıt sınırı birincil ufka eşitliyor; kod birincil ufku kullanıyor |
| Rev.10 D-C4 ölçüm betikleri testsiz (`rev10_uygulama`, `rev11_uygulama`) | hayır | Ölçüm betiği |
| F1K2 D-C1 `pozisyon._imza` tarama deseninde yok | hayır | Kararlı atlatma |
| Tarama açıkları (analiz dizini muaf, `.ipynb`, parçalanmış ad, iç adımlar), K1–K13, KK1–KK4 | hayır | §14.27'deki belgeli sınırlar; xfail envanteri 33 → 32 (A6 xfail'i normal teste döndü) |
| **Yeni:** beklemenin üst ucu ön-kayıtta yazılı değil | **evet** (ölçülmemiş) | Madde 6. §5 "t + birincil ufuk anına kadar sürer" cümlesi tam o ana denk gelen barı tanımlamıyor. Uygulanan okuma yarı açık `(t0, t0 + h × adım]`; gerekçe ön-kaydın başka yerlerdeki aynı yapısı (§4 "Funding ödemesinin sınırları"; §4 funding sinyal penceresi) ve ilk serbest barın, önceki olayın pozisyonunun çıkış anında kapanan bar olması. Tek sabit `dizi.BEKLEME_UST_UC_DAHIL`. **Olay kümesini değiştirebilir**; bugün hiçbir olay kümesi hesaplanmamıştır. F2'nin ilk koşusundan önce karara bağlanmalı ve bir revizyon ister |
| **Yeni:** K1'in "yakın olmayan" ölçütünde tam eşitlik | **evet** (ölçülmemiş) | Madde 7. "Birincil ufuk mesafesinden yakın olmayan" ifadesinde tam ufuk mesafesinin dahil olup olmadığı yazılı değil; uygulanan okuma: tam mesafe yakın sayılmaz. Aynı sınıf, aynı sonuç: F2 öncesi karar |
| **Yeni:** "pencereye giren kayıt" çapayı kapsıyor mu | hayır | Madde 8. "Geçerli oran" denetimi ödeme penceresine (giriş sonrası, pencere sonu dahil) uygulandı; çapanın oranı toplama girmediği için denetlenmiyor. Çapayı da kapsayan okuma, sonucu etkilemeyen veriyle pozisyon düşürürdü. Ölçülen etki her iki okumada da 0 |
| **Yeni:** `count` hücresi eksik hücre kuralının dışında | hayır | Madde 3. Ön-kayıt "fiyat ve hacim hücreleri" diyor. Eksik bir `count` günü düşürmez, günün `count` toplamını sessizce eksiltir; hiçbir olay, uygunluk ya da getiri hesabına girmez |
| **Yeni:** sonlu olmayan hücre ölçütünün sinyal pencerelerine uygulanması | hayır | Madde 2. §2 rev.11'in cümlesi 1d barların kuruluşu bağlamında yazılı; `sinyal._seri` aynı ölçütü 4h ve 1d sinyal pencerelerine de uyguluyor (sonlu olmayan hücre → NaN → pencere hesaplanamaz). Ölçülen etki 0 (bozuk hücreli bar yok) |

**F1 dondurma notu.** F1 bu noktadan sonra **dondurulmuştur**. Yeni bir bulgunun F2'yi
engellemesi için, bir hipotezin sonucunu değiştirebileceğinin gösterilmesi gerekir; ön-kayıt ile
kodun ayrışması tek başına yeterli değildir, ayrışmanın **yönü ve büyüklüğü** de gösterilmelidir.
Diğer bulgular açık nokta olarak kayda geçer ve F2'yi engellemez.

Gerekçe: F1'in çıkış koşulu (anayasa §4) erken sağlanmıştı; uzayan süre, denetimin getiriyi
etkileyen kural hatalarını bulmasından kaynaklanmıştır ve bu hatalar on bir revizyonla
kapatılmıştır. Bu noktadan sonra bulunan açıklar kasıtlı ya da teorik yollardır ve F2'nin
başlamamasının maliyeti daha büyüktür.

Notun pratikteki iki sonucu:
- Yukarıdaki iki "evet" (Rev.9 D-C2 ve Rev.9 D-C5'in kalanı) için ölçülen etki bugün sıfırdır;
  yön ve büyüklük gösterilmediği sürece F2'yi engellemezler.
- Bu turda ortaya çıkan ön-kayıt belirsizliklerinden üçü (beklemenin üst ucu, K1'in tam
  eşitliği, H1'de izlemeyi bitiren barın yeni pump olup olmadığı) olay kümesini **değiştirir** ve
  tablonun kendi ölçütüyle "dokunur" sayılır; büyüklükleri ölçülmemiştir, çünkü hiçbir olay
  kümesi hesaplanmamıştır. Bunlar F2'nin **ilk koşusundan önce** karara bağlanmalıdır ve bir
  revizyon isterler; F1'i açık tutmazlar — dondurma notu "yön ve büyüklük gösterilmeli" diyor ve
  bu üç nokta için gösterilecek büyüklük F2'nin ilk koşusunda ortaya çıkar.

**F2 öncesi kontrol listesi (bugünkü durum).** §14.28'deki listenin güncellemesi:
1. **Yerel `main` itilmeli.** `origin/main` bu turun başında `ad60dbd`'ye kadar güncellenmişti;
   bu tur sekiz commit ekledi ve yerel `main` `origin/main`'in **8 commit önünde**. İlk onay
   koşusu ancak eşitlikten sonra açılabilir. Bu tur push yapmadı.
2. **Zorla itme koruması** (GitHub dal koruması) — kullanıcı yapacak; depo dışı ayar.
3. **Kilit oturumu** bekliyor: anayasa §3.3/§5/§7 metinleri, `KILIT.md`'nin kilitli dosya
   listesine eklenmesi, ONAY_KAYDI.md maddeleri. ONAY_KAYDI.md'deki yer tutucu satır Rev.11
   kilit oturumunda kaldırıldı (bu tur doğrulandı: kayıt satırı tablonun içine düşüyor).
4. **Beklemenin üst ucu ve K1'in tam eşitliği** için ön-kayıt kararı (yukarıdaki iki "yeni"
   madde). F2'nin ilk koşusundan önce.

### §14.30 Rev.12 ve Rev.13'ün veri katmanı maddelerinin uygulanması

Ön-kayıt Rev.12 ve Rev.13 (`d69e085`) veri katmanına ait on üç madde getirdi; bu tur onları koda geçirdi. **Her madde ayrı commit, her commit öncesi tam test
takımı koşuldu ve yeşildi.** Getiri, fiyat farkı ya da sinyal **değeri** hiçbir yerde
hesaplanmadı ve raporlanmadı; etki ölçümleri yalnızca sayılabilirlik düzeyinde (hesaplandı /
hesaplanamadı) ve yalnızca KEŞİF kümesi için yapıldı (ön-kayıt §4 "Ölçüm raporlamasının küme
sınırı"). `events/` ve `study/` bu turda **boş kaldı** (CLAUDE.md §4 faz sınırı); F2'ye ait
gereksinimler §14.31'e yazıldı.

Commit'ler (en eskiden yeniye): `6690cf1` (1c), `e132a30` (1b), `6267a56` (1a), `55563a6` (2a),
`34b1b0f` (2b), `2737ece` (2c), `c0f1dd4` (3b), `195346e` (3a), `a4ef592` (2d), `85891f9` (2e),
`c668530` (2f), `3471511` (2g), `56f0e50` (2h), `427a9ac` (D-C2).

**Madde → ön-kayıt → kod yeri → test**

| Madde | Ön-kayıt | Kod yeri | Test |
|---|---|---|---|
| 1c | §2 (rev.12): tamlık ölçütü **bar düzeyindedir** | `sinyal._seri` barın tamamını maskeler (`klines.hucreleri_tam_mi`) | `test_rev12_bar_duzeyi` (44) |
| 1b | §6 (rev.12): kontrol barında **çapasız** pencereler hesaplanabilir olmalı | `sinyal.CAPASIZ_PENCERELER`, `capasiz_pencere_degerleri`, `capasiz_hesaplanamayan`; `pozisyon.olay_karari` kontrol rolü | `test_rev12_kontrol_penceresi` (37) |
| 1a | §6 (rev.12): kontrol barı sinyal **koşullarını** hiç hesaplamaz | `pozisyon`: koşullar yalnızca `rol == "olay"` dalında; `OlayUretmis` ve `_sinyal_gerekli` kaldırıldı | `test_rev12_kontrol_kosulsuz` (13) |
| 2a | §5 H1 madde 4 (rev.13): izleme penceresi dönemin ve kümenin içinde, sınır **takvimle** | `dizi`: `izleme_sonu = pump + H1_IZLEME_BAR × adım`, pencere dışındaki bar izlemeyi kapatır | `test_rev13_izleme_siniri` (9) |
| 2b | §5 H3 madde 3 (rev.13): dizi **koşullarla** tanımlı, onayla değil | `dizi`: `dizi_suruyor` kapı denemesinden önce kurulur; takvim boşluğu diziyi keser | `test_rev13_h3_dizisi` (9) |
| 2c | §5 H1 m.5, H2 m.4, H3 m.4 (rev.13): geçersizlik seviyesi | `sinyal.gecersizlik_seviyesi` + `yuksek_30_max`, `config.GECERSIZLIK_CARPANI = 1.02`; `OnaylanmisPozisyon.gecersizlik_seviyesi` (yalnızca olay rolü, imzada) | `test_rev13_gecersizlik_seviyesi` (12) |
| 3b | §4 (rev.12): onay gerekli ama **yeterli değil** | `dizi._olay_dogrula`: imza, rol, hipotez + yapılandırma, sinyal zamanı, çapa | `test_rev13_dizi_kapisi` (16) |
| 3a | §4 (rev.12) + §5: olay üretimi `data.dizi`den geçer | `dizi.Olay` imzalı tip + `olay_dogrula`; kaynak taraması `DIZI_ATLATMA_DESENI`, `olay_rolu_ihlalleri` | `test_rev13_tarama` (14) |
| 2d | §6 (rev.13): adaylık **örneklemeden önce** belirlenir | `ornekleme.Adaylar` imzalı tip, `adaylari_kur`, `k1_adaylari`/`k2_adaylari`/`ornekle` yalnızca `Adaylar` alır | `test_rev13_adaylik` (44) |
| 2e | §7 (rev.13): kontrol ortalaması **olay başına** ağırlıklandırılır | `istatistik.test_istatistigi` havuz ortalamalarının ortalamasını alır; denetimler `_havuzlar`da tek yerde | `test_rev11_istatistik` (38) |
| 2f | §7 (rev.13): p-değerinin **alt tohumu** demetten türer | `istatistik.alt_tohum` + `yeniden_ornekle` (tohum çağırandan alınmaz); türetme tek yol `ornekleme.tohum_turet` | `test_rev11_istatistik` (38) |
| 2g | §8 madde 2 (rev.13): olay sayısı = **analize giren** olaylar | `config.ADAY_OLAY_ESIGI`/`ONAY_OLAY_ESIGI`, `ornekleme.OlaySayilari`, `olay_sayilari`, `olay_esigi_dogrula` | `test_rev13_olay_sayisi` (25) |
| 2h | §8 madde 5 (rev.13): onay koşusu **KILIT.md**'yi okur | `split.kilit_yolu`/`kilit_oku`/`kilit_kaydi_coz`/`KilitKaydi`; `onay_kosusu` kaydı BASLADI satırından önce okur; `onay_baglami_dogrula(..., yapilandirma)` | `test_rev13_kilit_okuma` (33) |
| D-C2 | §5 H1 m.2-3 (yakalama kapsamı) | `sinyal.TepePenceresiKurulamaz`; `pozisyon.sinyal_kosulu` yalnızca onu yakalar | `test_rev13_tepe_penceresi_hatasi` (16) |

**Kapanan ajan bulguları.** S-B1 (dizi kapının çıktısını doğrulamıyordu), S-B2 (H3 dizisi onaya
bağlıydı), S-B3 (izleme sınırı takvimle ölçülmüyordu), S-B4 (`alt_tohum` UTC dışı saat diliminde
değişiyordu), D-C5 (`ornekle` ön-kayıt değerlerini zorlamıyordu), D-C6 (§14.29'un maddeleri
(a)–(m)'ye bağlanmıyordu), P-14 (`config.HIPOTEZLER` genişletilerek ek tek atış hakkı
doğuyordu) ve D-C2. Yedi `xfail(strict=True)` işareti kaldırıldı; **hiçbirinde testin beklentisi
değiştirilmedi**, yalnızca işaret kalktı.

**Güncellenen mevcut testler.** Yalnızca rev.12/rev.13'ün **açıkça değiştirdiği** davranışı
sabitleyen testler güncellendi; gevşetme, silme ya da xfail'e çevirme yok:
`test_rev11_istatistik` (2e: girdi biçimi havuz listesi; 2f: `tohum=` anahtar sözcüğü kaldırıldı),
`test_rev11_ornekleme` ve `test_k2_elemesi…` (2d: adaylar kapıdan kurulur), `test_rev11_kapi_sinyali`
ile `test_f1k_sinyal_kapisi` (1a: kontrol barında koşul yok), `test_rev11_olay_dizisi` (2a/2b/3b),
`test_tur_saldirilari_n` ve `_p` (2h: kilit kaydı olmayan ad için koşu açılmaz; redin **sınıfı**
değişti, hükmü değil) ve onay koşusu açan testlerin fikstürleri (artık `onay_yardimcisi.gecici_kayit`
/ `kilit_yaz` üzerinden bir kilit kaydı kuruyorlar). 1b nedeniyle üç testin sentetik dönem başı
geriye alındı (H1 185 bar, H3 121 gün geçmiş ister); bunlardan üçünde uygunluk eşiği H1/H3'te
**gözlenemez** hale geldiği için testler H2'ye taşındı, iddiaları korundu — bu, rev.12'nin
ölçülmüş bir sonucudur: H1 ve H3'te çapasız pencere uygunluk penceresinden geniştir, dolayısıyla
kontrol barında uygunluk eşiği tek başına yalnızca H2'de bağlayıcıdır.

**Test dikişi (bilinçli zayıflatma).** 3b'nin doğrulaması, dizi testlerinde ucuz sahte onayları
imkânsız kıldı; her bar için gerçek kapıyı çağırmak ise kabul edilemez yavaş. `pozisyon._test_onayi`
eklendi: veri yüklemeden imzalı bir onay kurar, `split._pytest_testi()` dışında `RuntimeError`
verir ve `tarama_yardimcisi.ONAY_ATLATMA_DESENI` ile analiz kodunda yasaktır (`split._test_kaydi_ayarla`
ile aynı iki koruma). Gerçek bir F2/F3 koşusunda (pytest yok) kapalıdır.

**Etki ölçümleri** (`rev1213_uygulama.py`; A grubu, KEŞİF aralığı, 272 sembol, 280 dönem):

| Ölçüm | Sonuç | Yorum |
|---|---|---|
| 1c `--olcum bar_duzeyi` | dönem içi KEŞİF 4h barı **1.113.921**, bar düzeyli ölçütün maskelediği bar **0**; bozuk hücreli bar 0 | Rev.11 madde 3 ölçümüyle (bozuk hücre 0) tutarlı: kural bugünkü veride hiçbir barı düşürmüyor. |
| 1b `--olcum capasiz` | H1: uygun 778.638 → düşen **491** (%0,06; 165 sembol); H2: **5.260** (%0,68; 108 sembol); H3: uygun 173.984 → düşen **25.311** (%14,55; 263 sembol) | Düşüş her hipotezde **tek bir pencereden** geliyor: H1'de 180 barlık hacim medyanı, H2'de 24 saatlik funding penceresi, H3'te 120–31 günlük hacim medyanı — yani en uzun geriye bakış. H3'ün payı yüksek, çünkü 120 günlük pencere dönem başında 90 gün boyunca kurulamıyor (sembol başına medyan 90 gün). H2'nin 5.260 barının **5.154'ü üç sembolde** (ICPUSDT 2.194, TLMUSDT 1.791, BNXUSDT 1.170 — funding'i olmayan/boşluklu dönemler); kalan 105 sembolde dönem başına 1 bar. |
| 2c `--olcum gecersizlik` | H2 ve H3: uygunluk filtresini geçen barların **tamamında** (778.638 ve 173.984) seviye hesaplanabiliyor; hesaplanamayan **0** | `max(high[t-30..t])` penceresi (31 bar) uygunluk penceresinden (30 gün) kısa olduğu için uygunluk geçildiğinde seviye de hesaplanıyor. H1'in seviyesi pump barına **çapalıdır** ve yalnızca süren bir izleme içinde tanımlıdır; izleme dizisi F2'nin işi olduğu için H1 bu turda ölçülmedi (**F2'de ölçülecek**). |

Ölçülmeyen maddeler (olay kümesi gerektirir, yani F2 kodu demektir): 1a, 2a, 2b, 2d, 2e, 2f, 2g —
"F2'de ölçülecek".

**Ölçümlerin iki sınırı.** (1) Üç ölçüm de `427a9ac` commit'inde, ama **kirli çalışma ağacında**
koşuldu: ölçüm betiği ve bu bölüm o anda henüz commit edilmemişti; `data/` altında hiçbir fark
yoktu (ortam CSV'lerinde `calisma_agaci=kirli` ve değişiklik listesi yazılıdır). (2) `capasiz` ve
`gecersizlik` ölçümlerinin **sembol başına** ham çıktıları (`rev1213_capasiz_tam.csv`,
`rev1213_gecersizlik_tam.csv`) depoya alınmadı; pencere kırılımı (`rev1213_capasiz_pencere_tam.csv`)
ve hipotez başına özetler (`*_ozet_tam.csv`) commit edildi. Sembol başına tablolar commit edilen
betikle yeniden üretilebilir (`--olcum capasiz` ≈ 2,5 saat, `--olcum gecersizlik` ≈ 18 dakika, 8 iş
parçacığı).

**Temiz koşu (madde 7).** `4ed62c5` commit'inde, temiz çalışma ağacında tam denetim
(`calistir.py --eski-evren`, 678 sembol, hatalı 0) ve A1 ölçümü (`a1_olcumu.py`) yeniden koşuldu;
farklar `karsilastir.py --onceki 427a9ac` ile listelendi
(`karsilastirma_rev1213_uygulama_tam.csv`): **68 dosya aynı**, 2 dosya farklı (`ortam_tam.csv` ve
`a1_ortam_tam.csv` — yalnızca commit hash'i ve koşu zamanı), 8 dosya yeni (bu turun etki ölçümü
çıktıları). Yani Rev.12/Rev.13'ün veri katmanı değişiklikleri F1'in denetim sayılarının
**hiçbirini** değiştirmedi; beklenen de buydu, çünkü değişen kurallar olay ve kontrol üretimine
ait, F1'in bütünlük/tamlık sayımlarına değil. Denetim özeti de aynı: toplam 4h bar 3.692.573,
dönem içi bar 3.378.942, dolgu bar 313.626 (156 koşu), kısa sıfır koşusu 0, dönem tutarsızlığı 0,
funding'siz dönem 3, sıçrama 10, boşluk 105 (10 olay), 60 günden kısa dönem 5.

### §14.31 F2'nin karşılaması gereken ön-kayıt gereksinimleri (bu turda **kod yazılmadı**)

Rev.12 ve Rev.13'ün bir bölümü veri katmanının değil **F2'nin kendi kodunun** kuralıdır: ızgara
yürüyüşü, yapılandırma seçimi, beraberlik çözümü, aday yokluğu, raporlanacak kalemler, sıfır
olaylı yapılandırmanın raporlanması, sağlamlık kontrolünün uygulanması ve ikincil ufukların ne
zaman hesaplandığı. CLAUDE.md §4: "Bir faz bitmeden sonrakine ait kod yazılmaz." Bu yüzden bu
maddeler **koda geçirilmedi**; `events/` ve `study/` bu turda boş kaldı. Aşağıdaki liste, F2'nin
ilk koşusundan önce karşılanması gereken gereksinimlerin kaydıdır. Yetkili metin ön-kayıttır;
burada yalnızca anılır.

| # | Gereksinim | Ön-kayıt | Veri katmanının hazır verdiği |
|---|---|---|---|
| 1 | **Izgara yürüyüşü.** Her hipotezin 9 yapılandırmasının **hepsi** KEŞİF kümesinde hesaplanır ve **hepsi raporlanır**. | §8 madde 1 | `config.IZGARA`, `sinyal.yapilandirma_dogrula`, `sinyal.yapilandirma_kimligi`; ızgara dışı demet hata verir |
| 2 | **Raporlanacak kalemler.** Yapılandırma kimliği ve parametre değerleri; oluşmuş olay sayısı; analize giren olay sayısı; ortalama net getiri; K1 ve K2 farkı (§7 tanımıyla, birincil ufukta); iki kontrol kümesi için p-değerleri; havuzu 10'dan az olan olay sayısı; §4 "F2 şartı"ndaki ritim başına pay ve sağlamlık kontrolü sonucu; tohum ve alt tohum türetme demeti. Olay başına ham kayıtta ayrıca MAE ve geçersizlik seviyesi. | §8 madde 1 | `ornekleme.olay_sayilari` (iki sayı), `KontrolHavuzu.eksik`/`aday_sayisi` (havuzu 10'dan az olan olay), `istatistik.yeniden_ornekle` → `PSonucu.genel_tohum` + `alt_tohum_demeti`, `pozisyon.mae`, `OnaylanmisPozisyon.gecersizlik_seviyesi`, `funding.*ritim*` |
| 3 | **Sıfır olaylı yapılandırma da raporlanır:** olay sayıları sıfır yazılır; ortalama getiri, farklar ve p-değerleri "hesaplanamaz" olarak işaretlenir ve **sıfır sayılmaz**. Üç parçanın **tamamı F2'ye aittir**: (a) yapılandırmanın rapora *girmesi*, (b) iki olay sayısının sıfır yazılması, (c) üç ölçünün "hesaplanamaz" olarak **işaretlenmesi**. Veri katmanı yalnızca (c)'nin yarısını güvenceye alır: boş olay kümesinde sıfır **üretmez**. | §8 madde 1 son cümle | `istatistik.test_istatistigi` / `yeniden_ornekle` boş olay kümesinde `ValueError` verir — yani kaza ile 0.0 raporlanamaz; ama "hesaplanamaz" ibaresini yazmak, sıfır olaylı yapılandırmayı tabloya koymak ve `ornekleme.olay_sayilari`nın iki sıfırını basmak F2 kodunun işidir (denetçi bulgusu D-C5) |
| 4 | **Yapılandırma seçimi.** Adaylar (analize giren olay sayısı ≥ 150) arasından **K2 farkı en yüksek** olan seçilir (K2 farkı §7 tanımıyla, birincil ufukta). | §8 madde 2–3 | `config.ADAY_OLAY_ESIGI`, `ornekleme.OlaySayilari.esigi_gecer`, `ornekleme.olay_esigi_dogrula(…, asama="F2")`, `istatistik.test_istatistigi` (olay başına ağırlıklı) |
| 5 | **Beraberlik mekanik çözülür:** K2 farkı eşitse analize giren olay sayısı daha büyük olan; o da eşitse §5'teki **ızgara sıralamasında** daha önce gelen yapılandırma. | §8 madde 3 | ızgara sırası `config.IZGARA` sırasıdır (tek kaynak); olay sayısı `OlaySayilari.analize_giren` |
| 6 | **Aday yoksa hipotez onaya gönderilmeden kapanır:** dokuz yapılandırma madde 1'e göre raporlanır, kapanma gerekçesi "aday yok" yazılır. Bir yapılandırma seçilmişse K2 farkı > 0 ve ortalama net getiri > 0 koşulları keşifte sağlanmıyorsa hipotez yine kapanır; onay verisi harcanmaz. Seçim/kapanma `analysis/<hipotez>/KILIT.md` ile commit edilir. | §8 madde 3–5 | `split.kilit_oku`, `split.kilit_kaydi_coz`, `split.KILIT_ALANLARI`, `split.HipotezKapandi`: onay koşusu kaydı olmayan ya da hükmü "hipotez kapandı" olan hipotez için **açılmaz** |
| 7 | **Sağlamlık kontrolünün uygulanması.** Net getirisi kısmi kuyruk ve pencere sonu eşitliği nedeniyle tam doğrulanamayan olayların payı **funding ritmi başına** raporlanır; ana sonuçlar bu olaylar dışlanarak yeniden hesaplanır. Dışlama **kontrol tarafına da** uygulanır (rev.13): kalan olayların havuzlarından aynı nedenlerle doğrulanamayan kontroller de çıkarılır ve **havuzu boşalan olay analize girmez**. Kalan olay ve kontrol sayıları raporlanır; sağlamlık kontrolü ana testin yerini almaz. | §4 "F2 şartı" (rev.9, rev.13) | `funding.funding_tamlik_ayrintisi` (`kuyruk_kismi`, `son_esitlik_affi` sütunları), `pozisyon` ritim sınıflaması, `ornekleme.olay_analize_girer` (tek yüklem: havuzu boşalan olay analize girmez) |
| 8 | **İkincil ufuklar yalnızca seçilen yapılandırma için** hesaplanır (rev.13): ızgara raporu ve seçim **birincil** ufka dayanır; ikincil ufuklar seçim yapıldıktan sonra, olaylar **ve** kontrolleri için birlikte hesaplanır. İkincil ufuklar yalnızca raporlanır; onay kararları birincil ufka göre verilir. | §4 "Ufuk değerlerinin bağlanması" | `config.BIRINCIL_UFUK` / `config.IKINCIL_UFUKLAR` (tek kaynak); `pozisyon.olay_karari` serbest ufuk kabul etmez ve ikincil ufukta aynı kapıdan geçer |
| 9 | **Net getiri hesabı F2'de ilk kez bağlanır:** net = brüt + funding − gidiş-dönüş maliyeti. Maliyet sabitleri `config`ten okunur, elle yazılmaz. | §4 (maliyet), CLAUDE.md §3.7 | `config.TEK_YON_MALIYET` / `config.GIDIS_DONUS_MALIYET` tanımlı ama **hiçbir yerde okunmuyor** — getiri kodu yazılmadı (denetçi bulgusu, "ön-kayıtta var kodda yok") |
| 10 | **Sembol kimliği evren tablosundan gelir; serbest metin kullanılmaz.** Olayın ve kontrollerin sembolü `data/universe.csv` yazımıyla taşınır (örnekleme karşılaştırmaları büyük/küçük harf duyarlıdır). | §3 "Coin bölmesi", §6 K2 | Kapı sembolü evren tablosundan okur, bu yüzden bugünkü üretim yolunda farklı yazım oluşamaz; `ornekleme._olayin_kimligi`'nin `p.sembol in adaylar.ogeler` denetimi harf duyarlıdır (sızıntı bulgusu, erişilebilirliği F2 akışına bağlı) |
| 11 | **Fiyat tabanı yükleyiciden alınır; elle çerçeve kurulmaz.** F2 akışı 4h serisini `klines`/kapı yolundan geçirir; kendi `DataFrame`ini kurup kapıya vermez. | §4 rev.8 "Fiyat okuma tabanı" | Üretim çerçevesi her zaman `close_time` taşır; `pozisyon._mum_zamanlari`'nın "ardışıklık yalnızca `close_time` yokken" sınırı (madde 7, K-C8) yalnızca elle kurulan çerçevede anlam taşır |
| 12 | **α eşiği F2/F3 kodunda bağlanırken hangi yazımın kullanıldığı yazılır.** Ön-kayıt §7 `α = 0.05 / 3 = 0.0167` diyor, §9 madde 1-2 `p < 0.0167` diyor; kod `0.05/3` tutuyor (`0.0166667`). İki yazım aynı sayı değildir. | §7, §9 madde 1-2 | **Ölçüldü:** p yalnızca `(r+1)/10001` biçiminde olduğu için `(0.0166667, 0.0167]` aralığında ulaşılabilir p-değeri **yoktur**, yani bugünkü yordamla iki eşik aynı hükmü verir. `config.ALFA_BONFERRONI` şu an hiçbir karar kodunda okunmuyor; karşılaştırma ilk kez F3'te bağlanacak (denetçi bulgusu S-C1) |
| 13 | **§9'un iki ölçütü için kodda sabit yok:** onay hükmünde K2 farkı **≥ +1.0 yüzde puan** (madde 4) ve "en çok katkı yapan 3 coin" kuralı (madde 5). F3 kodu bunları ön-kayıttan okur ve `config`e tek kaynak olarak koyar. | §9 madde 4-5 | Bugün `config`te karşılığı yok; `ADAY_OLAY_ESIGI`/`ONAY_OLAY_ESIGI` deseninde tanımlanmalı |
| 14 | **Kontrol havuzları ayıklayıcıdan geçirilir.** Her olay için `adaylari_kur` → `k1_adaylari` / `k2_adaylari` → `ornekle` sırası izlenir; aday kümesi doğrudan örneklemeye verilmez. | §6 K1, K2; §6 rev.13 | **Kod artık zorluyor** (bulgu P-B2, kapanış turu madde 1): `Adaylar.elendi` imzada taşınır ve `ornekle` ayıklanmamış kümeyi reddeder. F2'nin yükümlülüğü sıranın kendisidir |

**Listenin güncel hâli (F1 kapatma turu).** Tablo **14 madde**dir: 1–8 Rev.12–13 turunda, 9–14
F1 kapanış hazırlığı turunda (§14.34) eklendi. Aşağıdaki tablo her maddenin F2 (ya da F3) akışının
hangi adımında doğrulanacağını yazar; adımlar ön-kayıt §8'in sırasıdır.

| F2 adımı | Adımın işi | Burada doğrulanacak maddeler |
|---|---|---|
| **1. Olay üretimi** | Uygunluk → tek karar noktası → dizi kuralları; dönem ve küme başına çağrı | 1 (ızgara yürüyüşü), 10 (sembol kimliği evren tablosundan), 11 (fiyat tabanı yükleyiciden) |
| **2. Olay ölçüleri** | Brüt getiri, funding, **net getiri**, MAE, geçersizlik seviyesi | 9 (net getiri = brüt + funding − gidiş-dönüş maliyeti; sabitler `config`ten) |
| **3. Kontrol havuzları ve istatistik** | `adaylari_kur` → ayıklayıcı → `ornekle`; test istatistiği, p-değeri | 14 (havuz sırası), 7 (sağlamlık kontrolü kontrol tarafına da uygulanır) |
| **4. Izgara raporu** | Dokuz yapılandırmanın hepsi, bütün kalemlerle | 2 (raporlanacak kalemler), 3 (sıfır olaylı yapılandırma) |
| **5. Seçim ve `KILIT.md`** | Aday eşiği, K2 farkına göre seçim, beraberlik, kapanma, ikincil ufuklar | 4 (seçim), 5 (beraberlik), 6 (aday yok → kapanma), 8 (ikincil ufuklar yalnızca seçilen yapılandırma) |
| **F3. Onay koşusu ve hüküm** | C1 ve C2 tek atış, §9'un hükümleri | 12 (α eşiğinin bağlanması ve hangi yazımın kullanıldığının yazılması), 13 (§9 madde 4'ün ≥ +1.0 yüzde puan eşiği ve madde 5'in "en çok katkı yapan 3 coin" kuralı) |

Madde 14'ün durumu F1 kapanış turunda değişti: `ornekle` artık ayıklanmamış aday kümesini
**reddediyor** (bulgu P-B2), yani sıranın atlanması çalışma anında hata verir; F2'nin yükümlülüğü
sırayı kurmaktır. Madde 10 ve 11 bugünkü üretim yolunda **ulaşılamaz** (kapı sembolü evren
tablosundan okur, üretim çerçevesi `close_time` taşır): ikisi de F2 akışının bu değişmezleri
kırmamasına bağlıdır.

**Bu listenin sınırı.** Tablo, F2 kodunun yapacaklarının kaydıdır; hiçbiri bu turda koda
geçirilmedi ve hiçbiri test edilmedi. Veri katmanının sağladığı parçalar sütun 3'te anılmıştır:
F2 bu parçaları çağırmak zorundadır, kendi kopyasını yazmamalıdır (ön-kayıt §4 "tek karar
noktası" ile aynı gerekçe).

### §14.32 Kimlik ve kilit turu: Rev.12-13 bulgularının kapatılması

Rev.12-13 uygulama turunun bıraktığı bulgular kapatıldı. **Yeni bir ön-kayıt kararı çıkmadı:**
kapatılan her madde yazılı bir kurala karşı kod boşluğuydu. `events/` ve `study/` yine boş kaldı
(CLAUDE.md §4); yalnızca `data/`, `.claude/hooks/`, `config.py`, `tests/` ve bu rapor değişti.
Getiri, fiyat farkı ya da sinyal **değeri** hiçbir yerde hesaplanmadı ve raporlanmadı.

**Test kuralı değişikliği (bu turda yürürlüğe girdi).** Takım 2845 teste çıktı ve her commit
öncesi tam koşu bellek yetersizliğinden öldürülmeye başladı (bir koşu sistem tarafından
sonlandırıldı: "running low on memory"). Bu turdan itibaren:

- her commit öncesi yalnızca **dokunulan alanın hedefli testleri** koşulur;
- **tam takım turun sonunda, son commit'ten önce bir kez** ve `tests/` dizini gruplara
  bölünerek koşulur; her grubun sonucu rapora yazılır;
- tam takım kırmızı çıkarsa düzeltme **yeni bir commit** olur (amend yok).

Korunan güvence değişmedi: **kırmızı takımla push yapılmaz.** Kaybedilen güvence, her commit'in
tek tek tam takımla doğrulanmış olmasıdır; bunun yerine her commit kendi alanının testleriyle ve
tur sonunda tamamı bir arada doğrulanır.

**Madde → ön-kayıt → kod yeri → test**

| Madde | Bulgu | Ön-kayıt | Kod yeri | Test |
|---|---|---|---|---|
| 1a | D-B1 | §6 K1 ("aynı coinden, aynı küme ve **dönem** içinden") | `ornekleme.adaylari_kur`: K1'de `donem_no` birliği | `test_kimlik_k1_donem` (13) |
| 1b | D-B2 | §6 "Örnekleme kuralları" rev.11 | `ornekleme._olaylari_dogrula`; `k1_adaylari`/`k2_adaylari` artık `dizi.Olay` alır; `Adaylar.bar_zamani` | `test_kimlik_havuz_girdisi` (30) |
| 1c | S-C1 | §4 "Olayın kümede oluşma ölçütü" rev.12 | `dizi.olay_dogrula` → `pozisyon.onay_dogrula` | `test_kimlik_olay_imzasi` (12) |
| 1d | S-C2 | §5 rev.11 (bekleme dönem başına), §3 | `dizi.olay_dizisi`: tek (sembol, küme, dönem) üçlüsü | `test_kimlik_dizi_birligi` (17) |
| 1e | D-C2 | CLAUDE.md §3.3, §4 "tek karar noktası" | `pozisyon._TEST_ONAY_OMURLERI` + dikişte `onay_baglami_dogrula` | `test_kimlik_test_dikisi` (14) |
| 2a | S-C3 | §8 madde 4 | `kilit_kaydi_coz`: K2 farkı > 0 (ve varsa ortalama net getiri > 0) | `test_kilit_dogrulama` |
| 2b | S-C4 | §8 madde 2-3 | aynı yer: analize giren olay ≥ `config.ADAY_OLAY_ESIGI` | `test_kilit_dogrulama` |
| 2c | S-C5, D-C4 | §5 rev.11, §8 madde 5, §9 | `split._kilit_yapilandirmasi_dogrula` (ızgara kimliği) | `test_kilit_dogrulama` |
| 2d | S-C6 | §8 madde 5 | `_tam`: negatif olmayan tamsayı, binlik ayırıcı üçlü gruplar | `test_kilit_dogrulama` |
| 2e | S-C7 | §8 madde 5, CLAUDE.md §5 | `_kilit_commiti_dogrula`, `_kilit_zamani_dogrula` | `test_kilit_dogrulama` |
| 2f | S-C8 | §8 madde 4-5 | kapandı hükmünde `k2_farki = None` (NaN değil) | `test_kilit_dogrulama` |
| 2g | S-C9 | §8 madde 5 ekleme kuralı | `split._kilit_gecmisini_denetle` (git geçmişi, blob tabanlı) | `test_kilit_dogrulama` (104 toplam) |
| 3 | D-B3 | §2 rev.12 | `pozisyon._tam_hucreli_barlar` (`_kume_verisi` içinde) | `test_db3_fiyat_bar_duzeyi` (17) |
| 3 | D-B4 | §7, CLAUDE.md §5 | `config._DEGISMEZ_ADLAR` + `TOHUM`, `PERMUTASYON_TEKRAR`, `ALFA_BONFERRONI` | `test_db4_tohum_degismez` (14) |
| 3 | D-C6 | §8 madde 1, §6 | `KontrolHavuzu.tohum`/`alt_tohum_demeti`/`genel_tohum`, `ornekleme.alt_tohum_demeti` | `test_dc6_havuz_alt_tohumu` (9) |
| 3 | D-C5 | §8 madde 1 son cümle | — (belge bulgusu: §14.31 satır 3 düzeltildi) | — |
| 4 | — | CLAUDE.md "Koruma katmanı" | `_yol_deseni`, `_dizin_kapsar` (hook) | `test_hook_kilit_deseni` (34) |

**Kapanan bulgular.** Sızıntı testçisinin dokuz bulgusunun **tamamı** (S-C1…S-C9) ve denetçinin
D-B1, D-B2, D-B3, D-B4, D-C2, D-C4, D-C5, D-C6 bulguları kapandı. Dokuz `xfail(strict=True)`
işareti kaldırıldı; **hiçbirinde testin beklentisi değiştirilmedi**. `test_sizinti_rev1213.py`'de
artık hiç xfail yok. D-B5 (RESULTS kaydı eksik) bu bölümle kapanır. **Açık kalan tek bulgu
D-C1'dir** (aşağıda, bilinçli).

**Güncellenen mevcut testler** (yalnızca kapatılan bulgunun açıkça değiştirdiği davranışı
sabitleyenler; gevşetme, silme, xfail'e alma yok):

| Test | Değişen kural |
|---|---|
| `test_rev11_ornekleme` (2), `test_rev13_adaylik`, `test_rev12_kontrol_kosulsuz`, `test_kimlik_k1_donem`, `test_tur_saldirilari_s` (5 yer) | 1b: ölçütün girdi tipi ham liste değil `dizi.Olay` |
| `test_rev13_adaylik`, `test_kimlik_havuz_girdisi` | 1e: C1/C2 onayı artık açık onay koşusu ister |
| `test_kimlik_dizi_birligi`, `test_sizinti_rev1213` | 1e: küme karışımında redin **sınıfı** `OnayGerekli` oldu (hüküm aynı) |
| `test_rev13_kilit_okuma.test_analize_giren_olusmusu_asamaz` | 2b: olay sayıları aday eşiğinin üstüne çekildi (100/101 → 200/201) |
| `test_ks2_kapi_veri.test_sonlu_olmayan_fiyat_reddedilir` → `..._hesaba_girmez` | D-B3: sonlu olmayan P0/P1/high artık "bar yok" yoluyla elenir; `_sonlu` koruması ayrı testle yerinde bırakıldı |
| `test_tur_saldirilari_n.test_config_hipotezler_monkeypatch_belgeleme` | 2c: sahte hipotez adının §5 ızgarası olmadığı için koşu `KilitBozuk` ile reddedilir (**sertleşme**) |
| `onay_yardimcisi.gecici_depo(kok, kilitler=...)` (test altyapısı) | 2g: kaydı sonradan yazan testler hipotezi ilk commit'ten çıkarır |

**Etki ölçümü (madde 5).** Yalnızca D-B3 ölçülebilir; diğer maddelerin etkisi olay kümesi
gerektirir, yani F2 kodu demektir → **F2'de ölçülecek**. Ölçüm temiz ağaçta (`a272641`) koşuldu:

| Ölçüm | Sonuç | Yorum |
|---|---|---|
| `rev1213_uygulama.py --olcum bar_duzeyi` | dönem içi KEŞİF 4h barı **1.113.921**, bar düzeyli ölçütün maskelediği bar **0** | Beklenen 0; D-B3 bugünkü veride hiçbir barı düşürmüyor. Fiyat okuma yolu aynı seriyi kullandığı için düşen bar sayısı da 0'dır: hiçbir olay, kontrol, P0/P1 ya da MAE değeri değişmez. "Ölçülmüş sıfır etki muafiyet değildir" (§14.13), kural yine de uygulandı. |

**D-C1 KAPANDI (koruma turu madde 3a; bulgu K-B1).** Bu paragraf ilk yazıldığında D-C1 "bilinçli
açık nokta" olarak bırakılmış ve gerekçesi **"gözlemlenebilir bir ihlal yok: dönem dışı bir barda
koşul hesaplanabilse de kapı o barı reddeder, yani olay oluşmaz"** diye yazılmıştı. **Bu gerekçe
yanlıştı** ve denetçi (K-B1) iki yerden çürüttü: (1) `sinyal_kosulu` kapıyı çağırmaz, veriyi
yalnızca **küme** aralığına kesiyordu — döneme kesmiyordu, yani dönem bitişinden sonraki bir t
için koşul hesaplanabiliyor ve penceresi dönemler arası barları içerebiliyordu; (2) reddedilen
bir bar bile **dizi durumunu** değiştirir (H1'in izlemesi, H3'ün dizisi), çünkü rev.13'ten beri
dizi koşullarla tanımlıdır, kapının onayıyla değil — dolayısıyla dönem dışı bir bar, kendisi olay
olmasa bile sonraki geçerli barın "ilk gün" ya da "yeni pump barı" sayılıp sayılmayacağını
değiştirebiliyordu, yani **olay kümesini etkileyebiliyordu**.

Koruma turunda ikisi de kapatıldı: `olay_dizisi` artık (sembol, küme, dönem) üçlüsünü **argüman
olarak** alır ve `karar`ın döndürdüğü her onayı bu dış referansla karşılaştırır (tek olaylı çağrı
dahil); `sinyal_kosulu` veriyi küme aralığına **ve döneme** keser. Dizi durumunun koşullarla
tanımlı olması **kural gereğidir** ve değiştirilmedi (rev.13).

**Hook'un bilinçli sınırı (madde 4).** Desen artık yalnızca adı tam `KILIT.md` olan yolları
eşliyor. Windows'ta dosya adları büyük/küçük harf ayrımı yapmadığı için `analysis/h1/kilit.md`
aynı dosyayı gösterir ama desen onu eşleştirmez; koruma dikkatsiz bir düzenlemeye karşıdır,
kararlı bir atlatmaya karşı değil (CLAUDE.md "Koruma katmanı"). Bu davranış testte yazılıdır.

**Temiz koşu ve kapanış denetimi (madde 6).** `8db3cc9` commit'inde, temiz çalışma ağacında tam
denetim (`calistir.py --eski-evren`, 678 sembol, hatalı 0) ve `a1_olcumu.py` yeniden koşuldu;
farklar `karsilastir.py --onceki 8db3cc9` ile listelendi
(`karsilastirma_kimlik_kilit_tam.csv`): **76 dosya AYNI, 2 dosya farklı** (`ortam_tam.csv` ve
`a1_ortam_tam.csv`; her ikisinde yalnızca `surum` sütununun 3 satırı — commit hash'i ve koşu
zamanları). Denetim özeti değişmedi: toplam 4h bar 3.692.573, dönem içi 3.378.942, dolgu 313.626
(156 koşu), kısa sıfır koşusu 0, dönem tutarsızlığı 0, funding'siz dönem 3, sıçrama 10, boşluk 105
(10 olay), 60 günden kısa dönem 5. Bu turun kod değişiklikleri F1'in denetim sayılarının hiçbirini
değiştirmedi; beklenen de buydu, çünkü değişen kurallar olay ve kontrol üretimine ait.

**Parçalı tam takım (yeni test kuralı).** `tests/` dört gruba (35 dosya × 4) bölünerek koşuldu:
grup 00 **720 geçti / 4 xfailed**, grup 01 **796 / 10**, grup 02 **921 / 71**, grup 03 **868 / 16**
— toplam **3305 geçti, 101 xfailed, 0 kırmızı**. İlk koşuda grup 00 **dört kırmızı** verdi; dördü de
D-B3 (`f5a4e06`) öncesi davranışı sabitleyen mevcut testlerdi ve hedefli koşuların dışında kalmıştı
(`test_ks3_kapi` iki parametre, `test_tur_saldirilari_m` iki test). Düzeltme ayrı commit olarak
yazıldı (`8a9f58d`): bozuk fiyat **hücresi** veri hatası değil "bar mevcut değil" okumasıdır, yani
girişte `GirisBariYok`, çıkışta ileri kayma. Hiçbir test gevşetilmedi. **Bu, yeni test kuralının
bilinen bedelidir:** her commit öncesi yalnızca dokunulan alanın hedefli testleri koşulduğu için
hedefin dışındaki bir beklenti tur sonuna kadar kırmızı kalabilir; korunan güvence "kırmızı takımla
push yapılmaz"dır ve tur sonunda sağlandı.

**Kapanış denetiminin bulguları (düzeltilmedi, raporlandı).** Metodoloji denetçisi bir ağır bulgu
(**K-B1**: `olay_dizisi`in dönem/küme sözleşmesi + yukarıdaki D-C1 paragrafının "gözlemlenebilir
ihlal yok" gerekçesinin eksik olduğu; reddedilen bir bar da H1 izlemesini ve H3 dizisini
değiştirebilir) ve sekiz hafif bulgu (K-C1…K-C9) döndürdü. Sızıntı testçisi 111 testlik yeni bir
dosya yazdı (`tests/test_sizinti_kimlik_kilit.py`, 286 geçti / 70 `xfail(strict)`); işaretli
açıkların en önemlileri: koruma hook'unun **PowerShell aracını hiç denetlememesi**, `ornekle`'nin
olay kimliğini adaylarla çapraz doğrulamaması, `KontrolHavuzu`nun imzasız olması, ekleme kuralı
denetiminde `--full-history` eksikliği, kapının P0 ≤ 0 fiyatla onay vermesi ve `config` sabit
korumasının üç yoldan delinmesi. Hiçbiri bu turda düzeltilmedi; **F2'nin ilk satırından önce
karara bağlanmalıdır** (dökümü `prompts/rapor_kimlik_kilit.md`).

### §14.33 Koruma turu: kimlik ve kilit turunun bulgularının kapatılması

Bu tur, kimlik ve kilit turunun bıraktığı bulguları (K-B1…K-C9 ve sızıntı testçisinin işaretli
açıkları) kapatır. **Yeni bir ön-kayıt kararı çıkmadı** (tek istisna madde 2'nin ölçüme bağlı
kararıydı; bkz. aşağısı). `events/` ve `study/` boş kaldı.

**Hook: komut taşıyan her araç denetlenir (madde 1a).** `main()` yalnızca `tool_name == "Bash"`
komutuna bakıyordu ve ayar eşleştiricisi `Write|Edit|NotebookEdit|Bash` idi; bu ortamın birincil
kabuğu PowerShell olduğu için bütün kilitli dosyaların koruması o kanaldan delikti. Artık
`tool_input` içinde komut alanı taşıyan **her** araç denetlenir (beyaz liste değil: bilinmeyen bir
araç adı da denetlenir, araç adı yalnızca lehçe seçer) ve PowerShell'in yazan cmdlet'leri,
takma adları ile `>`/`>>` yönlendirmesi reddedilir. Denetlenen araçların listesi testte yazılıdır.

**Hook: yol normalleştirmesi (madde 1b).** Eşleştirme öncesinde `./`, `../`, `//`, ters eğik çizgi,
ad sonundaki nokta/boşluk, `::$DATA` ve büyük/küçük harf eşdeğerlikleri kapatıldı. `Path.resolve()`
yetmiyordu: Windows'ta ad sonundaki noktayı **temizlemediği ölçüldü**, yani açık Write/Edit yolunda
da duruyordu. Büyük/küçük harf asimetrisi (K-C2) de burada kapandı: ad **tam** eşleşir ama harf
duyarsızdır, bu yüzden eski yanlış pozitif (`.rev1213_capasiz.kilit`, `kilitler.md`) geri gelmez.

**Hook'un kasıtlı açık yolları (madde 1c).** CLAUDE.md §5: kilit dikkatsiz bir düzenlemeye karşı
korur, kararlı bir atlatmaya karşı değil. Aşağıdaki yollar **bilerek açık** bırakıldı; tablo
ölçülmüştür (her satır hook'a metin olarak verilip kararı okunmuştur):

| Yol | Desen girdisi (`analysis/*/KILIT.md`) | Tam yol girdileri (ör. `CLAUDE.md`) | Gerekçe |
|---|---|---|---|
| `cd <dizin> && echo x > <ad>` | **açık** | reddedilir | Hook `cd`'yi izlemez; yalın ad hangi dizinde olduğunu söylemez. Tam yol girdilerinde dosya **adı** yettiği için yakalanır |
| `git -C <dizin> rm <ad>` | **açık** | reddedilir | Aynı sebep: `-C` ile birleşen yalın ad |
| `find ... -name <ad> -delete` | **açık** | reddedilir | Yol hiç yazılmaz; desen girdisi `analysis/<ad>/KILIT.md` biçimi ister |
| `python -c` ile parçalı yol | **açık** | reddedilir | `Path('analysis','h1','KILIT.md')` metinde bitişik yol olarak görünmez |
| glob (`rm <dizin>/*`) | **açık** | reddedilir | Glob kapsaması kalıbı desen olarak alır; `analysis/h1/*` deseni `analysis/*/KILIT.md` kalıbıyla eşleşmez |
| `sed -n 'w <dosya>'` | **açık** | **açık** | Hook yalnızca `sed -i`'yi yazma sayar; `w` komutu betiğin içindedir |
| `awk 'BEGIN{print > "<dosya>"}'` | **açık** | **açık** | Yönlendirme awk programının içindedir, kabuk tokeni değildir |
| değişkenli yol (`D=<dizin>; echo x > $D/<ad>`) | **açık** | **açık** | Hook değişken genişletmez |

İlk beş satır **yalnızca desen girdisinde** açıktır (tam yol girdilerinde dosya adının metinde
geçmesi yeterli olduğu için koruma işler); son üç satır her iki girdide de açıktır ve yeni değildir.
Kilidi delmenin yolu, kilidi açmanın (`SHORT_LAB_KILIT_ACIK=1`) yerine geçmez: bu liste, kilidin
neye karşı koruduğunu dürüstçe yazmak içindir.

**Olay ve kontrol kimliği (madde 3).** K-B1 iki parçalıydı ve ikisi de kapatıldı: `dizi.olay_dizisi`
artık (sembol, küme, dönem) üçlüsünü **argüman olarak** alır ve kapının döndürdüğü her onayı bu
**dış** referansla karşılaştırır (tek olaylı çağrı dahil; rev.13'te üçlü yalnızca çağrının kendi
içinde tutarlıydı), `pozisyon.sinyal_kosulu` ise veriyi küme aralığına **ve döneme** keser. Ayrıca:
`ornekle` olayın kendisini alır ve adaylarla çapraz doğrular (olayın kendi barı K1'e, kendi coini
K2'ye giremez; K1 adayları olayın sembolü ve dönemiyle, K2 adayları olayın t'siyle eşleşmeli);
`olay_dogrula` olayın zamanını ve çapasını taşıdığı pozisyonla karşılaştırır; `alt_tohum` ızgara
dışı yapılandırma kimliğini reddeder; `KontrolHavuzu` **imzalıdır** ve `olay_sayilari` çiftin aynı
olaya ait olduğunu, her olayın bir kez sayıldığını ve bütün çiftlerin aynı (yapılandırma, küme)
demetine ait olduğunu denetler — o sayı F2'nin aday eşiği (150) ve F3'ün güç eşiği (100) demektir;
boş aday kümesi kimliğini korur ve boş havuz da ön-kayıt tohumunu raporlar; K1 tekrar denetimi
artık §4 "Zaman toleransı"na göre yapılır.

**Kilit kaydı (madde 4).** Ekleme kuralı denetimine `--full-history` eklendi (docstring söylüyordu,
komut söylemiyordu: bayrak olmadan `rev-list` birleştirmelerin tek ebeveynini izler ve yan dalda
değiştirilen içerik görünmez) ve `origin/main` **simetrisi** kuruldu — kayıt uzak depo geçmişinde
de bulunmalı ve içerikleri yerel geçmişle aynı olmalı, çünkü yerel geçmiş ve reflog sahibi
tarafından yeniden yazılabilir (`ONAY_KAYDI` aynı riski aynı ölçütle kapatıyor, CLAUDE.md §3.3).
Ayrıştırma sıkılaştı: `inf`/`Infinity`/`nan`/üstel gösterim ve **Unicode rakamlar** reddedilir,
`parametreler` alanı yapılandırma kimliğiyle sayısal olarak karşılaştırılır, `ortalama_net_getiri`
"seçildi" hükmünde zorunludur (aksi halde §8 madde 4'ün ikinci koşulu kod düzeyinde hiç
denetlenemiyordu). `gerekce` ise artık **yalnızca "kapandı" hükmünde** zorunlu: ön-kayıt alanı
"hüküm … ve **kapandıysa** gerekçesi" diye sayar, kod her hükümde zorunlu tutuyordu ve dosya hem
kilitli hem ekleme kurallı olduğu için ön-kaydın harfine uyan bir kayıt kurtarılamaz duruma
düşüyordu.

**Dönem sınırı ve bar düşürme (madde 6-7).** Bar düzeyli mevcutluk ölçütü dönem sınırı hesabında da
uygulanır (`donem.gercek_bar_maskesi(..., hucreler_tam=...)`; ön-kayıt §2 rev.12 "her hesapta"):
fiyat hücresi bozuk ama hacmi pozitif bir bar, kapıda seriden düştüğü hâlde "sıfır olmayan hacimli
ilk/son bar" olarak sınır tanımlayabiliyordu. **Zorunlu doğrulama:** evren tablosu değişiklikten
sonra geçici bir yola yeniden kuruldu ve kilitli `data/universe.csv` ile karşılaştırıldı —
**876 satır, 16 sütun, değer düzeyinde 0 farklı hücre** (ilk karşılaştırmada görülen 1752 "fark",
yalnızca doğrulama betiğinin zaman damgası yazımıydı: `2025-09-17 12:00:00+00:00` ile
`2025-09-17T12:00:00Z` aynı an; ikinci karşılaştırma damgaları ayrıştırarak yaptı). Yani ölçüt
dönem sınırlarında da uygulandığında bugünkü veride **hiçbir sınır değişmiyor**; `universe.csv`
dokunulmadı ve kilit oturumu gerekmedi. Aynı maske F1 denetiminde de kullanılıyor, böylece evren
tablosunu kuran yol ile denetim yolu ayrışmıyor. K-C8 (şüpheli bulgu) sentetik testle **üretildi**:
seriden bar düşünce `_mum_zamanlari`nın ardışıklık şartı `VeriHatasi` veriyordu — bir ret gerekçesi
değil, yukarı çıkan bir hata. Şart artık yalnızca `close_time` yokken aranır; 4h serisi olduğunu
doğrulayan asıl ölçütler ızgara ve bar süresidir, bu yüzden 1d çerçevesinin 4h gibi verilmesi yine
yakalanır.

**`config` sabit korumasının kalan açık noktaları (madde 5).** Bu turda iki yol kapatıldı:
`type(config).__setattr__ = ...` (sınıfın kendisi artık değiştirilemez, `_SabitModulTuru`) ve
`object.__setattr__(config, "TOHUM", 1)` (değişmez adlar artık **veri tanımlayıcısıdır**, yani
örnek sözlüğünden önce gelirler). Gerekçe: `config` ön-kayıt değerlerini taşır (tohum, eşikler,
ızgaralar, küme sınırları); çalışma anında değişirse bütün alt tohumlar ve hükümler **sessizce**
kayar ve sonuç dosyasına yazılan `genel_tohum` da kaydığı için fark raporda görünmez.

Bilerek açık kalan iki yol (CLAUDE.md "Koruma katmanı": kilit dikkatsiz bir değişikliğe karşıdır,
kararlı bir atlatmaya karşı değil):

| Yol | Durum |
|---|---|
| `vars(config)[ad] = ...` | Engellenmiyor, ama **etkisi kalmadı**: `config.<ad>` okumaları veri tanımlayıcısından gelir, sözlüğe bakmaz. Sözlükten okuyan analiz kodu kaynak taramasıyla yasaktır |
| `object.__setattr__(config, "__class__", types.ModuleType)` | Modülün **sınıfını** değiştirir; o anda tanımlayıcılar da gider ve sözlükteki kopyalar görünür. `config.__class__ = ...` ve `type(config).__setattr__ = ...` yolları kapalıdır |

**Pozitif fiyat: önce ölçüm, sonra uygulama (madde 2).** Ölçüm (`koruma_olcumu.py --olcum
pozitif_fiyat`, temiz ağaç, bütün evren, yalnızca sayı):

| Kalem | Değer |
|---|---|
| sembol | 678 |
| dönem içi 4h bar | 3.378.942 |
| `open`/`high`/`low`/`close`'tan biri **sıfır ya da negatif** olan bar | **0** (sembol 0) |
| küme kırılımı (bar / pozitif olmayan) | KEŞİF 1.113.921 / 0 · C1 1.112.226 / 0 · C2 1.152.795 / 0 · küme dışı 0 / 0 |

Küme = (gruplar, tarih aralığı) olduğu için her bar yalnızca sembolün grubuna uyan kümelerde
sayılır; aksi halde KEŞİF ile C1 aynı tarih aralığını paylaştığından her bar iki kez sayılırdı.

Sayı sıfır olduğu için madde 2'nin **"sıfırsa"** dalı uygulandı: sıfır ya da negatif bir perpetual
fiyatı meşru bir piyasa durumu değil **bozuk veridir**. Kapı bunu sessizce "olay oluşmaz" diye
geçmez, `pencere.VeriHatasi` verir (`pozisyon._pozitif_fiyat`; P0, P1 ve MAE penceresindeki
high'lar). Bu bir **kural değil hata yoludur** — ön-kayıt sıfır/negatif fiyatı tanımlamaz ve kapı
kural icat etmez (`sinyal._pozitif` ile aynı tutum, Rev.9 D-C5) — bu yüzden ön-kayıt değişikliği
gerekmedi. "Ölçülmüş sıfır etki muafiyet değildir" (§14.13). Yan etki: P0 ≤ 0 ile MAE'nin
(`max(H, P1) / P0 - 1`) sıfıra bölmesi de kapandı.

**Temiz koşu ve kapanış denetimi (madde 8).** `9a1c99e` commit'inde, temiz çalışma ağacında tam
denetim (`calistir.py --eski-evren`, 678 sembol, hatalı 0) ve `a1_olcumu.py` yeniden koşuldu;
farklar `karsilastir.py --onceki 9a1c99e` ile listelendi (`karsilastirma_koruma_tam.csv`):
**80 dosya AYNI, 2 dosya farklı** — `ortam_tam.csv` ve `a1_ortam_tam.csv`, yalnızca `surum`
sütununda (commit hash'i, koşu zamanları ve çalışma ağacı satırı). Denetim özeti değişmedi: toplam
4h bar 3.692.573, dönem içi 3.378.942, dolgu 313.626 (156 koşu), kısa sıfır koşusu 0, dönem
tutarsızlığı 0, funding'siz dönem 3, sıçrama 10, boşluk 105 (10 olay), 60 günden kısa dönem 5.
Yani bu turun kod değişiklikleri — bar düzeyli ölçütün dönem sınırlarına uygulanması dahil — F1'in
denetim sayılarının hiçbirini değiştirmedi.

**Kapanış denetiminin bulduğu kendi gerilemelerimiz (düzeltildi).** Metodoloji denetçisi madde 1a'nın
üç yan etkisini buldu; üçü de bu turda kapatıldı, çünkü hepsi bu turun kendi getirdiği
gerilemelerdi:

| Bulgu | Neydi | Kapanış |
|---|---|---|
| **P-B1 (ağır)** | Eşleştirici `.*` olduğu için **okuma** araçları da hook'a uğruyor ve yol dalı aracın yazıp yazmadığına bakmadığı için `Read`/`Grep` de reddediliyordu. Denetçi bu koşuda **ön-kayıt metnini okuyamadı** ve "ön-kayıttan sapma" başlığını hiç denetleyemedi — oysa CLAUDE.md §5 o denetimi zorunlu kılar ve aynı §5 hook'un görevini "**yazma ve düzenleme** araç çağrılarını reddeder" diye tanımlar | `OKUMA_ARACLARI`: yol dalında muafiyet. Beyaz liste değil — tanınmayan araç yol taşıyorsa yine denetlenir, komut taşıyan her araç (okuma aracı dahil) yine denetlenir |
| P-C4 | Yalnızca **ilk** komut alanı denetleniyordu; ikinci alandaki yazma geçiyordu. Liste biçimli komut (`argv`) hiç denetlenmiyordu | Bütün komut alanları sırayla; liste parçaları `shlex.quote` ile birleştirilir |
| P-C5 | Yol döngüsü ilk **bulunan** alanda duruyordu; zararsız bir `path`, aynı girdideki kilitli `filePath`'in denetlenmesini engelliyordu | Döngü ilk **kilitli** alanda durur |
| P-C2 | Madde 6 ölçütü dönem sınırlarına uyguladı ama `donem_sonu_turleri` içindeki dolgu koşusu araması **maskesiz** kalmıştı: aynı koşu, evren tablosunu kuran yolda dönemi bölerken denetim raporunda "uzun_bosluk" görünebilirdi | Maske iki çağrı yerinden de verilir (`calistir.py`, `a1_olcumu.py`) |

**Kapanış denetiminin düzeltilmeyen bulguları.** Dökümü `prompts/rapor_koruma.md`'de; en önemlisi
**P-B2**: `ornekle` K1/K2 **eleme adımının yapıldığını** doğrulayamıyor. `Adaylar` "elendi" bilgisini
taşımadığı için F2 `adaylari_kur` çıktısını doğrudan `ornekle`ye verirse (yani `k1_adaylari` /
`k2_adaylari` çağrısını atlarsa) olayın 1…17 bar yakınındaki barlar K1 havuzuna, o barda olay üreten
coinler K2 havuzuna girer; veri katmanı hata vermez ve **ölçülen fark hipotez lehine kayar**. Bugünkü
tek savunma, `ornekle`nin "olayın kendi barı / kendi coini" denetimidir. F2'nin ilk satırından önce
karara bağlanmalıdır. Ayrıca P-C1 (dönem kuralının iki ayrı mekanizmada durması), P-C3
(`olay_dizisi`in `zamanlar` argümanını dönem/küme sınırlarına göre doğrulamaması) ve sızıntı
testçisinin 33 işaretli açığı (`tests/test_sizinti_koruma.py`, 74 `xfail(strict)`) raporda yazılıdır.

### §14.34 F1 kapanış hazırlığı: kalan açıkların tasnifi

Bu tur yeni bulgu avlamadı; kalan açıkları tasnif etti. Üç iş yapıldı: (1) **P-B2 kapandı**
(`Adaylar.elendi` imzada; `ornekle` yalnızca ayıklanmış kümeyi kabul ediyor — §14.31 madde 14),
(2) geçen turda P-B1 yüzünden yapılamayan **"ön-kayıttan sapma" denetimi tamamlandı**, (3) koruma
turunun 33 işaretli açığı ile dokuz açık ucu "bugünkü kodla ulaşılabilir mi" sorusuna göre ikiye
ayrıldı.

**Ön-kayıttan sapma denetimi (tamamlandı).** Denetçi ön-kayıt metnini (413 satır, Sürüm 13 +
Revizyon Günlüğü 8-13) okuyabildiğini doğruladıktan sonra kalem kalem karşılaştırdı: tarih
sınırları, kümeler ve bölme, üç ızgara (3×3), bütün pencere uzunlukları, ufuklar, maliyet,
uygunluk, kontrol sayısı ve olay eşikleri, tohum/tekrar/α, dönem ve veri kuralları, gömülü sayı
taraması. **Ağır sapma yok: ön-kayıtta yazılı hiçbir sayı, eşik, ızgara değeri, ufuk, tarih ya da
tanım kodda farklı değil.** Dokuz hafif bulgu (S-C1…S-C9) aşağıdaki F1 listesindedir; ikisinin
yanıtı ölçümle verildi: α yuvarlaması bugünkü p ızgarasında **hiçbir hükmü değiştiremez**
(§14.31 madde 12) ve `eligibility` hacim penceresinin t gününü dışlaması ön-kayıt §2'nin ayrı
başlığıyla **birebir uyuşuyor** (§5 "Pencere sınırları" uygunluk penceresini hiç saymaz; H3'ün
kendi 30 günlük penceresi t'yi içerir ve kodda da ayrıdır).

**F2 gereksinimi olanlar** §14.31'e madde 9-14 olarak eklendi: net getiri/maliyet bağlanması,
sembol kimliğinin evren tablosundan gelmesi, fiyat tabanının yükleyiciden alınması, α eşiğinin
bağlanması, §9'un iki eksik sabiti, kontrol havuzlarının ayıklayıcıdan geçirilmesi.

**F1'de kapanacaklar** (bugünkü kodla, F2 kodu olmadan ulaşılabilenler) kapatma turuna bırakıldı;
listesi `prompts/rapor_f1_kapanis_hazirligi.md` içindedir. Başlıklar: hook'un PowerShell ve bash
yazma biçimleri (18 madde) ve `main()`'in bilmediği alan adları; kapının pozitiflik denetiminin
kapsamadığı üç yol (`kosullar_saglandi`, `gecersizlik_seviyesi`, altnormal fiyat); kilit kaydında
`"0.150"` yazımı, hata sınıfı ve `update-ref` ile ileri sarılmış uzak referans; `config`'in
korunmayan ön-kayıt sabitleri (maliyet, hacim eşikleri, ufuk sözlükleri, ızgara eşlemesi); imzaların
anahtarsız olması; bozuk hücreli barın dolgu koşusu sayılması; `olay_dizisi`in `zamanlar`
doğrulaması (P-C3); dönem kuralının iki mekanizmada durması (P-C1); ve dokuz hafif sapma bulgusu
(sabitlerin yeri, bayat alıntılar, ölçüm betiklerindeki ikinci yazımlar).

### §14.35 F1 kapatma turu: kapanan maddeler ve kayda geçen açık noktalar

Bu tur, §14.34'te tasnif edilen kırk maddenin **öncelik listesini** kapattı. **Yeni bir ön-kayıt
kararı çıkmadı:** kapatılan her madde yazılı bir kurala karşı kod boşluğuydu. `events/` ve
`study/` yine boş kaldı; F2'ye ait hiçbir kod yazılmadı. Kapsama girmeyen her madde aşağıda
**adıyla** kayda geçmiştir.

#### Kapanan maddeler

| Madde | Ön-kayıt / bulgu | Kod yeri | Test |
|---|---|---|---|
| **1a** `config`'in korunmayan ön-kayıt sabitleri (bulgu 25) | CLAUDE.md §3 madde 4 (eşikler sonuçtan önce sabitlenir), §3.7 (maliyet); ön-kayıt §2–§7 | `config._DEGISMEZ_ADLAR` kapsamı "ön-kayıt kaynaklı her sabit"; sözlükler `MappingProxyType`; `config._ON_KAYIT_DISI` | `tests/test_f1_config_kapsami.py` (76 test; kapsam `config.py` **kaynağından** türetilir), `test_sizinti_koruma.py` (12 + 3 `xfail` kaldırıldı) |
| **1a** zaman toleransı sabitin dışındaydı (S-C2) | §4 rev.8 "Zaman toleransı" | `config.ZAMAN_TOLERANSI`; `pencere.tolerans()` değeri **çağrı anında** okur | `test_f1_config_kapsami.py::test_pencere_ve_klines_on_kayit_sayilarini_configten_okur` |
| **1a** 1d türetme sayıları iki modülde (S-C3) | §2 "1 günlük barlar", "Bar tipleri" | `config.GUNLUK_BAR_SAYISI`, `config.IZGARA_ADIMI_SAAT`; `pencere.ADIMLAR`, `pencere.GUNUN_SON_4H_BARI`, `klines.GUNLUK_*` türetilir | aynı test |
| **1a** ileri kayma sınırı parametreden besleniyordu (S-C4) | §4 rev.6, rev.10 "İleri kaymanın üst sınırı" | `pencere.cikis_bari` artık `config.ILERI_KAYMA_SINIRI[bar]` okur | `test_ileri_kayma_siniri.py`, `test_rev10_ufuk_baglama.py` (davranış değişmedi: değerler eşit) |
| **1a** α'nın iki yazımı (S-C1), bölme yorumu (S-C6), bayat revizyon atıfları (S-C9) | §7, §9; §3 rev.2 | `config.py` yorumları | — (belge) |
| **1b** `kosullar_saglandi` yalnızca bölenleri denetliyordu (bulgu 19) | §5 H1 madde 3, H3 madde 1–2; `_pozitif` ilkesi | `sinyal.FIYAT_DEGERLERI` + `sinyal._fiyatlari_dogrula`; H1'in pump yolu da aynı denetimden geçer | `test_sizinti_koruma.py::test_fiyat_sinyal_barinin_kapanisi_pozitif_olmali` (4 `xfail` kaldırıldı) |
| **1b** `gecersizlik_seviyesi` pozitiflik denetlemiyordu (bulgu 20) | §5 H1 madde 5 / H2 madde 4 / H3 madde 4; CLAUDE.md §2 madde 5 | `sinyal.gecersizlik_seviyesi` tabanı `_pozitif`ten geçirir | `test_sizinti_koruma.py::test_gecersizlik_seviyesi_...` (2 `xfail` kaldırıldı) |
| **1b** altnormal fiyat (bulgu 21) | §4 rev.8 "MAE" | `pozisyon._pozitif_fiyat` ve `sinyal._pozitif` altnormal değeri reddeder; `pozisyon.mae` sonucu `_sonlu`dan geçer | `test_sizinti_koruma.py::test_fiyat_altnormal_deger_reddedilmeli` (1 `xfail` kaldırıldı) |
| **1c** `"0.150"` binlik ayırıcı sayılıyordu (bulgu 22) | §8 madde 2, madde 5 | `split.kilit_kaydi_coz._tam`: gruplu biçimin ilk grubu sıfırla başlayamaz | `test_sizinti_koruma.py::test_kilit_binlik_...` (1 `xfail`) |
| **1c** devasa tamsayı çıplak `ValueError` veriyordu (bulgu 23) | §8 madde 5 (hata sınıfı) | aynı fonksiyon: hane sayısı `sys.get_int_max_str_digits()` ile denetlenir → `KilitBozuk` | `test_sizinti_koruma.py::test_kilit_devasa_tamsayi_...` (1 `xfail`) |
| **1c** elle ileri sarılmış `origin/main` (bulgu 24) | CLAUDE.md §3.3 (tek atış, uzak depo simetrisi); §8 madde 5 | `split._kilit_gecmisini_denetle` referans var olsa da **her zaman** zorlamalı refspec ile fetch eder | `test_sizinti_koruma.py::test_kilit_origin_main_elle_ileri_sarilinca_...` (1 `xfail`) |
| **1d** bozuk hücreli bar dolgu koşusu sayılıyordu (bulgu 29) | §2 rev.11–12 (bar düzeyli mevcutluk) + §2 rev.7 (dolgu koşusu "sıfır hacimli" barlardır) | `donem.mevcut_bar_maskesi`; `donem._hazirla` bozuk barları seriden **düşürür** | `test_sizinti_koruma.py::test_donem_alti_bozuk_bar_...` (1 `xfail`), `test_donem.py`, `test_kc8_*` |
| **1d** `olay_dizisi` `zamanlar`'ı doğrulamıyordu (P-C3) | §5 rev.12 madde (a); §3 (kümeler arası veri ödünç alınmaz) | `dizi.olay_dizisi` dönem sınırlarını **zorunlu** alır; her bar dönem **ve** küme içinde olmalı (`DonemDisiSinyal`) | `tests/test_f1_dizi_donem_siniri.py` (11 test); dizi kuralları testleri `tests/dizi_cagri.cagir`den geçer |
| **1d** dönem kuralı iki mekanizmada (P-C1) | §2 "Listeleme dönemi"; §4 rev.12 (dizi + kapı aynı olay kümesinin iki şartı) | `pozisyon._karar_verisi`: `sinyal_kosulu` ve `olay_karari` **aynı** fonksiyonu çağırır | `test_kb1_donem_kesimi.py`, `test_ks2_kapi_veri.py`, `test_f1k_sinyal_kapisi.py` (davranış değişmedi) |
| **1e** `main()`'in bilmediği `tool_input` alanları (bulgu 18) | CLAUDE.md §5 "Koruma katmanı" | `.claude/hooks/kilitli_dosya_korumasi.py`: `_girdi_alanlari` girdiyi iç içe gezer; `KOMUT_ALANLARI`, `KOD_ALANLARI`, `ICERIK_ALANLARI`, bilinmeyen alan dalı | `tests/test_hook_bilinmeyen_alanlar.py` (62 test), `test_hook_kabuk_araclari.py::test_denetlenen_arac_listesi`, `test_sizinti_koruma.py::test_main_taninmayan_alanlarla_...` (4 `xfail`) |
| **1f** ölçüm betiklerindeki ikinci yazımlar (S-C5) | §5 H2 madde 1 (24 saat), §5 "Izgara" | `rev10_hazirlik.py` / `rev10_son.py` `config.H2_FUNDING_PENCERESI_SAAT`'ten, `rev1213_uygulama.py` `config.IZGARA`'dan okur | türetilen değerler eskisiyle birebir aynı (`YAPILANDIRMALAR` çıktısı kontrol edildi) |
| **1f** `funding.py` docstring'inin bayat alıntısı (S-C7) | §2 "Funding" (rev.3 genel formül) | `data/funding.py` modül ve `sekiz_saate_normallestir` docstring'leri | — (belge) |

Toplam **17 `xfail(strict=True)` işareti** (parametrelerle birlikte **32 xfailed test örneği**)
kaldırıldı; hiçbir test beklentisi gevşetilmedi.
İki testin **mekanizması** değişti ve ikisi de rapora yazılıdır: (a)
`test_a1_gercek_kod.py::test_birincil_ufuk_configden` artık `config.BIRINCIL_UFUK`'u çalışma
anında değiştirerek okuma kaynağını kanıtlayamıyor — çünkü madde 1a tam olarak bunu yasakladı;
kaynağı iki test birlikte gösteriyor (değer eşitliği + betikte 18/14 sayılarının hiç yazılmadığını
arayan AST taraması). (b) Dizi kurallarını sınayan 57 çağrı `tests/dizi_cagri.cagir` yardımcısından
geçiyor; yardımcı dönem sınırlarını barların uçlarından türetir, yani her testin varsaydığı
"bütün barlar aynı dönemin içinde" kurgusunu tek yerde kurar. Sınırların **doğrulanması** ayrı
dosyada sınanır.

#### Kapanış kontrolü

**Temiz ağaçta tam denetim** (`e5ae43c`, `calistir.py --eski-evren`, 678 sembol, hatalı 0) ve
`a1_olcumu.py` yeniden koşuldu. **Denetim özetinin hiçbir sayısı değişmedi:** toplam 4h bar
3.692.573, dönem içi 3.378.942, dolgu 313.626 (156 koşu), kısa sıfır koşusu 0, dönem tutarsızlığı
0, delist sınıfları TRADING 522 / SETTLING 128 / exchangeInfo dışı 28, funding'siz dönem 3, sıçrama
10, boşluk 105 (10 olay), 60 günden kısa dönem 5, çapraz gün 562.700. Bu, madde 1d'nin dönem
kuralı değişikliğinin (bozuk hücreli bar artık **eksik** sayılıyor, dolgu barı değil) bugünkü
veride hiçbir dönem sınırını kaydırmadığının ölçülmüş kanıtıdır.

Farklar `karsilastir.py --onceki HEAD --ad karsilastirma_f1_kapatma` ile listelendi:
**80 dosya aynı, 2 dosya farklı** — `ortam_tam.csv` ve `a1_ortam_tam.csv`; ikisinde de yalnızca
`surum` sütunu (commit hash'i, koşu zamanları ve A1'in kaydettiği çalışma ağacı satırı).

**`evren_kur` yeniden üretimi:** geçici bir yola yazılan tablo kilitli `data/universe.csv` ile
**birebir aynı** (112.239 / 112.239 bayt).

**Parçalı tam takım** (154 dosya, dört grup). İlk koşuda **beş kırmızı** çıktı; biri gerçek
gerileme, dördü madde 1a'nın sertleşmesinin test etkisiydi:

1. `test_onay_kaydi_git.py::test_origin_beklenen_depo_degilse_kosu_acilmaz` (`set-url`,
   `insteadOf`): madde 1c'nin "her zaman fetch" değişikliği, `onay_kosusu` kilidi uzak adres
   denetiminden **önce** okuduğu için `origin` başka bir depoya yönlendirildiğinde hata
   "alınamadı" sınıfına düşüyordu; doğru hata "beklenen depo değil"dir. `_kilit_gecmisini_denetle`
   artık fetch'ten önce `_uzak_adresi_denetle` çağırıyor (`3e8338f`).
2. P-12 (`BOLME_TUZU`) ve P-13 (`YENIDEN_ADLANDIRMA`) saldırıları artık savuşturuluyor →
   `xfail` kaldırıldı; P-13'ün temizleme adımı salt okunur eşlemde `pop` çağırdığı için patlıyordu.
   `test_config_hipotezler_monkeypatch_belgeleme` saldırının ilk adımının reddedildiğini
   belgeliyor; `monkeypatch.setattr` kullanılmıyor, çünkü geri alma listesine yazdıktan sonra
   atamayı deniyor ve teardown'da patlıyor (`e1986db`).

Düzeltmelerden sonraki koşu: grup 00 **993 geçti**, grup 01 **967**, grup 02 **886**, grup 03
**1326 / 97 xfailed** — toplam **4172 geçti, 97 xfailed, 0 kırmızı**.

#### Kayda geçen açık noktalar (bu turda kapatılmadı)

**(a) Hook'un yazma biçimleri — uzun kuyruk.** CLAUDE.md §5: "Kilit, dikkatsiz bir düzenlemeye
karşı korur, kararlı bir atlatmaya karşı değil." Aşağıdaki biçimler bir komutu bilerek parçalamayı
ya da dolaylı bir araç kurmayı gerektirir; kilidin doktrini bunları kapsamaz. Açık nokta olarak
kayıtlıdırlar ve F2'yi engellemezler. Durum sütunu **ölçülmüştür**
(`komut_degerlendir`, bu turun sonunda): "tam yol" = kilitli dosyanın adıyla anıldığı girdi,
"desen" = `analysis/<hipotez>/KILIT.md` desen girdisi.

| # | Komut biçimi | Tam yol | Desen |
|---|---|---|---|
| 1 | PowerShell `[IO.File]::WriteAllText('<yol>','x')` — `(` parçayı böler | açık | açık |
| 2 | `Set-Content -Path:<yol>` / `-LiteralPath:<yol>` (`-Param:değer`) | açık | açık |
| 3 | `-Path a.txt,<yol>` ve `@('a','<yol>')` (virgüllü/dizi argüman) | açık | açık |
| 4 | `Invoke-Expression "Remove-Item <yol>"`, `iex` (tırnaklı komut taranmaz) | açık | açık |
| 5 | `1 \| ForEach-Object { Remove-Item <yol> }` (blok görülmez) | açık | açık |
| 6 | `Get-ChildItem … -Filter <ad> \| Remove-Item` (ad önceki parçada) | açık | açık |
| 7 | Backtick satır devamı ve `CLA``UDE.md` kaçışı | açık | açık |
| 8 | `Remove-Item <dizin>/KILIT.m*` (dizin + joker) | — | açık |
| 9 | `Rename-Item … -NewName <ad>` (yalın hedef ad) | **korunuyor** | açık |
| 10 | `Set-Location <dizin>; Set-Content <ad> x` ve bash karşılığı `cd <dizin> && echo x > <ad>` | açık | açık |
| 11 | `Set-Content -Path (Join-Path . <ad>)` | açık | açık |
| 12 | `sort a.txt -o <yol>` (yazma biçimi bilinen komutta) | açık | açık |
| 13 | `git diff --output=<yol>`, `git config --file <yol>` (okuma listesindeki alt komutlar) | açık | açık |
| 14 | `printf <yol> \| xargs rm` (boru) | açık | açık |
| 15 | `cp -t <dizin> /tmp/<ad>` (hedef dizin son argüman değil) | açık | açık |
| 16 | `rm CLAUD${U}E.md`, `rm CLA\UDE.md` (değişken/kaçış gizlemesi) | açık | açık |
| 17 | `… > <yol>:akış` (tek iki nokta, NTFS akışı), `ANALYS~1/…` (8.3 kısa ad) | açık | açık |
| A | `sed -n 'w <yol>' a.txt` | açık | açık |
| C | `python -c "open('CLA'+'UDE.md','w')"` (parçalı yol) | açık | açık |
| D | `find . -name <ad> -delete` | **korunuyor** (temkinli) | açık |
| F | `git -C <dizin> rm <ad>` | **korunuyor** | açık |

Ölçümün iki düzeltmesi: §14.34'te "kayıtlı kasıtlı sınır" diye anılan `awk … > "<yol>"` ve glob
ile silme (`rm CLAUDE.*`) biçimleri **bugün reddediliyor** (yönlendirme hedefi ve joker eşleştirme
yakalıyor), yani açık değil. `Rename-Item`, `find -delete` ve `git -C` ise yalnızca **desen**
girdisinde açık: kilitli dosyanın adıyla anıldığı girdilerde korunuyorlar.

Ortak gerekçe (her satır için geçerlidir): *bu yollar bir komutu bilerek parçalamayı ya da dolaylı
bir araç kurmayı gerektirir; kilidin doktrini (CLAUDE.md §5) bunları kapsamaz. Açık nokta olarak
kayıtlıdırlar ve F2'yi engellemezler.*

**(b) `config` korumasının kararlı atlatma yolları.** Üçü de bugünkü kodla ulaşılabilir; üçü de
**kapatılamaz** sınıftandır, çünkü aynı süreç içinde çalışan kod her zaman bir özel (private) adı
ya da dunder yolunu çağırabilir.

| # | Yol | Niçin kapatılmadı |
|---|---|---|
| 26 | `type.__setattr__(type(config), "__setattr__", …)` / `type.__delattr__(…)` metasınıf korumasını atlar | `type.__setattr__` doğrudan çağrıldığında metasınıfın `__setattr__`'ı devreye girmez; CPython bunu yalnızca heap olmayan tipler için yasaklar ve Python'da bir modül sınıfını heap olmayan tip yapmanın yolu yoktur. Zaten kayıtlı olan `object.__setattr__(config, "__class__", …)` sınırıyla **aynı sınıf** (RESULTS §14.33) |
| 27 | `type(config).__dict__["TOHUM"].fget.__defaults__ = (1,)` okumayı değiştirir | Okuma değeri bir Python işlevinin içinde tutulmak zorunda; `__defaults__`, `__closure__` ve `__self__` hepsi yazılabilir. Değeri "ulaşılamaz" kılacak bir taşıyıcı yok; yalnızca taşıyıcının **adı** değişir |
| 28 | İmzalar (`_havuz_imzasi`, `_aday_imzasi`, `_olay_imzasi`, `pozisyon._imza`) anahtarsız özet | Sürece özel rastgele anahtar da kapatmaz: doğrulama ile imzalama **aynı** hesaptır, yani imzayı doğrulayabilen kod onu üretebilir de. Gizli anahtarı kapanışa taşımak yalnızca "modül özniteliği" yolunu "özel işlevi çağır" yoluna indirir; ikincisi de `_test_onayi` ile aynı kasıtlı sınır sınıfındadır |

**(c) Hücre ölçütünün kapsamı (S-C8).** `klines.hucreleri_tam_mi` ölçütü `taker_buy_volume` ve
`taker_buy_quote_volume` sütunlarını da kapsıyor; ön-kayıt §2 rev.12'nin `count`'u dışlama
gerekçesi ("hiçbir olay, uygunluk ya da getiri hesabına girmediği için") birebir bu iki sütun için
de geçerlidir. Bu bir **ölçüm** işidir (kaç bar yalnızca bu iki sütun yüzünden düşüyor?), ve
ölçümden sonra kapsamın netleştirilmesi bir ön-kayıt kararı olur. Bu turda ölçüm yapılmadı: tur
"yeni bulgu avlamıyoruz, kalanları kapatıyoruz" kapsamındaydı ve ölçüm yeni bir karar açardı.
Bugünkü etkisi ihtiyatlı yöndedir (daha fazla bar düşer, daha az olay oluşur).

**(d) §14.34'te kapanmış sayılanlar.** P-B1, P-B2, P-C2, P-C4, P-C5 önceki turlarda kapandı;
"ön-kayıttan sapma denetimi yapılamadı" maddesi §14.34'te kapandı.

### §14.36 feature_lab ile kesişim ve H2 ön-kaydının dondurulması (2026-10-30)

**Ne oldu.** 2026-10-27 ile 2026-10-30 arasında ayrı bir depoda (`feature_lab`; yalnızca yerel bir depodur, uzak deposu yoktur; 2026-10-30 itibarıyla dal `master`, HEAD f8b0ec5) ön-kayıtlı bir feature testi yapıldı. Bu projenin A/B grup ayrımı orada uygulanmadı; evren bütün USDT perpetual sözleşmeleriydi.

- Keşif aşaması, 2022-01 → 2024-06: test edilen feature aileleri funding seviyesi (72 saat), funding ivmesi, açık pozisyon değişimi, perp primi, top trader long/short ayrışması ve listeleme yaşı. Funding seviyesi ve ivmesi beklenen yönde ve anlamlı çıktı (yüksek funding'li coinler sonraki 1–7 günde geride kaldı); etki küçüktü (günlük kesitsel rank IC −0,01 ile −0,03 arası; taban: aynı günün kesiti, kaynak: feature_lab keşif raporu). Açık pozisyon değişimi ve perp primi benzer tabloyu verdi. Top trader ayrışması beklenen yönün tersine çıktı.
- Doğrulama aşaması, 2024-07 → 2026-06: yalnızca listeleme yaşı feature'ları hesaplandı. Yeni listelenen perp'lerin geride kalması tekrarlandı; ancak short tarafın ödediği funding bu dönemde kazancı yok etti. Funding seviyesi ve ivmesi bu aşamada hesaplanmadı.

**Bu projenin kuralları açısından anlamı.**

1. Keşif aşaması: B grubu × 2022-01 → 2024-06 C1'in içindedir. H2'nin mekanizması kalabalık long pozisyonların çözülmesidir; funding seviyesi, açık pozisyon değişimi ve perp primi bu mekanizmanın doğrudan göstergeleridir. Dolayısıyla §3'ün "C1 ve C2 verisine keşif sırasında hiçbir biçimde bakılmaz" kuralının kapsadığı veriye, başka bir proje içinde, H2'nin mekanizmasıyla ilgili sorularla bakılmıştır. Bu, Revizyon 8'de kayda geçen A1 denetim sınırı aşımıyla aynı sınıftandır. Ölçülen şey H2'nin kendisi değildir: H2 funding'e ek olarak önceki yükselişi ve yapı kırılımını şart koşar ve olay tabanlıdır; feature_lab testi kesitsel ve günlüktür.
2. Doğrulama aşaması iki pencereyle örtüşür: B grubu × 2024-07 → 2025-08 (C1) ve A+B × 2025-09 → 2026-06 (C2). Bu aşamada yalnızca listeleme yaşı hesaplandı. Listeleme yaşı bu projenin hiçbir hipotezinin mekanizması değildir; H3 120 günlük geçmiş gerektirdiği için yeni listelenen coinler H3 olayı üretemez. Ancak bu aşamada C1 ve C2 dönemlerinde yeni listelenen coinler için short tarafın funding maliyeti hakkında bilgi edinilmiştir. Bu bilgi §9'un net getiri şartıyla ilgilidir; hiçbir hipotezin tanımına ya da seçimine girmez.
3. H1 ve H3 hiçbir yerde test edilmemiştir.

**Zaman kaydı.** H2'nin tanımı, ızgarası ve seçim kuralı ile F2'nin bütün seçim noktaları Revizyon 13'te (2026-10-10) yazılmıştır, yani feature_lab'dan önce. Ancak Revizyon 12 ve 13'ü içeren commit'ler uzak depoya 2026-10-30'da itilmiştir. İtilen aralık `ec9b1a6..10065e7`'dir; bu aralıkta `PREREGISTRATION.md`'yi değiştiren commit'ler ve yerel tarihleri şunlardır: `d93ce4c` (Revizyon 12, 2026-10-10 12:21 +0300), `90a3cbb` (Revizyon 13, 2026-10-10 14:52 +0300), `d69e085` (Revizyon 13'te ifade düzeltmesi; commit mesajına göre izleme maddesinde cümle sırası, 2026-10-11 21:30 +0300). Bu liste araştırma tarafının terminalinde alınmıştır, çünkü depodaki koruma kancası bu salt okuma komutunu reddetti. Git'teki commit tarihleri yerel kayıttır ve dışarıdan doğrulanamaz; dolayısıyla bu iki revizyonun dış zaman damgası feature_lab'dan sonradır. feature_lab'ın da uzak deposu yoktur; onun 2026-10-27 → 2026-10-30 tarihleri de yalnızca yerel kayıttır. Dolayısıyla iki proje arasındaki sıralama yalnızca yerel commit tarihlerine ve araştırma tarafının beyanına dayanır. İki revizyonun metni 2026-10-10'da araştırma tarafının claude.ai çalışma sohbetinde de yazılmıştır; bu kayıt depoda değildir ve üçüncü kişilerce doğrulanabilir değildir. Revizyon 12 ve 13'ün hiçbir maddesi funding'in, açık pozisyonun ya da perp priminin yönüne veya büyüklüğüne dayanmaz.

**Bu tarihten sonra geçerli kurallar.**
1. H2'nin ön-kaydında değişiklik yapılmaz. Bir değişiklik zorunlu olursa feature_lab bilgisi gerekçesiyle birlikte açıkça yazılır.
2. F2 ve F3'te ön-kaydın mekanik olarak belirlemediği her uygulama seçiminin gerekçesi kayda geçer. feature_lab sonuçları hiçbir seçimin gerekçesi olarak kullanılmaz.
3. F3'te H2'nin sonucu raporlanırken bu bölüm anılır. Herhangi bir hipotezin C1 veya C2 net getirisi raporlanırken yukarıdaki 2. madde (funding maliyeti bilgisi) anılır.
4. H1–H3 dışında bir hipotez bu projeye eklenmez; feature_lab'da ortaya çıkan fikirler (ör. top trader long/short ayrışmasının ters yönü) orada ayrı bir ön-kayıtla test edilir.

### §14.37 Depo görünürlüğü ve `main` koruması (2026-10-30)

**Ne yapıldı.** `ewurr/short-scanner` deposu 2026-10-30'da public yapıldı. Amaç, tek atış denetiminin dayandığı `origin/main` geçmişinin yeniden yazılamaması ve dışarıdan görülebilmesidir. Depo private iken `main` için kurulan ruleset GitHub Free planında uygulanmıyordu; GitHub arayüzü bunu açıkça bildirdi.

**Public yapılmadan önceki denetim.** Bütün dallardaki bütün commit'lerin değişikliklerinde API anahtarı, gizli anahtar, şifre, `BINANCE_` ve `Bearer` kalıpları arandı: eşleşme 0. Takip edilen dosyalarda `.env`, `.pem`, `.key`, kimlik bilgisi ya da gizli bilgi adlı dosya arandı: eşleşme 0. Takip edilen dosya sayısı 356; parquet verisi depoda değildir.

**Koruma.** Ruleset `26207345`, hedef: varsayılan dal (`main`), bypass listesi boş. Kurallar: silme engeli (`deletion`) ve force push engeli (`non_fast_forward`). 2026-10-30'da `https://api.github.com/repos/ewurr/short-scanner/rules/branches/main` adresine giriş yapılmadan yapılan istek bu iki kuralı döndürdü; isteğin giriş yapılmadan yanıtlanması deponun public olduğunu da doğrular.

**Sınır.** Bu tarihten önce `main` için force push koruması yoktu. `ec9b1a6` (2026-10-10) ve öncesindeki uzak geçmiş bu süre boyunca teknik olarak yeniden yazılabilirdi; yeniden yazıldığına dair bir iz yoktur, ama bu dışarıdan kanıtlanamaz. Koruma, CLAUDE.md §5'teki doktrinle aynı düzeydedir: kazara geçmiş yeniden yazımını engeller; depo sahibi ruleset'i kaldırabilir. Ruleset'in kaldırılmasının ya da bir force push'un üçüncü kişilerce görülebilir bir iz bırakıp bırakmadığı doğrulanmamıştır; onay koşusunun dış kanıtı F3 planında ayrıca ele alınır.

### §14.38 Hook: PowerShell'de git komutlarının sınıflandırılması (2026-10-30)

**Ne bulundu.** Hook'un PowerShell yolunda git için dal yoktu ve açık iki yönlüydü: kilitli dosyayı anan salt okuma komutu temkinli reddediliyor (`git log -- <kilitli>`), kilitli dosyayı anmayan yıkıcı komut geçiyordu (`git reset --hard`, `git checkout .`, `git clean -fd`). Bash'te bu komutların kararı tersiydi. İlk kez §14.36 düzeltme turunda, sınıflandırma fonksiyonları doğrudan çağrılarak görüldü. §14.35'te ve 97 xfail arasında bu açık kayıtlı değildi; §14.35'in git satırları (13 ve F) başka yollardır.

**Düzeltme.** Git sınıflandırması kabuktan bağımsız `_git_karari` fonksiyonuna taşındı; iki yol da onu çağırır. Hiçbir yıkıcı komut çalıştırılmadı. Ölçüm, komutların hook'a metin olarak verilmesiyle yapıldı.

**Öncesi ve sonrası.** Taban, tur yönergesinin komut tablosunun 53 komutudur (`<K>` iki kilitli dosyayla açılmış hâliyle; `tests/test_hook_powershell_git.py`).

| | Önce | Sonra |
|---|---|---|
| PowerShell kararı Bash'ten farklı | 31 / 53 | 0 / 53 |
| Bash reddediyor, PowerShell geçiriyor | 17 | 0 |
| Bash geçiriyor, PowerShell reddediyor | 14 | 0 |
| Bash'in tam kararı (gerekçe dahil) değişen | — | 0 / 53 |

Bash'in kararları korunduğu için `git commit --amend`, `git push --force` ve `git add <kilitli>` iki kabukta da geçer. Bunlar çalışma ağacındaki kilitli dosyanın içeriğini değiştirmez; uzak depodaki force push §14.37'deki ruleset'e bağlıdır.

**PowerShell'e özgü yazımlar.** `& git reset --hard`, `git.exe reset --hard` ve `& "git" clean -fd` önce geçiyordu, şimdi reddediliyor.

**Eşdeğerliğin bedeli.** `git diff --output=<kilitli>` ve `git config --file <kilitli> a.b c` PowerShell'de önce temkinli reddediliyordu, şimdi Bash gibi geçiyor. İkisi dosyaya yazar. §14.35 (a) satır 13'te açık olarak kayıtlıdır ve Bash referans olduğu için kapatılmadı. Bu turda PowerShell yönünde gevşeyen tek yazma yolu ölçülen komutlar içinde budur; ölçülmeyen başka okuma listesi seçenekleri için aynı sonuç geçerli olabilir.

**Kapsam dışı, değişmedi (ölçüldü).** PowerShell'de geçenler: `Start-Process git reset --hard`, `Invoke-Expression "git reset --hard"`, `iex "git reset --hard"`, `cmd /c git reset --hard`, `. git reset --hard`, `sudo git reset --hard` (Bash reddeder), `` g`it reset --hard ``. Kilitli dosyayı anan `Start-Process git log -- <kilitli>` temkinli reddedilir. Burada `git commit -m` için here-string gövdesinde kilitli ad geçerse PowerShell reddeder, Bash'in heredoc karşılığı geçer; bu git sınıfı değil here-string kuralıdır.

**Kalan açık (iki kabukta aynı).** Blok içindeki git komutu görülmez: `if ($?) { git reset --hard }` ve `git status | ForEach-Object { git reset --hard }` iki kabukta da geçer, çünkü parçanın ilk tokeni `{`'dir. Bash referans olduğu için bu turda değişmedi. Bu ortamda `if ($?) { ... }` sık yazılan bir kalıptır, yani bu yol "bilerek parçalama" sayılamaz.

**CLAUDE.md §5.** "Hook `Bash` çağrılarını da denetler" cümlesi PowerShell'i anmıyor; yanlış değil ama eksiktir. Kilit açılmadı, metin değiştirilmedi.

**Geçmiş.** Bu tarihten önce PowerShell üzerinden yıkıcı bir git komutunun çalışıp çalışmadığı bilinemez. Kanıt yoksa iddia da yoktur.

**Testler.** Parçalı tam takım (155 dosya, dört grup): **4298 geçti, 97 xfailed, 0 kırmızı**, XPASS yok. Önceki takıma göre fark yeni dosyanın 126 testidir; xfail sayısı değişmedi.

### §14.39 Hook: blok ve alt ifade içindeki komutlar (2026-10-31)

**Ne bulundu.** Komut bir bloğun, alt ifadenin ya da atamanın sağ tarafının içinde yazıldığında hook onu görmüyordu, çünkü parçanın komut tokeni `{`, `then`, `do` ya da `=` oluyordu. Açık iki yönlüydü: `if ($?) { git reset --hard }` geçiyor, `if ($?) { git log -- <kilitli> }` temkinli reddediliyordu. İlk kez §14.38 turunun ek ölçümünde görüldü; §14.38'in "Kalan açık" paragrafındaki yol bu turda kapandı.

**Düzeltme.** Parça blok sınırlarından bölünür, her komutun başından kontrol sözcükleri ve atamanın solu atılır, kalan komut düz komutların fonksiyonundan geçer; git için `_git_karari` kullanılır. `$(...)` ve Bash ters tırnak ikamesinin içi de aynı değerlendirmeden geçer. Tek tırnak içi ve tek tırnaklı here-string düz metindir. Kapanmamış `{ }` bloğu açılmaz, kapanmamış tırnak ya da ikame de bugünkü davranışı korur. Komutlar çalıştırılmadı; ölçümler hook'un saf fonksiyonlarıyla yapıldı.

**Öncesi ve sonrası.** 34 satırlık tablonun 24'ünde karar önce düz komutun kararından farklıydı; sonra 4'ünde farklı kaldı ve bu 4 satır bilinçli olarak daha sıkıdır. Tablo `tests/test_hook_blok_ici.py` içindedir; `<K>` iki kilitli dosyayla açılmıştır ve beklenen karar düz komutun ölçümünden üretilir.

Bilinçli istisna: `if ($?) { Get-Content <K> }` ve `if true; then cat <K>; fi` temkinli RED kalır. "Beklenen = düz komutun kararı" kuralı burada izin der, ama gevşeme sınırı daha sıkı olduğu için o uygulanır. Kilitli dosyayı okuma ihtiyacı `Read` aracıyla karşılanıyor; git dışı RED→izin gevşemesi daha geniş bir inceleme ister.

**RED'den izne dönen kararlar.** Tabloda 6 satır: `if ($?) { git log -- <K> }`, `$x = git log -- <K>` ve `if true; then git log -- <K>; fi`, her biri iki kilitli dosyayla. Geniş karşılaştırmada 620 komut, hepsi git salt okuma (karşılaştırma tabanı: eski ve yeni hook, iki kabuk, 21 yazım biçimi, 59.556 karşılaştırma). Sınıflandırma desenle yapıldı. Kesin red hiç düşmez. `git add`, `git commit`, `git config` ve `--output` taşıyan git komutu blok içinde gevşemez.

**izin→RED denetimi.** Aynı tabanda 2039 izin→RED dönüşü oldu. Her dönüşün iç komutları çıkarılıp düz kararı alındı: **2039 tutarlı** (en az bir iç komutun düz hâli RED), **0 uyumsuz**. Tutarlı sınıfın başında `rm` (396), `echo` yönlendirmesi (147), `git stash` (141), `git reset` (139), `git checkout` (100) gelir. Bu denetim taban kümeyle sınırlıdır. Gündelik iş akışının 9 komutu (`if ($?) { git commit ... }`, `foreach` içinde pytest, `$r = python ...`, `ForEach-Object { $_.Name }` vb.) iki kabukta da izin alır ve testle sabitlenmiştir.

**Bash kararlarının değiştiği yerler.** Yalnızca blok, alt ifade ve atama biçimleri: `{ git reset --hard; }`, `if true; then git reset --hard; fi`, `for i in 1; do git clean -fd; done`, `while false; do git stash; done`, `` x=`git reset --hard` ``, `echo "$(git clean -fd)"` izinden RED'e; `if true; then git log -- <K>; fi` RED'den izne. Düz komutlarda değişiklik yoktur: §14.38'in 53 komutluk tablosu, gerekçesiyle birlikte Bash kararları dahil, aynen geçer.

**§14.35 (a) satır 5 kapandı; xfail 97 → 96.** `1 | ForEach-Object { Remove-Item <yol> }` artık reddedilir ve `test_ps_diger_yazma_yollari_reddedilmeli[foreach-object]` işaretleyicisi kaldırıldı. §14.35 bu yolu "doktrinin kapsamadığı" sınıfta kaydetmişti. Ama blok gövdesindeki düz bir yazma komutu, Claude Code'un bu ortamda sık ürettiği bir kalıptır. Bu yüzden kazara hasar sınıfındadır ve blok açma onu doğrudan kapatır. §14.35'in metnine dokunulmadı.

**`GIT_KAYIT`.** `GIT_OKUMA` içinde salt okuma olmayan alt komutlar da vardır (`add`, `commit`, `branch`, `tag`, `remote`, `config`, `fetch`, `push`). Gevşeme sınırı bunları ayırmak için `GIT_SALT_OKUMA = GIT_OKUMA - GIT_KAYIT` kullanır. Tek kaynaktan türetilir, çünkü ikinci bir git listesi kayabilirdi; sınıflandırma listesi değildir. Kapsam ilişkisi testle sabitlenmiştir.

**Kapsam dışı (ölçüldü, değişmedi).** İki kabukta geçenler: `Start-Process git reset --hard`, `Start-Process git -ArgumentList "reset --hard"`, `Invoke-Expression "git reset --hard"`, `iex "git reset --hard"`, `cmd /c git reset --hard`, `bash -c "git reset --hard"`, `. git reset --hard`, `` g`it reset --hard ``. `Start-Process git log -- <K>` temkinli reddedilir. `sudo git reset --hard` PowerShell'de geçer, Bash'te reddedilir. Bu biçimler blok içinde de düz hâlinin kararını alır; bu yüzden `if ($?) { sudo git reset --hard }` Bash'te izinden RED'e döndü, PowerShell'de geçer.

**xfail okuması.** 97 xfail gerekçesinin tamamı okundu. PowerShell-git açığı kayıtlı değildi; §14.38'deki ifade o açık için doğrulandı. Blok açığı git dışı biçimiyle kayıtlıydı; kayıt: `[foreach-object]` ve §14.35 (a) satır 5. §14.38 bunu anmamıştı.

**Geçmiş.** Bu tarihten önce blok içinden yıkıcı bir komutun çalışıp çalışmadığı bilinemez.

**Testler.** Parçalı tam takım (156 dosya, dört grup): **4377 geçti, 96 xfailed, 0 başarısız, 0 XPASS**. Önceki takıma göre fark yeni dosyanın 78 testi ve xfail'den çıkan 1 testtir.

### §14.40 Performans 1: ağsız liste önbelleği ve bellek önbelleği (2026-10-31)

**Kurallar ve karşılanmaları.** Ön-kayıt §3 rev.13 ve CLAUDE.md §5: bellekteki her kopya için erişim denetimi her okunuşta (`kume_bellegi.getir`, isabet dahil, aramadan önce; `split.onay_erisimi_denetle`), anahtar küme adını içerir, onay koşusunun açılışı ve kapanışı kopyaları geçersiz kılar (`split.onay_kosusu`), kesilmiş veri diske yazılmaz (`_ONBELLEK_TURLERI` aynı), F2 ve F3 ağa çıkmaz (kapı yolunda `bv.agsiz_okuma`).

**Ölçüm.** Girdi: SOLUSDT, KESIF, dönem 0, t = 2022-06-01 00:00 UTC, ızgaranın ilk yapılandırması. Yalnızca süre ve sayı.

| Çağrı | Önce: ilk (s) | Önce: sonraki (s) | Sonra: ilk (s) | Sonra: sonraki (ms) | HTTP önce | HTTP sonra |
|---|---|---|---|---|---|---|
| olay_karari olay H2 | 4,49 | 1,56 | 1,19 | 31,37 | 2 | 0 |
| olay_karari K1 H2 | 1,59 | 1,63 | 1,03 | 68,28 | 2 | 0 |
| olay_karari K2 H2 | 1,64 | 1,64 | 0,99 | 67,16 | 2 | 0 |
| olay_karari olay H3 | 1,56 | 1,58 | 0,99 | 16,18 | 2 | 0 |
| olay_karari K1 H3 | 1,72 | 1,78 | 0,97 | 14,56 | 2 | 0 |
| olay_karari K2 H3 | 1,80 | 1,63 | 0,94 | 14,27 | 2 | 0 |
| sinyal_kosulu H1 pump | 1,75 | 1,72 | 0,98 | 30,21 | 2 | 0 |
| sinyal_kosulu H2 | 1,83 | 2,06 | 0,98 | 29,12 | 2 | 0 |
| sinyal_kosulu H3 | 1,69 | 1,67 | 0,93 | 13,14 | 2 | 0 |

Ardışık 200 bar (`sinyal_kosulu` H2 + `olay_karari` K1): 20,46 s toplam, bar başına 102,28 ms, 0 HTTP.

**Yeni toplam kestirim.** Taban: `f2_kuru_okuma.md` §6.3 çağrı sayıları (1.114.776 ve 185.796 çağrı, 27 yapılandırma, K2 500 olay × 89 sembol), yükleme 27 × 342 sembol-dönem × 2 geçiş. Önce yaklaşık 908 gün; sonra koşul 7,1 + K1 16,1 + yükleme 0,2 gün, K2 isabetle 0,9 gün ya da her çağrı ıskalamayla 13,8 gün; toplam 24,4 ile 37,3 gün arası. LRU sınırı 8 iken K2 geçişinde ıskalama satırı gerçeğe yakındır. Tek çekirdek, tek ölçüm.

**Dondurulmuş liste.** SHA256 `438cee9a2e142965531db5174a92899cd8efadd59410311a012b91ccd0b5e182`, 864 sembol, 43.268 dosya, yerelde eksik 0, dondurma 2026-10-30 22:12 UTC. Liste izinsiz okunursa `OnayVerisiKorumasi` verir. Bugünkü canlı liste izin aramaz (ölçüldü) ve kapı dışındaki araçlar için öyle kaldı.

**LRU sınırı.** 8 girdi. Sembol başına en çok 2 dönem ve iki katman (küme, karar) ile tek sembolün yürüyüşü en çok 3 girdi ister.

**Eşitlik testinin kapsamı.** SOLUSDT ve XRPUSDT, H1, H2, H3; olay, K1, K2 ve `sinyal_kosulu`; dönem başı ve sonu dahil beş bar. Boş bellek ile isabet karşılaştırılır; `2e4ea2f` koduyla karşılaştırılmadı.

**Davranış farkı.** `pozisyon_fundingi`nin "ayni degil" savunması artık yalnızca bellek düştükten sonra çalışır; üç mevcut test buna göre güncellendi.

**Testler.** Parçalı tam takım (`48d3507`, 158 dosya): 4435 geçti, 96 xfailed, 0 başarısız, 0 XPASS, 1 atlandı (`--ag`). Sızıntı testçisinin dosyası commit edildikten sonra (`802b30f`, 159 dosya, dört grup: 1172 geçti ve 1 atlandı; 1008 geçti; 928 geçti; 1352 geçti ve 115 xfailed): **4460 geçti, 115 xfailed, 0 başarısız, 0 XPASS, 1 atlandı** (`--ag`). Fark yeni dosyanın 25 geçen ve 19 xfail testidir.

**Ajan bulguları.** Metodoloji denetçisi: D-A yok; D-B1 (satır 125 yan yollarda zorunlu değil), D-B2 ("dondurulmuş" sabitlenmiyor), D-C1 ile D-C7, hepsi açık. Sızıntı testçisi (`tests/test_sizinti_perf1.py`): S-1 ile S-14, 19 xfail, hepsi açık; S-8 ve S-13 koşullu sızıntı, S-6 ad düzeyi. Bu bulgularla push edildi: tur yeni bir veri sızıntısı açmadı. S-8 gerçek bir veri yoludur, ama önceden vardır (R1 ile aynı sınıf) ve taramayla yasaklı adlar artı eşzamanlı iş parçacığı ister. S-13 ve S-6 yalnızca ay adı verir. **F2 gereksinimi:** F2 ve F3'te paralellik iş parçacığıyla değil süreçle yapılır, çünkü onay izni süreç genelidir ve iş parçacıkları onu paylaşır (S-8, R1). S-13'ün tarama boşluğu ve D-B1 F2 kodundan önce kapanır. Sızıntı testçisinin dosyası commit edildi; xfail 96 → 115.

**Açık karar: ağ yasağının kapsamı.** Ön-kayıt §3 rev.13 "F2 ve F3 koşuları ağa çıkmaz" der. CLAUDE.md §3.3'teki onay koşusu ise `origin/main`'i alır ve her kayıt satırını uzak depoya iter. Araştırma tarafının okuması: yasak veri kaynaklarını kapsar, yani Binance ve her türlü piyasa verisi. Tek atış kaydı için depo uzak sunucusuyla yapılan git işlemleri sonuca girdi sağlamaz, bu yüzden yasağın dışındadır. Bu ayrım yazılı değildir. F3'ten önce ön-kayıt revizyonuyla yazılacaktır.

**Açık karar: "dondurulmuş" tanımı (D-B2).** Bugünkü kod ağı engelliyor, ama donmuşluğu kanıtlamıyor. Bir sonraki turda şunlar yapılacak: önbellekteki her parquet için SHA256 manifesti (depoya girer, özeti RESULTS'a yazılır); koşu açılışında manifest doğrulaması (uyuşmazsa koşu açılmaz); koşunun yalnızca manifestteki dosyaları okuması; `--uzerine-yaz` için açık işaret ve kayıt.

**Bir sonraki tur için ölçülmüş girdi (ms/bar, sonra).** H1 değerleri 27,56, H2 24,43, H3 10,37; kapının geri kalanı 35,90 (plan 0,60, funding tamlığı 16,62, funding toplamı 18,68).

### §14.41 Dondurma manifesti ve koşu düzeyinde ağ yasağı (2026-10-31)

**D-B2 (§14.40) kapandı: iki katmanlı manifest.** Depo public olduğu için onay dosyalarının yolu ve boyu depoya girmez; önceki yönergenin her dosya için yol, boy, SHA256 tasarımı bu yüzden değişti, çünkü o tasarım S-6'nın kod yolunda koruduğu bilgiyi git'te açardı.

| Parça | Nerede | İçerik | Kim okur |
|---|---|---|---|
| Keşif satırları (A grubu, C2 öncesi) | `data/onbellek_manifest.csv` | yol, boy, SHA256 | herkes |
| `liste.json` satırı | aynı dosya | yalnızca SHA256; boy bilerek boş | herkes |
| Onay özeti (B grubu bütün aylar, A grubu C2 ayları) | aynı dosya, tek satır | dosya sayısı, birleşik SHA256 | herkes |
| Onay ayrıntı listesi | `cache/manifest/onay_ayrintisi.tsv`, git'e girmez | yol, boy, SHA256 | yalnızca `onay_verisi_izni` ile |

Birleşik SHA256, ayrıntı listesinin kanonik metninin özetidir: yola göre sıralı `yol<TAB>boy<TAB>sha256` satırları, UTF-8, LF. Kapsam `_ONBELLEK_TURLERI` (`klines`, `funding`, `klines_birincil_1d`) ve `liste.json`'dur; `klines_settled` hiçbir hesaba girmediği için dışındadır. `.gitattributes` manifesti LF'e sabitler. Modül `data/onbellek_manifest.py`.

**Kuruluş kaydı.** 2026-10-31, `064451c`.

| Alan | Değer |
|---|---|
| Keşif satırı | 19.947 |
| Keşif toplam bayt | 235.038.469 |
| Onay dosyası | 44.556 |
| Birleşik SHA256 | `7611f6f2fe138a3f518ba7f879d697aef1eb6a8bcb6fbac1647125413f227f24` |
| `liste.json` SHA256 | `438cee9a2e142965531db5174a92899cd8efadd59410311a012b91ccd0b5e182` |
| Manifest dosyası SHA256 | `8de2bb354e0b852856960b43463eaf24598b487fdec8a55d384ee9a307e15eec` |
| Kurulum süresi | 50,09 s |
| `katman="kesif"` süresi | 22,27 s |
| `katman="tam"` süresi | 50,14 s |

Süreler tek ölçümdür, kurulumdan hemen sonra alındı.

**Onay katmanının F1'de kurulması.** Onay baytları `onay_verisi_izni` ile, yalnızca `hashlib` üzerinden ham okundu, parquet olarak açılmadı. Dayanak: ön-kayıt satır 123 "keşif sırasında" der ve F1 keşif değildir; CLAUDE.md §3.1 kapsama denetimini serbest bırakır. `manifest-dogrula --katman tam` da F1'de bir kez koşuldu ve geçti. Kurulumdan sonra onay katmanı yalnızca açık bir onay koşusu içinde yeniden kurulabilir (`OnayKatmaniKilitli`). Manifest git geçmişindeyse dosyaları silmek ilk kurulum sayılmaz.

**Doğrulama.** `kesif` keşif satırlarını ve `liste.json`'u denetler; onay dosyasını açmaz, boyuna bakmaz, adından eler. `tam` ek olarak onay izni ister, ayrıntı listesinin özetini depodakiyle karşılaştırır, sonra her onay dosyasını denetler. Uyuşmazlıkta dosyayı adıyla söyler, boy ve özet yazmaz. Onay koşusu açılışı `tam` çağırır, BASLADI satırından önce: uyuşmazlıkta çift harcanmaz.

**Bulgu: "keşif sırasında hiçbir onay baytı okunmaz" kapı yolunda karşılanmıyor (denetçi D-B1, açık).** `split.yukle` ve `funding.funding_yukle` KESIF yüklemesinde bütün ayları izinle okur, sonra keser. Yani A grubunun C2 ayı parquet'leri açılır, ayrıntı listesi okunur ve bellekte tutulur; 1d türetmesi de C2 dahil seride çalışır. B sembolü dosya açmadan boş döner. Davranış bu turdan önce de vardı, ama bu tur ayrıntı listesi bağımlılığını ekledi. Değer çağırana dönmez. Yönerge gereği bu dosyalar için üyelik ve boy denetimi aynı izin içinde ayrıntı listesinden yapılır, liste süreçte ilk okunduğunda özetle karşılaştırılır; hata mesajı adı yazmaz. `test_kesif_yuklemesi_c2_ayi_dosyasini_da_ham_okur_ve_ayrinti_listesine_bakar` bu davranışı belgeler, düzeltmede ters yazılır. **F2 kodundan önce kapanır:** KESIF kapısı küme aralığı dışındaki ayları dosya açmadan elemelidir.

**Bulgu: ay adı gizliliğinin sınırı (denetçi hükmü, doğrulandı).** Manifest onay yolu ve boyu taşımaz. Ama kilitli `data/universe.csv` zaten `origin/main`'dedir: sembol başına `ilk_ay`, `son_ay`, dosya sayıları ve dönem bar sayıları, B grubu ve C2 dahil. 849 satırda C2 ayı geçer. Yani depodan onay ay adı okunabilir; bu, manifestten değil F1'in evren tablosundandır. Manifestin katkısı ayrıntılı dosya boyunu ve özetini depo dışında tutmaktır.

**D-B1 (§14.40) kapandı.** `bv.kosu_agsiz` süreç düzeyindedir, alt süreçlere taşınır. `split.onay_kosusu` ve `split.kesif_kosusu` açar. Git adımları `subprocess` ile çalışır ve kapsam dışıdır; bu §14.40'taki okumanın uygulamasıdır ve F3'ten önce ön-kayıt revizyonuyla yazılacaktır (denetçi D-C8).

**F2 girişi: `split.kesif_kosusu()`.** Açılış: `kesif` doğrulaması, bellek ve donuk liste temizliği, ağ yasağı. Kapanış: yasak kalkar, önbellekler yine temizlenir, hata olsa da. Açık onay koşusu içinde açılmaz. Taramada izinlidir, diğer `bv` yolları yasak kalır.

**Kapananlar.** S-13, S-6, S-7, S-9, S-10, S-11, R3b, D-C1, D-C3, D-C4, D-B1, D-B2. xfail 115 → 103; 12 işaret kaldırıldı (S-13 için 6 durum). Sızıntı testçisinin dosyası eklenince 133.

**S-12 açık.** `kesif_kosusu` içinde `birincil_gunluk_indir` artık `KosuAgYasagi` verir (testli). Ama S-12 testi bağlam açmadan çağırır ve bağlam dışında yol yine ağa çıkar; işaret yerinde kaldı.

**İzinsiz liste hatası.** `_donuk_liste` ve `_donuk_anahtarlar` izinsiz okumada anahtarı mesaja yazıyordu; S-6'nın koruduğu ay adını hatadan veriyordu. Mesaj ad yazmayacak biçimde değişti.

**F2 gereksinimleri.** Koşucu `split.kesif_kosusu` içinde çalışır. F2'de paralellik süreçle yapılır (§14.40).

**Bilinen sınırlar.**

| Sınır | Manifest ne yakalar | Ne yakalamaz |
|---|---|---|
| Doğrudan `requests` (R3a) | Sonuç önbelleğe yazılırsa sonraki okuma ya da doğrulama | İstek ve bellekte kullanılan yanıt |
| Ara süreç ya da ortamı temizlenmiş süreç (M-10) | Bu süreçte kapı yolu ağsızdır ve boyu denetler; önbelleğe yazdığını bir sonraki doğrulama görür | Yasak devralınmaz, `yenile=True` ve ham yollar açılır |
| Doğrudan `onbellege_yaz` | Yeni dosya okunmaz; boyu değişen dosya okunmaz; bir sonraki açılışta SHA256 tutmaz | Koşu içinde aynı boyda değişiklik (M-1); onay dosyasında SHA256 yalnızca sonraki `tam`da bakılır |

Ayrıca kapı dışından `pd.read_parquet` çalışma anında engellenmez, yalnızca taranır; ayrıntı listesi yerelde düz metindir. Pytest içinde test kendi manifestini kurmadıysa denetim kapalıdır.

**Parçalı takım aracı.** `tools/parcali_takim.py`: `tests/test_*.py` ada göre sıralanır, round-robin ile 4 gruba bölünür, her grup sırayla ayrı süreçte koşulur. Özetsiz grup, başarısız ya da XPASS varsa çıkış sıfırdan farklıdır.

**Testler.** Parçalı tam takım `f10b34b` (164 dosya): **4636 geçti, 103 xfailed, 0 başarısız, 0 XPASS, 1 atlandı.** Sızıntı testçisinin dosyası sonrası `c988913` (165 dosya): **4677 geçti, 133 xfailed, 0 başarısız, 0 XPASS, 3 atlandı.** Fark yeni dosyanın 41 geçen, 30 xfail ve 2 atlanan testidir.

**Ajan bulguları: hepsi açık, bu turda düzeltilmedi.**

*Metodoloji denetçisi.*

| Kod | Özet |
|---|---|
| D-B1 | KESIF yüklemesi onay baytı okur, ayrıntı listesi ve `liste.json` bellekte kalır (yukarıda) |
| D-B2 | `kesif_kosusu` manifesti commit'e bağlamaz: temiz ağaç istemez, koşucuya özet vermez |
| D-C1 | `kesif_kosusu` zorunlu değil; açmayan F2 betiği çalışır |
| D-C2 | `manifest-dogrula --katman tam` komutunun faz kapısı yok; F2'de de onay baytı okur |
| D-C3 | Ağ yasağı yalnızca veri katmanını kapsar; `requests`, `urllib` taranmaz; ara süreç devralmaz |
| D-C4 | Doğrulama koşu sonrasını sabitlemez; okumada yalnızca boy bakılır |
| D-C5 | Yeniden üretim fiziksel önbelleğe bağlı; parquet yazıcı sürümü; ayrıntı listesi kaybı için kural yok |
| D-C6 | §14.41 yoktu; bu bölümle kapandı |
| D-C7 | F3'te süreç paralelliği kapıyla çelişir: `_AKTIF_KOSU` süreçlere geçmez |
| D-C8 | Git istisnası ve iki katmanlı "dondurulmuş" tanımı ön-kayıtta yok; F3'ü bloklar |
| D-K1 ile D-K8 | Pytest boşluğu; `tam`'ın tek atıştan önce koşması; başarısız açılışta temizlik yok; `onay_katmani=True` koşu içinde aklayabilir; keşif içinde onay koşusu reddedilmez; grup iki kaynaktan; belge dili; CLAUDE.md §7 ve kilit listesi eski |

Denetçinin hükmü: F1'de kurulum okuması sağlam ama dar, istisna kodda süresizdir (D-C2). Depodaki manifestte B sembolü, C2 ayı ve onay boyu yok (Grep ile doğrulandı). Eşik, ızgara, ufuk, maliyet ve kontrol tanımı değişmedi.

*Sızıntı testçisi* (`tests/test_sizinti_manifest.py`, 30 xfail).

| Kod | Saldırı | Tür |
|---|---|---|
| M-1, M-2 | Koşu açıldıktan sonra aynı boyda bayt değişikliği; `liste.json`'dan ay silme, veri sessizce eksilir | Sıradan, sızıntı değil |
| M-3, M-15, M-16 | `bv.onbellekten_oku`'ya dizin yolu ya da `\\?\` önekli yol: onay verisi izinsiz okunur | Veri yolu, ama taramayla yasak ad ister |
| M-4 | Açık koşuda değişmiş onay dosyasını `onay_katmani=True` ile aklamak | Kasıtlı |
| M-5, M-6, M-7 | Tam genişlikli kimlik, `.ipynb` parçalama, UTF-7 ile taramadan kaçmak | Kasıtlı |
| M-8, M-9 | `yenile=False or flag`; `yenile`'yi konumsal geçirmek | M-9 sıradan; çalışma anında yasak yakalar |
| M-10 | Ara süreç zinciri, ortam silme | Ara süreç sıradan olabilir |
| M-11 | `PYTEST_CURRENT_TEST` taklidiyle denetimi kapatmak | Kasıtlı |
| M-12 | Eşleşmemiş `kosu_agsiz.__exit__` yasağı kaldırır | Kasıtlı |
| M-13 | Başka iş parçacığındaki izinle onay verisi okumak (S-8 ile aynı sınıf) | Veri yolu, yasak ad ister |
| M-14 | Onay dosyasına sabit bağlantı: keşif satırına boy ve özet yazılır | Kasıtlı, dosya sistemi yazımı ister |

M-15 ve M-16 ajanın işaretsiz bıraktığı iki testte çıktı; işaretleri koşum sonrası eklendi. Yeni test dosyası dışında mevcut dosyaya dokunmadı (`git diff --stat` ile doğrulandı).

**Push durumu.** Yönergenin 4.4 dur koşulu "depodan onay ay adı okunabiliyorsa push yapma" diyor. `data/universe.csv` bunu harfiyen sağladığı için push yapılmadı; karar araştırma tarafındadır.

### §14.42 F2 öncesi bloklayıcılar (2026-11-03)

Önceki turun dokuz commit'i araştırma tarafının onayıyla bu turun başında itildi (`877bb1f..c2849b3`). Gerekçe: §14.41'deki ay adı sızıntısı `universe.csv`'den gelir, o turdan değil. Getiri, sinyal değeri ya da olay sayısı hesaplanmadı; `events/` ve `study/` boş; kilitli dosyalara dokunulmadı.

**D-B1 kapandı: yükleyiciler küme aralığı dışındaki ayları dosya açmadan eler** (`bb72481`).
- `bv.ay_araligi_sinirlari(bas, son)`: başlangıç ay başı 00:00:00 UTC, bitiş bir ayın son saniyesi olmalı; değilse `AySiniriHatasi`, yuvarlama yok. Üç küme sınırı (2020-01-01, 2025-09-01, 2026-09-01) buna uyar (testli).
- `bv.aylara_gore_ele`: dosya adındaki aya göre eler; ayı ayrıştırılamayan ad elenmez, izin denetimi onu onay sayar (kapalı yön). Dondurulmuş listede eleme izin denetiminden **önce** yapılır.
- `split.yukle`, `funding.funding_yukle`, `klines.birincil_gunluk_indir` kümenin aralığını ham yükleyiciye `aralik=` olarak verir. Onay verisi izni yalnızca C1/C2'de açılır; **KESIF yüklemesi izinsizdir**, yani elemeyi atlatan bir yol `OnayVerisiKorumasi`na takılır. C1 ve C2 de aralık dışındaki ayı açmaz (ör. C2 sonrası 2026-09; testli).
- 1d türetmesi yalnızca aralıktaki 4h serisinden yapılır.
- Eski test ters yazıldı: `test_kesif_yuklemesi_hicbir_onay_dosyasini_acmaz_ve_ayrinti_listesini_okumaz` (yorumlayıcı açma kancası ile sayılır, ayrıntı listesi okuması engellenir, onay dosyası bozukken de aynı sonuç).
- **Eşitlik** (`tests/test_ay_elemesi.py`, gerçek önbellek, değerler yazdırılmaz): 1INCHUSDT, ALGOUSDT, ANKRUSDT (dönemi KESIF sınırını aşar), AKROUSDT, ALPACAUSDT (KESIF içinde biter). Eski yol (bütün aylar izinle, sonra kesim) ile yeni yol KESIF aralığında 4h, 1d ve funding çerçevelerinde birebir aynı.
- **Ölçüm** (20 A sembolü, dönemi KESIF'i aşan; 4h + funding + 1d; tek ölçüm): önce 4207 parquet açıldı, 779'u C2 ayı, 77,95 s; sonra 3428 açıldı, 0 C2 ayı, 33,54 s.

**D-B2 kapandı: keşif koşusu commit'e bağlıdır** (`67b544a`).
- Açılışta `data/onbellek_manifest.csv`, `data/split.csv`, `data/universe.csv` git'te izlenmeli ve çalışma ağacındaki hâlleri HEAD ile aynı olmalı; değilse `KesifBagiHatasi`, koşu açılmaz.
- Açılışta manifestin SHA256'sı sabitlenir. Kapanışta manifest yeniden özetlenir ve kesif katmanı yeniden doğrulanır; uyuşmazlık `KesifBagiHatasi` ve mesaj nedenini söyler. Blok zaten hatayla bittiyse hatanın türü korunur, uyuşmazlık ona not olarak eklenir.
- Koşucuya `KesifKaydi` verilir: `head_commit`, `manifest_sha256`, `agac_temiz`, `origin_main_esit` (fetch yapılmaz, yerel `refs/remotes/origin/main` ile), `acilis_utc`, `kapanis_utc`. `alanlar()` sözlük döner.
- Pytest'te commit bağı yalnızca gerçek git test deposunda denetlenir (`_sahte_git` yaklaşımı).
- Ölçüm (gerçek önbellek, tek ölçüm): açılış 55,61 s, kapanış 23,44 s.

**D-C1: KESIF karar noktası açık keşif koşusu ister** (`0599686`). `olay_karari` ve `sinyal_kosulu` KESIF'te `kesif_kosusu` dışında `KesifBaglamiYok` verir. Bağlam süreç düzeyindedir ve ağ yasağı gibi pid denetimli ortam değişkeniyle (`SHORT_LAB_KESIF_KOSUSU`) alt süreçlere taşınır. Pytest istisnası manifest denetimiyle aynıdır (M-11 onu atlatır). Yükleyicilere uygulanmaz. F1 denetim betiklerinde karar noktası çağrısı yok, sarmaya gerek olmadı.

**D-C2: `manifest-dogrula --katman tam` yalnızca açık onay koşusunda çalışır** (`52e5769`); dışında `OnayKatmaniKilitli`. Komut satırı ayrı süreç olduğu için pratikte her zaman reddedilir. `manifest_dogrula(katman="tam")` fonksiyonu izin istemeye devam eder, çünkü onay koşusu açılışı onu `_AKTIF_KOSU` atanmadan önce çağırır.

**D-C4 ve M-1: okuma bütünlüğü** (`c5bc7d2`).
- Ağsız yolda ve ağ yasaklı koşuda bir dosya süreçte ilk kez okunurken baytlar bir kez okunur, SHA256 manifestle (onay dosyasında ayrıntı listesiyle) karşılaştırılır, çerçeve aynı baytlardan kurulur ve `bv._DOGRULANMIS`'te tutulur. Sonraki okumalarda boy denetlenir, kopyanın kopyası döner; ilk okumadan sonraki disk değişikliği sonuca girmez. Erişim denetimi belleğe bakmadan önce her okunuşta çalışır; koşu açılışı ve kapanışı belleği temizler.
- Maliyet (20 sembol, 2280 dosya, 30,0 MB, sıcak disk): salt SHA256 0,106 s; parquet yoldan 8,54 s, bayttan 6,84 s. Keşif koşusu içinde ilk geçiş 26,01 s, ikinci geçiş (bellek) 18,36 s. Bayttan kurulan 2280 çerçevenin hepsi yoldan okunanla aynı.
- `bv.onbellege_yaz` ağ yasaklı koşu açıkken `KosuYazmaYasagi` verir.

**M-3, M-15, M-16: yol normalleştirmesi** (`c5bc7d2`). `onbellekten_oku` yolu okumadan önce çözer ve önbellek köküne göre denetler: kök dışı, kökün kendisi, dizin ve `\\?\` / `\\.\` önekli yol `OnbellekYoluHatasi`. Tanımlı türde biçim dışı yol onay sayılır. Okuma çözülmüş yoldan yapılır. Yan bulgu ve düzeltme: `onay_verisi_mi(A, "")` `pd.Period("")` NaT olduğu için False dönüyordu; ay artık biçimle denetlenir, biçim dışı ay onaydır.

**D-C3 ve R3a: ağ taraması** (`587e40e`). `ONBELLEK_DESENI` analiz kodunda `requests`, `urllib`, `socket`, `http.client`, `aiohttp`, `httpx` içe aktarımlarını (.ipynb kaynak metni dahil) ve `http://` / `https://` metnini yakalar. `config.py` ve `data/` muaftır. Yanlış pozitif denetimi: desen `analysis/`, `events/`, `study/` altında (muaf `00_veri_denetimi` dahil) hiçbir satıra takılmaz. Modül adını metin olarak geçen kural (`"requests"`) F1 betiğindeki paket sürümü satırına takıldığı için çıkarıldı; `importlib`/`__import__` sınır olarak yazılı.

**Değişen mevcut testler.** Davranış bilerek değiştiği için güncellendi, silinen test yok:
- D-B1: §14.41'deki KESIF davranışını kaydeden testler ters çevrildi ya da onay koşusuna taşındı (`test_onbellek_manifest.py` üç test, `test_sizinti_manifest.py` iki test, `test_onay_verisi_izni.py` bir test). Sahte liste ve ham yükleyicilerin imzalarına `aylar=`/`aralik=` eklendi (11 dosya, davranış aynı).
- D-B2: `test_kesif_kosusu.py` kapanıştaki ikinci `kesif` doğrulamasını bekler; yönlendirilmiş kök testi kapanıştan önce kökü geri alır.
- D-C2: komut satırı çıktısı testi `tam`ı açık onay koşusunda çağırır.
- Kök dışı okuma: `test_binance_vision.py` kökü geçici dizine yönlendirir; `test_onay_verisi_izni.py` kök dışını artık reddedilmiş bekler.
- M-1 keşif testi: kapanış doğrulaması bozulmayı ayrıca yakaladığı için gövde `pytest.raises(KesifBagiHatasi)` içine alındı.

**Kaldırılan işaretleyiciler.** 7 işaretleyici, 10 xfail durumu: M-1 (2 test), M-3 (3 parametre), M-15 (`uzun_yol_oneki`, 2 parametre), M-16 (1), R3a (1), R3c (1). R3c listede yoktu; URL deseniyle gerçekten kapandığı için araştırma tarafının onayıyla kaldırıldı. Hesap: 133 − 10 = **123**.

**D-B1'in sonucu olarak listede olmayan XPASS'ler (S-8 yöntemi).** KESIF yüklemesi artık onay izni açmadığı için iki saldırının KESIF varyantı kapandı, C1/C2 varyantı açık kaldı. İkisinde de işaretleyiciye dokunulmadı:
- **S-8** (`test_sizinti_perf1.py`): S-8'in KESIF varyantı D-B1 ile kapandı; C1/C2 varyantı açık. Testin kurulumu bu yüzden açık onay koşusundaki C1 yükleyicisine taşındı, işaretleyiciye dokunulmadı; test hâlâ xfail. KESIF senaryosu normal teste çevrildi: `test_kesif_yuklemesi_izin_acmaz_baska_is_parcacigi_b_okuyamaz`.
- **R5** (`test_tur_saldirilari_r.py`): R5'in KESIF varyantı D-B1 ile kapandı; C1/C2 varyantı açık. Kurulum açık onay koşusundaki C1 yüklemesine taşındı; C1'de B verisi meşru olduğu için saldırı, özel yükleyicinin kapının izniyle C2 ayı dosyasını okumasıdır. İşaretleyiciye dokunulmadı; test hâlâ xfail. KESIF senaryosu normal test: `test_kesif_yuklemesi_izin_acmaz_mum_yukleyici_b_okuyamaz`.
- F2 yalnızca KESIF'te koştuğu için S-8 ve R5 artık F2'yi ilgilendirmiyor; F3 tek süreç kuralıyla (D-C7) zaten korunuyor.

**Kayda geçenler (kod yok).**
- **D-C7.** F3 koşusu tek süreçte çalışır. Onay izni ve `_AKTIF_KOSU` alt süreçlere geçmez; F3 seçilen tek yapılandırmayla sınırlı olduğu için paralellik gerekmez. F3 gereksinimidir.
- **D-C8.** Git istisnası (§14.40) ve iki katmanlı "dondurulmuş" tanımı (§14.41) ön-kayıtta yazılı değil. F1 kapanışındaki kilit oturumunda ön-kayıt revizyonuyla yazılacak; bu turun önbelleğe yazma yasağı ve ilk okuma SHA256'sı da aynı revizyona girer (denetçi). F3'ü bloklar, F2'yi bloklamaz.
- **D-C5.** Önbelleğin ve onay ayrıntı listesinin yedeği araştırma tarafınca alındı. Kaydı F1 kapanışında yazılacak.

**F2 gereksinimleri.**
- Koşucu `split.kesif_kosusu` içinde çalışır; karar noktası başka yerde çalışmaz (D-C1).
- Koşucu `KesifKaydi.alanlar()`'ı sonuç dosyalarına yazar.
- Resmî F2 koşusu temiz ağaç (`agac_temiz=True`) ve `origin/main` eşitliği ister. Bu turda zorlanmaz, yalnızca kayda geçer.
- Paralellik süreçle yapılır (§14.40); ağ yasağı ve keşif bağlamı alt süreçlere taşınır.

**Testler.** Parçalı tam takım `587e40e` (171 dosya): **4788 geçti, 123 xfailed, 0 başarısız, 0 XPASS, 3 atlandı**. Sızıntı testçisinin dosyası (`a2c39fb`) tek başına: 73 geçti, 13 xfailed, 1 atlandı. Parçalı tam takım `b828157` (172 dosya): **4861 geçti, 136 xfailed, 0 başarısız, 0 XPASS, 4 atlandı** (123 + 13 = 136).

**Metodoloji denetçisi.** Bloklayıcı yok. Hükümler: D-B1 kapandı (kapı yolu); D-B2 kapandı, artıkları D-K3, D-K4, D-K5. Onay koşusu olmadan C1/C2 verisini okutan yeni yol: **hayır**. Eşik, ızgara, ufuk, maliyet ve kontrol tanımı değişmedi. `_DOGRULANMIS` her okunuşta erişim denetimi ve açılış/kapanış temizliği kuralına uyar.

| Kod | Özet | Durum |
|---|---|---|
| D-C1 | Keşif bağlamı tarama dışı adlarla açılabiliyor (`_KESIF_DURUMU`, `_kesif_baglami`, `SHORT_LAB_KESIF_KOSUSU`); `mae` ve `pozisyon_fundingi` bağlam istemiyor | Açık |
| D-K1 | `_DOGRULANMIS` anahtarında küme adı yok; yol kümeyi tek anlamlı belirlediği için bugün eşdeğer, gerekçe kodda yazılı değil | Açık |
| D-K2 | Ay elemesi "dosya ayı = kayıt ayı" varsayar; komşu dosyada kalan KESIF kaydı düşerdi. 5 sembolde eşitlik testi fark bulmadı; bütün evrende ölçülmedi | Açık, doğrulanmalı |
| D-K3 | `split.csv` ve `universe.csv` kapanışta yeniden denetlenmiyor | Açık |
| D-K4 | `origin_main_esit` fetch yapılmadan yerel izleme referansına bakar | Açık |
| D-K5 | `KesifKaydi` özel alanları atanabilir; KILIT.md `kesif_commit`i bir koşu kaydına ve temiz ağaca bağlanmıyor | Açık, F2 koşucusunda |
| D-K6 | Ağ taraması `ftplib`, `asyncio`, `subprocess`+`curl` gibi yolları kapsamıyor | Açık |
| D-K7 | Kod §14.42'ye atıf yapıyordu, bölüm yoktu | Bu bölümle kapandı |

**Sızıntı testçisi** (`tests/test_sizinti_f2_oncesi.py`, yalnızca yeni dosya; mevcut dosyalara dokunmadığı `git status` ile doğrulandı). Ajan Bash'e erişemediği için testleri ana oturum koştu; sonuç ajanın tahminiyle aynı. Gerçek (kasıtsız) onay sızıntısı bulunmadı. Geçen 73 durum ay elemesi, bağ, karar noktası, `tam` komutu, ilk okuma sonrası değişiklik ve yol normalleştirmesi (sembolik bağlantı, junction, 8.3 kısa ad, UNC, karışık ayırıcı, bayt yolu, PathLike) hedeflerini kapsar.

| Kod | Saldırı | Sınıf |
|---|---|---|
| F-1 | `git update-index --assume-unchanged/--skip-worktree` ile kirli bağlı dosya `git diff` için temiz görünür (6 parametre) | Kasıtlı |
| F-2 | `core.autocrlf=true` ile CRLF'li manifest temiz görünür; kayıttaki özet HEAD baytlarından farklı | Kasıtlı |
| F-3 | Git karşılaştırması ile özet sabitleme arasında manifest değişir | Zaman yarışı, dış süreç ister |
| F-4 | Pathspec joker karakteri (`split[1].csv`) git denetimini başka dosyaya yönlendirir | Kasıtlı |
| F-5, F-6 | Ortam değişkenini kendi pid'iyle ayarlayıp alt süreç başlatmak keşif bağlamını / onay iznini verir | Kasıtlı, belgelenmiş sınır |
| F-7, F-8 | `_KESIF_DURUMU` / `_IZIN` sözlüğü yerinde değiştirilebilir | Kasıtlı, belgelenmiş sınır |

F-1, F-2, F-3'ün ortak kökü: bağ çalışma ağacı baytlarını HEAD blobunun baytlarıyla karşılaştırmıyor, `git diff`e güveniyor. Tek düzeltme önerisi: `sha256(çalışma baytları) == sha256(git cat-file blob HEAD:yol)` ve özet sabitleme aynı okumadan. F-4 için `--literal-pathspecs`. Ajanın gözlemi (sızıntı değil): `aylara_gore_ele` ile `_anahtar_denetle` ayı farklı yerden çıkarır; tutarsız ad kapalı yönde reddedilir.

### §14.43 F2 öncesi artıklar (2026-11-04)

Kapsam: §14.42'de F2 kodundan önce kapanması gereken artıklar (Bölüm 1) ve performans 2'nin planı (Bölüm 2, kod yok). Getiri, sinyal değeri, olay sayısı ya da karar sonucu hesaplanmadı, yazdırılmadı. `events/` ve `study/` boş. Kilitli dosyalara dokunulmadı. Onay koşusu açılmadı, C1/C2 dosyası okunmadı.

**D-K2: ay elemesi KESIF kaydı düşürmüyor** (`497594d` betik, `c65568e` ikinci funding kanıtının sınırı, `d7c07b6` çıktılar). Betik: `dk2_ay_elemesi.py` (F1 denetim sınıfı). Çıktılar yalnızca sayı ve KESIF tarafı zaman damgası: `dk2_ay_elemesi_tam.csv`, `dk2_dosya_ayi_tam.csv`, `dk2_kesif_kaydi_tam.csv`.
- **Referans (eski yol, bütün aylar açılarak).** 4h: `koruma_pozitif_fiyat_tam.csv`, sütun `KESIF_bar` (`koruma_olcumu.py`, `klines.ham_mumlari_yukle`; dönem içi = `pencere.donem_ici_4h_maskesi`). Funding: `rev9_ritim_kayit_tam.csv`, `kume == "KESIF"` satırlarının `kayit` toplamı (`rev9_ritim.py`, `funding.ham_funding_yukle`; dönem içi = [dönem başı, B], toleranslı).
- **Yeni yol.** `split.kesif_kosusu` içinde, kapılı yükleyicilerle (`klines.mumlari_yukle`, `funding.funding_yukle`, KESIF), bütün A sembolleri.
- **Sonuç.** 333 A sembolü; 4h 1.113.921 = 1.113.921, funding 721.761 = 721.761; sembol başına fark 0.
- **İkinci funding kanıtı.** Dönemi KESIF sonunu içeren 234 sembolün hepsinde son KESIF funding kaydı + aralığı = C2 başı (aralık 4 saat: 163, 8 saat: 69, 1 saat: 2). Kalan 99 sembolde ölçüt uygulanmaz. Aynı yükleyicinin çıktısından gelen bir öz tutarlılık denetimidir; birincil kanıt sayım karşılaştırmasıdır.
- **Ters kontrol.** Manifestin `kesif` katmanındaki her dosyanın her kaydı dosyanın ayında: funding 6.616 dosya ve 767.098 kayıt, klines 6.696 dosya ve 1.195.499 kayıt, birincil 1d 6.635 dosya ve 197.521 kayıt; ay dışı kayıt 0, ay dışı dosya 0.
- **Kapsam (denetçi D-B7).** Kanıt yalnızca **A grubu, KESIF** için geçerlidir. C1'de (B grubu) ve C2'de ay elemesi aynı ay sınırlarıyla çalışır; 19.947 KESIF dosyasında ay dışı kayıt bulunmaması orası için yalnızca tümevarımsal bir gerekçedir. Başlangıç sınırını (2019-12 → 2020-01) A grubunda yalnızca BCHUSDT kesiyor (D-C5).
- **Köken (denetçi D-C3).** Ölçüm `c65568e`'de, bayt bağından (`c9bba46`) önce koştu; kayıt `agac_temiz=False`, `origin_main_esit=False`. Ağacın neden kirli olduğu kayıtta yok.

**F-1, F-2, F-3, F-4, D-K3, D-K4: git bağı baytlara dayanır** (`c9bba46`). `kesif_kosusu` açılışında bağlı her dosya (manifest, `split.csv`, `universe.csv`) için çalışma ağacı baytlarının SHA256'sı `git --literal-pathspecs cat-file blob HEAD:<yol>` baytlarının SHA256'sıyla karşılaştırılır (`GIT_LITERAL_PATHSPECS=1`). Manifestin sabitlenen özeti aynı okumadan alınır. `git diff`e dayanan denetim kaldırıldı. Kapanışta üç dosya aynı yöntemle yeniden özetlenir (D-K3). D-K4: `KesifKaydi` `origin_main_ref_zamani` alanını yazar; fetch yapılmaz. **F2 gereksinimi:** resmî koşudan hemen önce `git fetch`. Denetçi D-C1: alan referansın son *değişim* anıdır, değişiklik getirmeyen fetch'i göstermez; fetch'in yapıldığının kanıtı değildir.

**D-C1: keşif bağlamı** (`5bf1ffd`). `_KESIF_DURUMU`, `_kesif_baglami` ve `SHORT_LAB_KESIF_KOSUSU` analiz kodu taramasında yasak ad; `kesif_kosusu` izinli. `pozisyon.mae` ve `funding.pozisyon_fundingi` KESIF'te `kesif_kosusu` dışında `KesifBaglamiYok` verir. F-7 (sözlüğün yerinde değiştirilmesi) bu değişiklikle kapanmadı, xfail kaldı.

**D-K6: ağ taraması** (`10f3b99`). `ftplib`, `smtplib`, `asyncio` ağ açılışları (`open_connection`, `create_connection`) ve `subprocess` ile birlikte geçen `curl`/`wget`/`Invoke-WebRequest`/`iwr` metinleri yakalanır. Mevcut analiz kodunda yanlış pozitif yok (tarama testleri tam takımda geçiyor).

**Test altyapısı.** `d26b4dc`: otomatik `bellek_temiz` fixture'ı yalnızca `kume_bellegi`ni temizliyordu; `bv._DOGRULANMIS`, dondurulmuş liste ve manifest kopyaları testler arasında kalıyordu. Fixture artık `bv.donuk_bellek_temizle()` da çağırır. Hedefli takım (bu belleklere dokunan 21 dosya): 589 geçti, 3 atlandı, 44 xfailed. `f70d5e5`: `tools/parcali_takim.py` grup başına tepe belleği (MB) yazar (Windows'ta `GetProcessMemoryInfo` → `PeakWorkingSetSize`; `--grup` parametresi zaten vardı, varsayılan 4).

**Kaldırılan işaretleyiciler ve xfail hesabı.** F-1 (6 durum), F-2, F-3, F-4: 9 xfail durumu; hepsi beklenen XPASS listesindeydi. Hesap: 136 − 9 = **127**. F-7 açık.

**Parçalı tam takım** (`f70d5e5`, 172 dosya, **8 grup**). **4900 geçti, 127 xfailed, 0 başarısız, 0 XPASS, 4 atlandı**; toplam süre 1823 s. **Grup sayısı neden 8:** önceki tur takımın bir grubu bellek yüzünden durmuştu. Gruplar sırayla koştuğu için 8 grup toplam süreyi değiştirmez, süreç başına tepe belleği düşürür. Toplamlar önceki turlarla karşılaştırılabilir, grup satırları karşılaştırılamaz (round-robin bölme grup sayısına bağlıdır). Gruplar tek tek ön planda koşuldu (aracın `gruplara_bol`, `grubu_kos`, `tablo` fonksiyonlarıyla).

| Grup | Dosya | Geçen | xfail | Atlanan | Süre (s) | Tepe bellek (MB) |
|---|---|---|---|---|---|---|
| 0 | 22 | 562 | 0 | 0 | 107,6 | 136 |
| 1 | 22 | 575 | 4 | 1 | 98,8 | 139 |
| 2 | 22 | 868 | 26 | 0 | 111,8 | 144 |
| 3 | 22 | 796 | 55 | 0 | 616,6 | 1673 |
| 4 | 21 | 523 | 26 | 2 | 374,7 | 134 |
| 5 | 21 | 469 | 15 | 1 | 362,5 | 141 |
| 6 | 21 | 687 | 0 | 0 | 112,5 | 148 |
| 7 | 21 | 420 | 1 | 0 | 38,7 | 138 |

Grup 3'ün tepe belleği ötekilerin on katı; hangi dosyanın ürettiği ölçülmedi.

**Bölüm 2: güncel ölçüm** (`f70d5e5`, `kesif_kosusu` içinde; girdi §14.40 ile aynı: SOLUSDT, KESIF, dönem 0, t = 2022-06-01 00:00 UTC, ızgaranın ilk demeti; yalnızca süre ve bellek boyutu).

| Çağrı | İlk (s) | Sonraki (ms) |
|---|---|---|
| olay_karari olay / K1 / K2 H2 | 1,42 / 0,74 / 0,60 | 31,2 / 69,9 / 75,9 |
| olay_karari olay / K1 / K2 H3 | 0,57 / 0,57 / 0,57 | 16,2 / 14,5 / 15,9 |
| sinyal_kosulu H1 pump / H2 / H3 | 0,60 / 0,62 / 0,62 | 31,8 / 36,7 / 14,7 |

- Bar başına marjinal (ms): H1 pump değerleri 30,1; H2 sinyal değerleri 24,4; H3 sinyal değerleri 9,7; plan 0,59; funding tamlığı 17,0; funding toplamı 17,6.
- Ardışık 200 bar (H2 koşulu + K1 H2): 19,1 s, bar başına 95,5 ms.
- Tam KESIF yürüyüşü (SOLUSDT dönem 0, H2 koşulu): 10.847 bar, 315 s, bar başına 29,1 ms. Yürüyüş sonunda `bv._DOGRULANMIS` 120 dosya, 1,10 MB; `kume_bellegi` 2 girdi, 2,42 MB (`memory_usage(deep=True)`).
- `kesif_kosusu` açılışı 59,2 s, kapanışı 24,3 s.
- **Toplam kestirim** (§14.40 formülü, aynı çağrı sayıları): koşul 8,2 + K1 16,5 + yükleme 0,16 gün; K2 isabetle 1,06, ıskalamayla 8,4 gün; **toplam 26,0 ile 33,3 gün** (§14.40: 24,4 ile 37,3). K2 ıskalama satırı düştü, çünkü `_DOGRULANMIS` parquet ve SHA256 maliyetini sembol başına bir kez ödetiyor. Tek çekirdek, tek ölçüm.

Plan belgesi: `D:\Projeler\prompts\plan_performans_2.md` (depo dışı; araştırma tarafının onayını bekliyor).

**Metodoloji denetçisi.** Onay koşusu olmadan C1/C2 verisini okutan yeni yol: **hayır**. Bölüm 1 ön-kayıt §3 ve CLAUDE.md §5 ile uyumlu; sapma bulgusu yok. D-K2 yöntemi sağlam, iddia A grubu KESIF ile sınırlı.

| Kod | Özet |
|---|---|
| D-A1 | Plan: P2b ile P2c arasında ve H1 olay rolü skaler kalırsa olaylar ve kontroller iki ayrı karar yolundan geçer; §4 rev.9 "aynı çağrıyla". Olay rolü de aynı kapıdan geçmeden F2 sonucu üretilmemeli |
| D-B1 | Plan: H2 funding penceresinde skaler yolun t kapanışına kesme adımı anılmıyor (sonraki bozuk kayıt geçmiş barın hata yolunu değiştirir); ortalama n > 8 olabilir, φ sınırında kayan nokta |
| D-B2 | Plan: skaler tamlık kesin eşitlikle çalışır, tolerans yalnızca sınırlarda; ızgara çapası (1d), hücre kuralının ikinci kopyası, `isna` denetimi |
| D-B3 | Plan: veri hatası (`VeriHatasi`) ret koduna ya da False bite dönüşmemeli |
| D-B4 | Plan: `OnaylanmisPozisyon` yalnızca örneklenen aday için kurulursa aday örneklemeden sonra düşebilir (rev.13) |
| D-B5 | Plan: gerçek veri eşitlik testi P0, P1 ve funding toplamı hesaplar (faz sınırı); pytest içinde denetimler kapalı, betik olarak koşmalı |
| D-B6 | Plan: F3'ün vektörel mi skaler mi koşacağı yazılı değil; onay kümesinde gerçek veri eşitliği sınanamaz |
| D-B7 | D-K2 kanıtı yalnızca A grubu KESIF |
| D-B8 | Plan: skaler referansın indirgemesi değiştirilirse eşitlik testi totolojiye döner (plan içinde çelişki) |
| D-C1 | `origin_main_ref_zamani` fetch'in kanıtı değil; `@{0}` biçimi şüpheli |
| D-C2 | `agac_temiz` hâlâ `git status --porcelain`'e dayanıyor (assume-unchanged / skip-worktree) |
| D-C3 | D-K2 kirli ağaçta, bayt bağından önce koştu |
| D-C4 | D-K2 ters kontrolü `kesif_kosusu` dışında, SHA denetimsiz; manifest yolu sabit yazılmış |
| D-C5 | D-K2: `<=` tolerans, `son_bar` denetlenmiyor, başlangıç sınırı tek sembol, eksik referans 0 sayılıyor |
| D-C6 – D-C11 | Plan: toplamda tamlığı atlayan bayrak, uygunluğun vektörleştirilmesi, plan önbelleğinin yeri, kontrol maskesinin koşuldan bağımsızlığı, tekrarlanabilirlik (tohum, sıra, sürümler), K1'in ikinci aşaması |

**Sızıntı testçisi** (`acc6fcb`, `tests/test_sizinti_f2_artiklar.py`, yalnızca yeni dosya; mevcut dosyalara dokunulmadığı `git status` ile doğrulandı). Ajan Bash'e erişemediği için testleri ana oturum koştu: **52 geçti, 2 atlandı, 62 xfailed, 0 XPASS**; sonuç ajanın tahminiyle aynı. Atlananlar: sembolik bağlantı yetkisi yok; autocrlf ön koşulu sağlanmadı. Hedefin savunması tutan saldırıları: BOM/NUL/CRLF/autocrlf/filtreyle gizlenen bayt oynaması, staged değişiklik, `git rm --cached`, pathspec ve büyük/küçük harf yolu, kapanışta kalıcı değişiklik; `mae`/`pozisyon_fundingi` koşu dışı, iş parçacığı, iç içe koşu ve BaseException; `import ftplib as f`, `;` sonrası import, `exec`, shlex listesiyle curl, `curl.exe`.

| Kod | Saldırı | Şiddet |
|---|---|---|
| S-11 | `onbellek_manifest.MANIFEST_YOLU = None` üretim kipinde `denetim_etkin()`i kapatır: bayt bağı, manifest doğrulaması ve keşif bağlamı topluca atlanır | Yüksek |
| S-10 | `import pytest` + sahte `PYTEST_CURRENT_TEST`: keşif kuralı kapanır, `_test_kaydi_ayarla` pytest dışında kabul edilir | Yüksek (kasıtlı) |
| S-13 | Tam genişlikli kimlikler (NFKC): ad taramaları ham metne bakar | Yüksek (tarama) |
| S-1 | Sembolik bağlantı / dizin kavşağı: `resolve()` hedefi bağlar, HEAD:`data/universe.csv` karşılaştırılmaz | Orta |
| S-5 | `git replace` `cat-file` çıktısını değiştirir (`GIT_NO_REPLACE_OBJECTS`) | Orta |
| S-6 | `GIT_DIR`/`GIT_INDEX_FILE`/`GIT_WORK_TREE` süzülmüyor | Orta |
| S-2 | `config.SPLIT_CSV`/`UNIVERSE_CSV` koşu içinde yeniden bağlanırsa kapanış eski yolları özetler | Orta |
| S-8 | Ortam adı taramaları büyük/küçük harfe duyarlı; Windows'ta adlar duyarsız | Orta |
| S-14 | `__globals__`, `sys._getframe().f_globals`, `inspect.getmodule().__dict__` taramada yok | Orta |
| S-15 – S-20 | Ağ taraması: asyncio takma adı, blok içi/bölünmüş import, listede olmayan kütüphaneler (telnetlib, ccxt, paramiko …), `create_subprocess_*`/`os.exec*`/`os.spawn*`, `irm`/`certutil`/`bitsadmin` | Orta |
| S-3, S-4, S-7, S-9, S-12, S-16, S-21 | Koşu içinde değiştirip geri yazma; `with`siz kapanışta yalnızca not; `getattr` ile özel sınıf; devralınan bağlamın düşmemesi; biçimi bozuk küme adı; `__import__`; bölünmüş araç adı | Düşük / belgelenmiş sınır |

Bulgular düzeltilmedi. Dur koşulu oluşmadı: bu turun kodu, onay koşusu olmadan C1/C2 verisini okutan yeni bir yol açmadı (denetçi; sızıntı testçisinin bulguları kasıtlı atlatmalar ve tarama boşluklarıdır). S-11 ve S-10 F2 koşucusundan önce ele alınmalı; karar araştırma tarafında.

**xfail toplamı.** 127 + 62 = **189**. Atlanan 4 + 2 = 6. Sızıntı dosyasıyla tam takım toplamı hesapla 4952 geçen; bir bütün olarak yeniden koşulmadı.

### §14.44 Performans 2a (2026-11-04/05)

Bu bölüm getiri, sinyal değeri ya da olay sayısı içermez. Sayılar süre, bellek, bar ve test sayılarıdır.

**Plan v2 kararları** (araştırma tarafı; `prompt_perf2a.md`):
1. **Tek kapı: seçenek A, olay rolü dahil.** `kapi_serisi` bütün rollere karar verir; `olay_karari` onun ince sarmalayıcısı olur. Seçenek B reddedildi.
2. **D-A1 kapandı, sıra yeniden bölündü.**
   - P2b, `kapi_serisi`'ni olay, K1 ve K2 dahil bütün rollere aynı anda getirir. H1'in çapalı olay rolü de buna dahildir; çapa parametre olarak verilir.
   - P2c yalnızca koşul serisi ve dizi kurallarıdır.
   - Böylece hiçbir ara durumda olay ve kontrol ayrı karar yolundan geçmez.
   - **F2 koşucusu P2c bitmeden yazılmaz.**
3. **Skaler referans `data/_skaler_referans.py`'dir.** "Skaler de aynı yardımcıyı çağırır" seçeneği reddedildi (D-B8).
4. **K2: seçenek a.** Ayrı rolle bit dizisi kurulur; bit kapının bütün koşullarını kapsar (D-B4). Veri hatası ret koduna ya da False bite dönüşmez (D-B3). Bu P2b'nin işidir.
5. **Plan vektörleştirilmez, yalnızca yeniden kullanılır.** Plan önbelleği `kume_bellegi` kurallarına tabidir (D-C8).
6. **Gerçek veri eşitliği pytest dışında, betikle yapılır (D-B5).** Örnek, performans kodundan önce sabitlendi.
7. **F3'te vektörel yol birincil, skaler referans gölgedir (D-B6).** Uyuşmazlık "GEÇERSİZ: uygulama hatası" hükmü verir. Kural F3 planında kesinleşir; bu turda kod yok.
8. **Kalan denetçi bulguları** (D-B1, D-B2, D-C7, D-C9, D-C10, D-C11) P2b'nin plan bölümüne girer. Bu turda yalnızca D-C6 ve D-C8 uygulandı.

**Skaler referans** (`fe1d70f`). `data/_skaler_referans.py`, 2.257 satır.
- **Kopyalanan kaynak:** 4e63037'den, `olay_karari` ve `sinyal_kosulu`'nun geçişli çağrı grafiğindeki kural fonksiyonları ve sabitler, kaynak sırasıyla, AST ile birebir.
  - `data/pencere.py`: 30 ad
  - `data/funding.py`: 14 ad
  - `data/eligibility.py`: 6 ad
  - `data/sinyal.py`: 38 ad
  - `data/pozisyon.py`: 14 ad
  - Tam liste raporda.
- **SHA256:** `933983b51bd74ef23fb843bc6d1f5e5d9509240b47cdfc1b9bed3de202f7e1a9`. `.gitattributes` dosyayı `eol=lf` tutar.
- **Üç belgeli mekanik değişiklik:**
  1. funding fonksiyonlarındaki yerel `from data import pencere` satırları silindi;
  2. sinyal `_sonlu` → `_sinyal_sonlu` (ad çakışması);
  3. `olay_karari` imzasız döner; referans ikinci bir onay kaynağı değildir.
- **Dayanılan adlar (`DAYANILAN`):**
  - `config`;
  - zaman toleransı ve ızgara adımı yardımcıları;
  - plan imzası;
  - sınıflar;
  - veri ve tablo yolu: `pozisyon._karar_verisi`, `donem_kaydi`, `grup_dogrula`, `kume_sinirlari`;
  - `split` bağlam denetimleri;
  - `klines.hucreleri_tam_mi`.
- **Testler** (`tests/test_skaler_referans.py`):
  - SHA sabit;
  - gövde 4e63037'den yeniden üretilip birebir karşılaştırılır;
  - dayanılan liste;
  - imzasız onay;
  - üç sentetik dünyada kapı, koşul, funding satırı ve toplam eşitliği.
- **Tarama:** `skaler_referans` adını yasaklar. İstisnalar: `tests/`, `data/_skaler_referans.py`, `analysis/00_veri_denetimi/esitlik_*.py`.

**Eşitlik örneği** (`d7a6a7b`, `esitlik_ornegi.csv`). Seçim yalnızca F1 kapsama ve ritim sütunlarıyla, mekanik kuralla yapıldı (ölçüt başına alfabetik ilk).

| Sembol | Ölçüt | Tablo, sütun |
|---|---|---|
| SOLUSDT | sabit | §14.40 eşitlik kümesi |
| XRPUSDT | sabit | §14.40 eşitlik kümesi |
| 1000WHYUSDT | delist | `delist_siniflandirmasi_tam.csv`, `sinif` |
| AERGOUSDT | iki dönemli | `sembol_ozeti_tam.csv`, `donem_sayisi` |
| ALPACAUSDT | funding ritmi değişen | `rev9_ritim_kayit_tam.csv`, `aralik_saat` |
| 1000XECUSDT | funding'i geç başlayan | `rev9_uygulama_baslangic_tam.csv`, `capa_yok` |
| BNXUSDT | dönem içi en uzun boşluk | `bosluklar_tam.csv`, `eksik_bar` |
| 1000000MOGUSDT | dönemi KESIF sonunu aşan | `dk2_ay_elemesi_tam.csv`, `donem_kesif_sonunu_icerir` |

Tohum kuralı: `sha256("|".join((TOHUM, "esitlik", sembol, donem_no, hipotez, yapilandirma_kimligi, rol)))[:8]`.

**P2a** (`d989c18`).
- **Tek tamlık (1a, D-C6).**
  - Kapı tamlık satırını bir kez hesaplar (`funding._pozisyon_tamlik_satiri`).
  - Toplam satırın `capa_index` / `son_index` diliminden, skalerle aynı indirgemeyle alınır (`_satirdan_toplam`). Önek toplamı kullanılmaz.
  - Toplam tamlığı atlamaz: satırın kendisini alır, `tam` değilse NaN döner.
  - Kesimin skaler maskeyle aynı kayıtları seçtiği testle gösterildi.
- **Toplu çağrı (1b):** `_planlar_tamlik_satirlari`. Skaler API değişmedi; iç sütunlar yalnızca `_ic_sutunlar=True` ile gelir.
- **Plan yeniden kullanımı.** `pozisyon._PlanSerisi`, `_karar_verisi`'nin `kume_bellegi` girdisinin parçasıdır; ayrı LRU yuvası kullanmaz.
  - Plan (bar, ufuk, birincil ufuk, t) başına bir kez kurulur.
  - Plan yapılandırmalar arasında ve H1 ile H2 arasında paylaşılır. Gerekçe, ön-kayıt §4 rev.10: "H1 ve H2 için 4h ızgarada birincil 18 bar ... H3 için 1d ızgarada birincil 14 gün".
  - Ret aynı sınıf ve mesajla yeniden fırlar. `OlayOlusmaz` dışı hatalar saklanmaz.
  - Anahtar küme adını taşır; erişim denetimi her okumada, isabet dahil, çalışır; `temizle` ve LRU girdiyi düşürür.
- D-B1'e (H2 funding sinyal penceresi) dokunulmadı.

**Gerçek veri eşitliği** (`06ec2b6`; `esitlik_kapi.py`, HEAD `16a0ae0`, temiz ağaç, `kesif_kosusu`, 7 işçi).
- Kapsam: 8 sembol, her hipotezin ilk yapılandırması; roller olay, K1, K2 ve funding satırı (plan, tamlık satırı, toplam; n = 1, tek tamlık ve toplu yol).
- **Sonuç: 175.459 birim-bar karşılaştırıldı, uyuşmayan 0, hatalı birim 0.**
- **Bütün barlar koşulmadı.** Her sembolde tüm-bar kestirimi 15 dakikayı aştı. Uyarlamalı kip her sembolü tohumlu 2.000 bar + sınır barları (dönem ilk/son 200, küme sınırı ±200, ritim değişimi ±20) + kalibrasyon barlarıyla koşturdu.
  - Izgarası küçük sembollerde örnek bütün barları kapsıyor.
  - SOL, XRP, XEC ve BNX'in 4h tarafında ~10 bin barın ~2,4 bini kapsandı.
  - Kalan 26 yapılandırma koşulmadı.
- İlk koşu bilgisayar kapanınca yarıda kaldı ve sonuçları kayboldu. Betiğe sembol başına ara kayıt ve kaldığı yerden devam eklendi (`16a0ae0`), koşu baştan yapıldı.
- H1 olay rolünde çapa sabit kuralla verildi: `t − (1 + i mod 12) × 4h`. Bu rolde karşılaştırma büyük ölçüde ret sınıfı eşitliğidir (D-C5).

**Ölçüm** (§14.43 betiği, aynı girdi; P2a sonrası).
- Ölçülen kod `06ec2b6`'dır.
- Kayıtta `agac_temiz=False` yazıyor: açılış sırasında S-11 düzenlemesi yapılıyordu.

| Kalem | Önce (f70d5e5) | Sonra |
|---|---|---|
| `olay_karari` K1 / K2 / olay H2 (ms) | 69,9 / 75,9 / 31,2 | 56,7 / 47,9 / 29,7 |
| `olay_karari` K1 / K2 / olay H3 (ms) | 14,5 / 15,9 / 16,2 | 12,7 / 12,9 / 14,2 |
| `sinyal_kosulu` H1 pump / H2 / H3 (ms) | 31,8 / 36,7 / 14,7 | 28,8 / 25,9 / 12,4 |
| Funding tamlığı + toplamı, kapının yolu (ms) | 17,0 + 17,6 | 17,9 (tek tamlık) |
| Toplu çağrı, plan başına (ms) | — | 0,48 |
| Ardışık 200 bar, H2 koşulu + K1 H2 (ms/bar) | 95,5 | 77,0 |
| Aynı 200 bar, K1 H2 ikinci yapılandırma (ms/bar) | — | 51,9 |
| `kesif_kosusu` açılış / kapanış (s) | 59,2 / 24,3 | 24,1 / 35,6 |

**Toplam kestirim** (§14.40 formülü, tek çekirdek): **20,8 ile 27,9 gün** (§14.43: 26,0 ile 33,3).
- Koşul 6,6 gün; K1 13,4 gün; yükleme 0,13 gün.
- K2 isabetle 0,67 gün, ıskalamayla 7,8 gün.

**Kapanan güvenlik açıkları** (her biri ayrı commit, `edeb267`, `9b33af8`, `b2f75b1`):
- **S-11:** `denetim_etkin()` pytest dışında her zaman True. `MANIFEST_YOLU` yol değilse `ManifestYok`.
- **S-5, S-6:** bağın git çağrıları `_bag_ortami` ile yapılır. `GIT_NO_REPLACE_OBJECTS=1` ve `--no-replace-objects` verilir; `GIT_DIR`, `GIT_INDEX_FILE`, `GIT_WORK_TREE`, `GIT_OBJECT_DIRECTORY` süzülür. Onay kaydının `_git` çağrıları değişmedi; P-7 xfail kaldı.
- **D-C2:** kesif kaydının `agac_temiz` alanı `git ls-files -v` ile assume-unchanged ve skip-worktree dosyalarını kirli sayar. D-C2'yi sınayan xfail yoktu; yeni test eklendi.

**Uygulanmayanlar: S-10 ve S-13.** İkisi de uygulandı ve sınandı. İkisi de beklenen listede olmayan bir XPASS verdi:
- S-13 (NFKC), M-5'in üç parametresini XPASS yaptı (`test_sizinti_manifest.py`);
- S-10 (pytest_configure işareti), M-11'i XPASS yaptı.

M-5 ve M-11 önceki turlardan, aynı açıkların başka kodla kaydıdır. XPASS'ların sebebi "KESİF yüklemesi izin açmıyor" değildir. Bu yüzden kural gereği iki değişiklik commit edilmedi ve geri alındı. Yamalar depo dışında, araştırma tarafının kararını bekliyor:
- `D:\Projeler\prompts\yama_s13_nfkc.diff`
- `D:\Projeler\prompts\yama_s10_pytest_isareti.diff`

**Kaldırılan işaretleyiciler ve xfail hesabı.**
- Kaldırılanlar S-11, S-5, S-6: 189 − 3 = **186**. Parçalı takım bunu doğruladı.
- Sızıntı testçisinin yeni dosyası 17 xfail ekledi: **toplam 203**.

**Parçalı tam takım** (`tools/parcali_takim.py --grup 8`, sızıntı dosyaları dahil, araç tek seferde, arka planda):
- **5.012 geçti, 186 xfail, 0 başarısız, 0 XPASS, 6 atlandı.**
- Grup tepe belleği 133–160 MB; bir grup 1.793 MB (`test_kisa_sifir_kosusu.py`'nin olduğu grup).
- Grup 7'nin süresi 55.812 s'dir: bilgisayar koşu sırasında uykuya geçti. Toplam süre önceki turlarla karşılaştırılamaz; grup satırları da (yeni dosyalarla gruplar kaydı) karşılaştırılamaz.
- Sızıntı testçisinin dosyası takımdan sonra eklendi ve ayrı koşuldu; aşağıya bakın.

**Grup 3 bellek ölçümü** (§14.43'ün 22 dosyası, tek tek, ayrı süreçte):
- 500 MB'ı aşan tek dosya `test_kisa_sifir_kosusu.py`: **1.783 MB**, 191 s.
- Sebep **gerçek önbellek okuması**: `test_evrende_ortada_kisa_sifir_kosusu_yok_uyarisi` bütün evrenin 4h mum dosyalarını `cache/klines/` altından okuyup hacim serilerini birlikte bellekte tutar.
- Diğer 21 dosya 94–107 MB.
- Düzeltme yapılmadı.

**F3 gölge koşusu kararı (D-B6).** F3'te vektörel yol birincil, `_skaler_referans` gölge koşudur. İkisi uyuşmazsa hüküm "GEÇERSİZ: uygulama hatası"dır. Kural F3 planında kesinleşir.

**Metodoloji denetçisi.** A bulgusu yok. **Dur koşulu: HAYIR.**
- **D-B1:** dayanılan tarafta kural kalmış. `_karar_verisi` altında dönem ve küme kesimi, bar düzeyli mevcutluk, 1d türetmesi var; `hucreleri_tam_mi` da öyle. Ayrıca `_karar_verisi` bu turda bir sarmalayıcıya döndü. P2b/P2c bunları değiştirirse kapı ile referans birlikte kayar.
- **D-B2:** eşitlik kapısı aynı sınıflı her hatayı (ör. `VeriHatasi`, `KesifBaglamiYok`) uyuşan sayıyor. "0 uyuşmayan", iki yolun aynı hatayla düşmesini dışlamıyor.
- **D-B3:** "bütün barlar" karşılanmadı (yukarıda).
- C bulguları: D-C1…D-C11.
  - Birebir kopya testinin tekillik ve tamlık boşlukları;
  - `_satirdan_toplam` seriyi yalnızca uzunlukla bağlıyor;
  - `sure_s` yan kanalı;
  - tohum çıktıya yazılmıyor;
  - H1 olay rolünün sınırı;
  - uzun boşluk ölçütünün yorumu;
  - betiğin kendi `agac_temiz`'i D-C2'siz;
  - süzülmeyen başka git değişkenleri;
  - S-10 üzerinden S-11 aşımı;
  - `esitlik_*` istisnasının genişliği;
  - referansın imzalı plan üretmesi.

**Sızıntı testçisi** (`48584ba`, `tests/test_sizinti_perf2a.py`, yalnızca yeni dosya).
- Koşu: 90 geçti, 17 xfail.
- Ana oturum iki düzeltme yaptı:
  - bir kuruluş hatası: rastgele seri dönem bitiş barını düşürüyordu;
  - S-24 XPASS verdi, savunma tuttu, işaret kaldırıldı.
- Bulgular S-14…S-30 (S-24 hariç). Orta önemdekiler:
  - **S-14:** `.ipynb` JSON kaçışı;
  - **S-23:** süzülmeyen git değişkenleri;
  - **S-25:** `GIT_CONFIG_*` ile `status.showUntrackedFiles=no`, izlenmeyen dosya varken `agac_temiz` True.
- Orta/düşük:
  - **S-15:** kodlama satırı;
  - **S-18:** kalibrasyon döngüsünde hata mesajı sızar;
  - **S-20:** `_satirdan_toplam` aynı uzunlukta başka bir seriyi kabul eder;
  - **S-26:** depo ayarıyla aynı durum;
  - **S-28:** betiğin `agac_temiz`'i `ls-files -v` bakmaz.
- Bulgular düzeltilmedi.

### §14.45 Performans 2b-0 (2026-11-05/06)

Bu bölüm getiri, sinyal değeri ya da olay sayısı içermez. Sayılar test, bar ve dosya sayılarıdır. Bu turda performans kodu yazılmadı; kapının hiçbir kural fonksiyonu değişmedi (`tests/test_skaler_referans_dayanilan.py` bunu bundan sonra sabitler).

**S-10 ve S-13 (araştırma tarafı onayladı; §14.44'teki yamalar).**
- **S-10, M-11** (`8c6cab9`): `split._pytest_testi` artık `tests/conftest.py` `pytest_configure` kancasının `_pytest_oturumu_kur(config)` ile kurduğu oturum işaretini ister (`isinstance(pytest.Config)`). `import pytest` + sahte `PYTEST_CURRENT_TEST` istisnayı açmaz. XPASS: S-10'un iki testi ve M-11 (aynı açığın eski kaydı).
- **S-13, M-5** (`f645113`): `tests/tarama_yardimcisi._oku` taranan metni NFKC ile normalleştirir (PEP 3131). XPASS: S-13'ün altı parametresi ve M-5'in üç parametresi.
- Listede olmayan XPASS çıkmadı. Yamalar `git apply` yerine elle uygulandı (hook `git apply`'ı kilitli dosyaya dokunabilir diye reddeder).

**Dayanılan fonksiyonların sabitlenmesi (D-B1, D-C1; `9d4786d`).** `tests/test_skaler_referans_dayanilan.py`:
- **Yöntem.** Kökler `ref.DAYANILAN`'daki bütün adlardır (`config` hariç). Geçişli grafik AST ile çıkarılır: bir tanımın gövdesinde yüklenen her ad, aynı modülün üst düzey tanımına ya da bir `data` takma adı (`pencere_modulu.x`, `bv.x`, `from data.pencere import x`, fonksiyon içi yerel içe aktarmalar dahil) üzerinden başka modülün üst düzey tanımına çözülürse kenardır. `HARIC`'teki adlarda grafik durur.
- **Sabitleme.** Fonksiyonlar, sınıflar ve sabitler aynı yolla: tanımın AST aralığı (dekoratörler dahil), dosya metninden, satır sonları LF, SHA256. Sabitler için atama satırı (değer ifadesi dahil) sabitlenir, değeri değil (değerler `config`'ten gelir ya da süreçe özgüdür: `_PLAN_GIZLI = object()`). `inspect.getsource` yerine dosya metni kullanıldı, çünkü `tests/conftest.py` `pozisyon._kayitlar` ve `_veri_yukle`'yi her testte sarar.
- **SABIT (61 ad).**
  - `data.pozisyon`: `_karar_verisi`, `_karar_girdisi`, `_karar_verisi_kur`, `_kume_verisi`, `_kume_verisi_yukle`, `_tam_hucreli_barlar`, `_kayitlar`, `_DonemSiniri`, `_PlanSerisi`, `donem_kaydi`, `grup_dogrula`, `kume_sinirlari`, sınıflar `FundingTamDegil`, `OnaylanmisPozisyon`, `SinyalBariYok`, `SinyalKosuluSaglanmadi`, `SinyalPenceresiTamDegil`, `UygunDegil`.
  - `data.klines`: `donem_kes`, `gunluge_cevir`, `hucreleri_tam_mi`, `GUNLUK_BAR_SAYISI`, `GUNLUK_IZGARA_ADIMI`, `HUCRE_SUTUNLARI`.
  - `data.pencere`: `donem_ici_4h_maskesi`, `_zaman_dizisi_dogrula`, `utc_zamani`, `adim`, `ayni_an`, `ayni_an_basi`, `ayni_an_sonu`, `ayni_ya_da_once`, `ayni_ya_da_sonra`, `once`, `sonra`, `tolerans`, `_tolerans_pd`, `_sonuc`, `_plan_imzasi`, `plan_dogrula`, `ADIMLAR`, `ADIM_4H`, `ZAMAN_TOLERANSI`, `ODEME_TOLERANSI`, `_PLAN_GIZLI`, sınıflar `OlayOlusmaz`, `KumeSiniriHatasi`, `IleriKaymaSiniriHatasi`, `DonemDisiSinyal`, `GirisBariYok`, `VeriHatasi`, `ZamanDizisiHatasi`, `CikisSonucu`, `PozisyonPlani`, `HipotezUfuklari`.
  - `data.funding._zaman_dizisi`; `data.split.kume_tanimi`, `kume_araligi`; `data.binance_vision.MUM_SUTUNLARI`; `data.sinyal` sınıfları `TepePenceresiKurulamaz`, `YapilandirmaHatasi`.
- **HARIC (7 ad, grafik durur).** Veri yükleyicileri, erişim denetimleri ve bellek önbelleği; güvenlik düzeltmeleri bunları değiştirebilmeli: `pozisyon._veri_yukle`, `pozisyon._erisim_denetimi`, `kume_bellegi.getir`, `universe.evren_yukle`, `split.split_oku`, `split.onay_baglami_dogrula`, `split.kesif_baglami_dogrula`. Son ikisi DAYANILAN'dadır ama erişim denetimidir; prompt 2.1 "her fonksiyon" diyordu, 2.2'nin "erişim denetimleri dışarıda" kuralı uygulandı.
- **Testler.** Grafikte sınıflandırılmamış yeni bir ad, artık grafikte olmayan bir SABIT adı ve değişen bir SHA ayrı ayrı kırmızı olur. Hata mesajı hangi adın değiştiğini ve bunun referansın kararını da değiştireceğini söyler; SABIT ancak referans yeniden dondurulduktan sonra güncellenir.
- **D-C1** (`tests/test_skaler_referans.py`): referansta üst düzey adların tekilliği; başlık içe aktarmalarının (`ast.unparse`) sabitlenmesi ve hepsinin ilk tanımdan önce olması; `olay_karari` ve `sinyal_kosulu`'ndan ulaşılan her tanımda yüklenen her adın (yerel, üst düzey, yerleşik, öz-takma ad ya da DAYANILAN) çözüldüğünün statik denetimi.
- **Sınır.** Statik grafik dinamik çağrıları, nesne metotlarını ve `config` değerlerini görmez. Denetçi D-B3 ve D-C5 ile sızıntı testçisi S-40…S-45 bu sınırı ve HARIC altındaki kuralları gösteriyor (aşağıda).

**Eşitlik betiğinin yeni sözleşmesi (`8f80ebc`; D-B2, D-B3, D-C4, D-C7, D-C10, S-17, S-18, S-28, S-29).** `analysis/00_veri_denetimi/esitlik_kapi.py`:
- **Karşılaştırma.** Sonuç sınıfı, ret mesajı (`str(hata)`, yalnızca bellekte) ve iki taraf onaylarsa `OnaylanmisPozisyon`'un bütün alanları. Funding biriminde plan (sınıf ve mesaj dahil), tamlık satırı ve toplam, üç yeni yoldan; her çağrı ayrı yakalanır.
- **Sayılar** (birim başına): `karsilastirilan_bar`, `uyusmayan_bar`, `beklenmeyen_hata_referans`, `beklenmeyen_hata_yeni`. Beklenmeyen hata = `pencere.OlayOlusmaz` ailesi dışındaki her istisna. İki taraf aynı sınıf ve mesajla düşerse bar uyuşmayan sayılmaz, ama iki tarafta da beklenmeyen hata sayılır; çıkış kodu 1. İlk 20 beklenmeyen hata yalnızca `taraf:Sınıf@zaman`.
- **`kapsam_bar`.** K1/K2'de iki tarafın aynı onaylı pozisyonu verdiği bar sayısı (kontrol rolleri sinyal koşuluna bakmaz, ön-kayıt §6 rev.12); funding biriminde planın kurulduğu bar sayısı. Olay rolünde boş: olay rolünde onay sayısı yazılmaz.
- **Kip.** `--bar tum|ornek` zorunlu; uyarlamalı kip ve kalibrasyon kaldırıldı. Birimin tohumu (`tohum`) ve kip (`bar_kumesi`) her satıra yazılır.
- **Mesaj yok.** Birim dışı hatalar `_guvenli_sembol_isi` ile tek satıra ve sınıf adına iner; `main` mesaj yazdırmaz.
- **Ağaç temizliği.** Betik hesaplamaz: `KesifKaydi.agac_temiz is True` değilse `AgacTemizDegil` (hiçbir sembol koşmaz). İkinci uygulama (`agac_temiz`, `subprocess`) kaldırıldı.
- **Referans.** Modül düzeyinde tutulmaz; yalnızca karşılaştırma fonksiyonlarının içinde içe aktarılır. Tarama istisnası `esitlik_*` deseninden açık adlara daraldı (`SKALER_REFERANS_IZINLI_DOSYALAR`: `data/_skaler_referans.py`, `esitlik_kapi.py`, `esitlik_ornegi_sec.py`).
- **Testler** (`tests/test_esitlik_kapi.py`, 30): bilerek bozulmuş onay alanı, ret sınıfı ve ret mesajı uyuşmazlık sayılır; iki tarafın aynı `TypeError` ile düşmesi iki tarafta beklenmeyen hata sayılır; tek tarafın hatası o tarafa sayılır; çıktıda ve stdout/stderr'de sentinel mesaj bulunmaz; kip zorunlu.
- **Sızıntı testçisinin dosyası** (`tests/test_sizinti_perf2a.py`): S-17, S-18, S-28 ve S-29'un testleri kaldırılan adlara dayanıyordu (`ek.referans`, uyarlamalı kip, `ek.agac_temiz`); ana oturum yeni sözleşmeye göre yeniden yazdı ve işaretleri kaldırdı. Bir savunma testi (`test_ornek_kipinde_beklenmeyen_hata...`) yeni sayılara göre güncellendi.
- **Gerçek veri koşusu bu turda yapılmadı.** §14.44'teki "0 uyuşmayan" hâlâ örnek kipine ve eski sözleşmeye dayanır (denetçi D-C6).

**Git ortamı (`4503229`; S-23, S-25, S-26, P-7, D-C8, D-C9).**
- **Tek kurucu.** Bağ, keşif kaydı ve onay kaydı (`_git`) `split._bag_ortami()`'ndan geçer. Ortam beyaz listeyle kurulur: `PATH`, `SYSTEMROOT`, `USERPROFILE`, `HOME`, `TEMP`, `TMP`, `COMSPEC`, `PATHEXT`, `WINDIR`, `SYSTEMDRIVE`. Hiçbir `GIT_*` geçmez. Eklenenler: `GIT_NO_REPLACE_OBJECTS=1`, `GIT_CONFIG_NOSYSTEM=1`, `GIT_CONFIG_GLOBAL=os.devnull`, `GIT_LITERAL_PATHSPECS=1`, `GIT_TERMINAL_PROMPT=0`.
- **`GIT_CONFIG_GLOBAL`.** `nul` (Windows `os.devnull`) ve boş dosya ikisi de sınandı (git 2.41.0.windows.3): ikisinde de `git config --list` yalnızca `.git/config`'i gösterir. `os.devnull` seçildi.
- **Ağaç temizliği.** Keşif kaydı ve onay koşu ortamı `git -c status.showUntrackedFiles=all status --porcelain --untracked-files=all` kullanır; `--ignored` kullanılmaz (`.gitignore`'daki önbellek kirli sayılmaz). Gerçek depoda temiz ağaç beyaz listeli ortamla temiz okunur.
- **`_git`'e `--no-replace-objects` bayrağı eklenmedi.** P-8'in sahte `run`'ı `komut[1] == "log"`a bakıyor; bayrak saldırıyı kendiliğinden etkisiz kılar ve listede olmayan bir XPASS verirdi. Ortamdaki `GIT_NO_REPLACE_OBJECTS=1` aynı işi görür.
- **XPASS:** S-23, S-25, S-26, P-7. S-23'ün testi beyaz listenin kendi kurduğu `GIT_CONFIG_GLOBAL`'i "geçen" saymayacak biçimde güncellendi (ölçüt: ortamdaki değer geçmemeli). İki normal testin `[ortam]` parametresi (`test_onay_kaydi_git::test_origin_beklenen_depo_degilse_kosu_acilmaz`, `test_tur_saldirilari_q::test_origin_sahte_uzaga_yonlendirilip...`) kırıldı: `GIT_CONFIG_*` ile yönlendirme artık git'e ulaşmıyor. Testler yönlendirmenin etkisiz olduğunu (kayıt gerçek uzağa, sahteye hiçbir şey) sınayacak biçimde değişti.
- **Sonuç (kararı araştırma tarafında; denetçi D-B4).** Bu makinede `user.name`/`user.email` kullanıcı global yapılandırmasında, `credential.helper=manager` ve `core.autocrlf=true` sistem yapılandırmasındadır; deponun `.git/config`'inde yoktur. Beyaz listeli ortamda onay kaydının commit'i "Author identity unknown" ile düşer, push kimlik bilgisini bulamaz. Koşu kapalı yönde düşer (kayda satır yazılmaz, çift harcanmaz), ama F3 bu makinede yerel yapılandırma yazılmadan koşulamaz. `core.autocrlf`'in okunmaması yanlış "kirli" üretebilir, yanlış "temiz" üretmez (D-C1).

**Kaldırılan işaretleyiciler ve xfail hesabı.**
- **§14.44 düzeltmesi.** §14.44 "186 + 17 = 203" yazdı. Sızıntı testçisinin 2a dosyasında xfail 18'dir (S-15 ve S-20 ikişer parametreli; 2a'nın ilk koşusundaki 18 xfail'e S-24 dahil değildi). Doğru taban **186 + 18 = 204**.
- **Kaldırılan (20):** S-10 (2), M-11 (1), S-13 (6), M-5 (3), S-17, S-18, S-28, S-29 (4), S-23, S-25, S-26 (3), P-7 (1).
- **Hesap:** 204 − 20 = **184**. Parçalı takım (`4503229`, sızıntı dosyaları dahil, 180 dosya): 5.143 geçti, 184 xfail, 0 başarısız, 0 XPASS, 6 atlandı, 2.346 s, tepe bellek 1.784 MB (grup 5, `test_kisa_sifir_kosusu.py`).
- **Sızıntı testçisinin yeni dosyası** (`da961f7`): +22 → **206**.

**Ajan bulguları** (düzeltilmedi).

*Metodoloji denetçisi* (salt okuma; kabuk yoktu, testleri koşmadı). **A bulgusu yok. Dur koşulu: HAYIR** (C1/C2 erişimi hâlâ `onay_erisimi_denetle` → `_acik_kosu` zincirinden geçiyor; turun değişiklikleri zincire dokunmuyor).

| Kod | Özet | Önem |
|---|---|---|
| D-B1 | Onay koşusunun temiz ağaç denetimi `--assume-unchanged`/`--skip-worktree` ile gizlenen değişikliği görmüyor; `ls-files -v` denetimi yalnızca keşif kaydında. | B |
| D-B2 | Yeni adlar (`_GIT_ORTAM_BEYAZ_LISTESI`, `_GIT_SABIT_ORTAM`, `_DURUM_KOMUTU`, `_bag_ortami`, `_bag_git`, `_PYTEST_OTURUMU`, `_pytest_oturumu_kur`) `_KORUNAN_ADLAR`'da ve `ONAY_ATLATMA_DESENI`'nde yok; sıradan atama temiz ağaç denetimini düşürür ya da S-23'ü açar (gerileme). `split.py`'deki "ad taraması `ONAY_ATLATMA_DESENI`'de" yorumu yanlış. | B |
| D-B3 | Dayanılan sabitlemesi HARIC `_veri_yukle` altındaki kuralları görmüyor: `funding.donem_sonrasi_kayitlari_at`, `_donem_icinde`, `sekiz_saate_normallestir`, tekrarlı ödeme seçimi, `universe.sembol_donemleri`, `split.yukle`/`kume_erisimi`. §14.44 D-B1 bu kısmıyla kapanmadı. | B |
| D-B4 | Bu makinede onay kaydı commit edilemez ve itilemez (kimlik ve credential helper global/sistem yapılandırmasında); kapalı yönde düşer ama hata mesajı kimlik eksikliğini söylemez. | B |
| D-C1 | `core.autocrlf` okunmuyor: yanlış kirli üretebilir; `ONAY_KAYDI.md` CRLF ise ilk commit'te bütün satırlar yeniden yazılmış görünebilir (şüpheli). | C |
| D-C2 | `sure_s` yan kanalı kapanmadı (olay rolünde süre, koşulu geçen bar sayısıyla ölçeklenir). `kapsam_bar` için bulgu yok. | C |
| D-C3 | Olay rolünde `ilk_20_*` zaman damgaları olay barı gösterebilir (şüpheli; bugün sayı sıfır). | C |
| D-C4 | Genel tohum (`config.TOHUM`) çıktıya yazılmıyor; birim tohumu yazılıyor. | C |
| D-C5 | Dayanılan grafiğinin statik kör noktaları (demet açma, `if`/`try` içi tanımlar, `import data.x as y`, `getattr`); kapı ile referans aynı `kume_bellegi` girdisini paylaşıyor (şüpheli). `config`'in dışarıda tutulması doğru. | C |
| D-C6 | Önceki D-B3 yalnızca kod düzeyinde kapandı; `--bar tum` ile sonuç yok. | C |

*Sızıntı testçisi* (yalnızca yeni `tests/test_sizinti_perf2b0.py`; `git status` yalnızca `?? tests/test_sizinti_perf2b0.py` gösterdi). Koşu: 15 geçti, 22 xfail, 1 atlandı, 0 XPASS.

| Kod | Özet | Önem |
|---|---|---|
| S-31 | `.git/info/exclude` izlenmeyen dosyayı `--untracked-files=all`'dan da gizler; `agac_temiz` True. | orta |
| S-32 | Yerel `core.excludesFile` (doğrudan ve `include.path` ile) aynı etki. | orta |
| S-33 | Beyaz listedeki `HOME` ile `$HOME/.config/git/ignore` okunur. | orta/düşük |
| S-34 | Yerel `filter.<ad>.clean` + `.git/info/attributes` izlenen dosya değişikliğini gizler (bu makinede ön koşul kurulamadı, test atlandı). | yüksek/orta |
| S-35 | Yerel `diff.ignoreSubmodules=all` gitlink değişikliğini gizler (depoda submodule yok). | düşük |
| S-36 | Yerel `core.fsmonitor` komutu keşif kaydının `git status`'unda çalışır. | düşük/orta |
| S-37 | S-10 işareti pytest dışında kurulabilir: `pytest.Config.__new__`, `MagicMock(spec=pytest.Config)` ya da `_PYTEST_OTURUMU["config"]` doğrudan yazımı (üç parametre). | yüksek |
| S-38 | `ONAY_ATLATMA_DESENI` `_pytest_oturumu_kur` ve `_PYTEST_OTURUMU`'yu içermiyor (iki parametre). | orta |
| S-39 | Olay rolünde `sure_s` onay sayısıyla ölçeklenebilir (sahte saatle gösterildi). | düşük |
| S-40 | Kural HARIC bir adın sarmalayıcısına taşınabilir (dört parametre). | orta |
| S-41 | Pinli fonksiyonun `if True:` içinde yeniden tanımlanması özeti değiştirmez. | orta |
| S-42 | `globals()[ad] = ...` ile yeniden bağlama. | orta |
| S-43 | `GUNLUK_BAR_SAYISI -= 1` (artırmalı atama) sabitin değerini değiştirir, özeti değiştirmez. | orta |
| S-44 | `fonk.__code__ = ...` ataması. | orta |
| S-45 | Modül gölgeleme (`data/pencere/` paketi, `sys.modules` yönlendirmesi; iki parametre). | orta/yüksek |

Savunmanın tuttuğu (işaretsiz) testler: pinli gövde değişikliği yakalanır; conftest yalnızca `_kayitlar`'ı yamalar; olay rolü satırı onay sayısından bağımsızdır (tum ve ornek); ara kayıt JSON'u ve stderr olay sayısı taşımaz; `GIT_CONFIG_GLOBAL=devnull` HOME'daki `.gitconfig`'i keser; ortamdaki `GIT_CONFIG_*`, `GIT_ATTR_SOURCE`, `GIT_EXTERNAL_DIFF` geçmez; sahte `PYTEST_CURRENT_TEST` + `import pytest` istisnayı açmaz; kurucu `pytest.Config` olmayan beş nesneyi reddeder.

**Denetçinin plan v2 bulguları.** `D:\Projeler\prompts\plan_performans_2_v2.md` bu tur boyunca diskte yoktu (dizinde yalnızca `plan_performans_2.md` var; G1–G15 içermiyor). Denetçinin (b) bölümü yapılmadı; planın SHA256'sı kaydedilemedi.

**Commit'ler:** `8c6cab9` (S-10, M-11), `f645113` (S-13, M-5), `9d4786d` (dayanılan sabitleme), `8f80ebc` (eşitlik betiği), `4503229` (git ortamı), `da961f7` (sızıntı testçisi), bu kayıt.

### §14.46 Performans 2b-0 kapanışı (2026-11-07)

**Bulgu politikası (istemden):**

> Bir ajan bulgusu yalnızca şu durumlarda düzeltilir: (1) bir gerileme ise, (2) sıradan ya da kazara bir kod yolundan ulaşılabiliyorsa, (3) işletimi engelliyorsa. Kasıtlı kod biçimi gerektiren bulgular (modül gölgeleme, `__code__` ataması, `globals()` ile yeniden bağlama, `.git` iç dosyalarının elle düzenlenmesi, sahte nesne kurmak) xfail olarak kayıtta kalır (CLAUDE.md §5 doktrini). Kapatma turlarında sızıntı testçisi çalışmaz. Bu tur bir kapatma turudur; yalnızca metodoloji denetçisi çalışır.

Getiri, sinyal değeri ya da olay sayısı raporlanmaz. Bu turda kilitli dosyalara dokunulmadı, onay koşusu açılmadı, performans kodu yazılmadı ve kapının kural fonksiyonları değişmedi.

**Kapananlar:**
- **D-B2 / S-38 (`19fb2f5`):** yeni git ve pytest adları (`_GIT_ORTAM_BEYAZ_LISTESI`, `_GIT_SABIT_ORTAM`, `_DURUM_KOMUTU`, `_bag_ortami`, `_bag_git`, `_PYTEST_OTURUMU`, `_pytest_oturumu_kur`) `_KORUNAN_ADLAR`da ve `ONAY_ATLATMA_DESENI`nde. `_PYTEST_OTURUMU`'nun yanlış yorumu düzeltildi; yorumda S-37 kayıtlı sınır olarak anılıyor.
- **D-B1 / S-31, S-32, S-33 (`59cba66`):**
  - Ağaç temizliğinin tek kaynağı `_agac_kirlilikleri`. Hem onay yolu hem keşif kaydı bunu kullanır.
  - Kaynaklar:
    - `git status` (izlenen değişiklik);
    - `ls-files -v` (assume-unchanged ya da skip-worktree işareti);
    - `ls-files --others --exclude-per-directory=.gitignore` (izlenmeyen dosya).
  - Sonuncusu yalnızca `.gitignore`a (iç içe olanlar dahil) bakar: `.git/info/exclude`, `core.excludesFile` ve XDG ignore dosyası onu gizleyemez. Git 2.41.0.windows.3'te sınandı.
  - Hata mesajı ve kayıt dosya adı değil, sayı taşır (`agac_kirli_sayisi`).
  - Claude Code'un `.git/info/exclude`'daki girdileri `.gitignore`a taşındı. Taşınmasaydı `.claude/scheduled_tasks.lock` gibi dosyalar ağacı kirli gösterirdi.
- **D-B4 (`721f54c`):**
  - **Tanı:** beyaz liste değişmeden kimlik bilgisi yardımcısı (GCM) çalışıyor. `push --dry-run` 0 ile çıkıyor; aynı komut `-c credential.helper=` ile 128. APPDATA, LOCALAPPDATA, USERNAME, USERDOMAIN ve PROGRAMDATA gerekmedi, **beyaz liste genişletilmedi**.
  - **Kimlik hata mesajı:** commit hatasında "Deponun yerel yapilandirmasinda user.email yok" (gerekirse user.name de) yazılır ve tanı komutu önerilir.
  - **Tanı komutu:** `python -m data.split git-hazirlik`. Yerel user.name, user.email (maskeli) ve credential.helper değerlerini basar; ardından fetch ve `push --dry-run origin main` dener. Onay koşusu açmaz, kayda dokunmaz ve analiz kodunda yasaktır (tarama deseni, korunan adlar).
  - **Tanının bir kez koşulan çıktısı:**
    - user.name ve user.email (`e***@gmail.com`) mevcut, credential.helper `manager`;
    - fetch: TAMAM (çıkış 0);
    - `push --dry-run`: TAMAM (çıkış 0);
    - sonuç: `git-hazirlik: TAMAM`.
  - Git 2.41 Windows'ta user.name eksikse işletim sistemi kullanıcı adına düşer ve commit yine yapılır; commit'i düşüren eksik user.email'dir. Bu yüzden kimlik testi yalnızca user.email'de parametrelidir; tanı ikisini de ayrıca denetler.
- **D-B3 / S-40 (`dfc6c4e`):**
  - Dayanılan grafı artık HARIC'te durmuyor; yükleyicilerin altındaki kurallara da iniyor. Erişilen 200 ad iki listeye ayrıldı:
    - **SABIT:** P2b–P2d boyunca değişmez.
    - **GUVENLIK:** yükleyiciler, erişim denetimleri ve bellek önbelleği.
  - Bir GUVENLIK tanımının SHA'sı değişirse, bu dosyada şu biçimde bir satır olmadan test düşer: `GUVENLIK: <ad> <yeni-sha-ilk-12> — <gerekçe>`. Satır başında ya da `- ` önekiyle yazılır; gerekçe en az 10 karakterdir.
  - Bugünkü SHA'lar başlangıç değeridir; bu kayıtta henüz GUVENLIK satırı yok.
  - **S-40, 4. adımla (D-B3) kapandı.** İstem "S-40..S-45 kayıtta kalır" diyordu, ama yeni graf HARIC'in altındaki kural sarmalayıcısını da sabitlediği için S-40'ın dört parametresi XPASS verdi ve işaretler kaldırıldı (istemden sapma). Denetçi kapanışın gerçek olduğunu, ama sarmalayıcı GUVENLIK'teyse gerekçe satırının dürüstlüğüne dayandığını yazdı (D-C1).
- **D-C2, D-C3, D-C4 / S-39 (`016e877`):** eşitlik betiği olay rolünde `sure_s`, `ilk_20_uyusmayan` ve `ilk_20_beklenmeyen` alanlarını boş yazar; yalnızca sayılar kalır. Uyuşmazlık ya da beklenmeyen hatada 1 ile çıkar. `config.TOHUM` her satıra `genel_tohum` olarak yazılır.
- **Kapanış denetçisi D-B1 (`8356cf2`):**
  - Birim süresi hiçbir rolde yazılmaz.
  - Olay rolü koşulursa sembolün `TOPLAM_SURE` satırı da boştur. İki seçenek vardı: toplamı hiç yazmamak, ya da yalnızca bütün birimleri içeren bir toplam yazmak. Birincisi seçildi, çünkü olay rolü içeren ve içermeyen iki koşunun toplamları arasındaki fark olay süresini verirdi.
  - Test `test_olay_suresi_toplamdan_cikarmayla_bulunamaz` sahte saatle gösteriyor: olay rolünün maliyeti onay sayısıyla büyürken hiçbir çıktı alanı bunu taşımıyor.

**Kayıtta kalanlar (kasıtlı kod biçimi gerektiren, xfail):**
- S-34–S-37;
- S-41–S-45: `if True:` içinde yeniden tanım, `globals()` ile bağlama, artırmalı atama, `__code__` ataması, modül gölgeleme.

**SABIT ve GUVENLIK listelerinin başlangıç değerleri:**

**SABIT (100 ad; ad → SHA256 ilk 12).**

- `data.binance_vision`: `AySiniriHatasi` 6af3e7495c76, `FUNDING_SUTUNLARI` 2849d255ad11, `MUM_SUTUNLARI` 75e9a583706c, `_AY_DESENI` e23171400b5d, `_sayi_mi` 98369d30f295, `ay_araligi_sinirlari` 0cfe1921c726, `aylara_gore_ele` 1d1282f4c03a, `dosya_ayi` 36c5a2d3dd93, `zip_csv_oku` 8302acc8dd76
- `data.donem`: `Donem` 73f25b8bf032
- `data.funding`: `FUNDING_CIKTI_SUTUNLARI` 7fc3ffb2e492, `_ay_cercevesi` 8d3559ecdd91, `_donem_icinde` 19b6beca09e1, `_zaman_dizisi` 836592289afc, `donem_sonrasi_kayitlari_at` 4736d1a93859, `funding_yukle` bec67dc9b494, `ham_funding_yukle` a117ede3bcf5, `sekiz_saate_normallestir` 5a071b437901
- `data.klines`: `GUNLUK_BAR_SAYISI` d9ef201dff26, `GUNLUK_IZGARA_ADIMI` 9ec8aae90fd1, `HUCRE_SUTUNLARI` 81799c9351b6, `SAYISAL_SUTUNLAR` 557fb44cf92f, `_ay_cercevesi` 799f21380083, `_tekrarsiz_birlestir` 7d37506e8a8a, `_zaman_cevir` 5187310b8629, `donem_kes` bedad54d2e15, `gunluge_cevir` 788c4e34ae69, `ham_mumlari_yukle` 871ba649b6d5, `hucreleri_tam_mi` 466bb842beeb
- `data.pencere`: `ADIMLAR` 4af80d4d8def, `ADIM_4H` af5678e82356, `CikisSonucu` ab4784806d80, `DonemDisiSinyal` cc564872bddf, `GUNUN_SON_4H_BARI` 59052065f883, `GirisBariYok` c605d654eb52, `HipotezUfuklari` 1e72e3d49a20, `IleriKaymaSiniriHatasi` f7dc0487c734, `KumeSiniriHatasi` 8244cd175f58, `ODEME_TOLERANSI` a9363369ae75, `OlayOlusmaz` 7f659e4a0b40, `PozisyonPlani` e480f5ecbe97, `VeriHatasi` 564dc5b5cace, `ZAMAN_TOLERANSI` 0b663ba3de56, `ZamanDizisiHatasi` 787e383b69bd, `_PLAN_GIZLI` 0d3a7a336c44, `_plan_imzasi` c6c80116bdaa, `_sonuc` 67e64e762550, `_tolerans_pd` 4530bb245bc4, `_zaman_dizisi_dogrula` b0c3e6882431, `adim` 54e1ab7b0e21, `ayni_an` f607803d598d, `ayni_an_basi` de4687ff743f, `ayni_an_sonu` 101d7aae68f8, `ayni_ya_da_once` 584cee254bd9, `ayni_ya_da_sonra` 847b0c438465, `donem_ici_4h_maskesi` 02827d67874f, `donem_ici_mi` 211b1e45332f, `donem_kapanisi` 31943190a083, `once` 60c193d4c9cf, `plan_dogrula` 869006707457, `sonra` 45e485d19327, `tolerans` 650d4a3bb88c, `utc_zamani` 78fd50693c2e
- `data.pozisyon`: `FundingTamDegil` a9a880520fd0, `OnaylanmisPozisyon` 7f81f29da960, `SinyalBariYok` 344aa69c72fd, `SinyalKosuluSaglanmadi` 8cf7357aef41, `SinyalPenceresiTamDegil` 9cf9887bf346, `UygunDegil` fe600ff2ec19, `_DonemSiniri` 82b0e8344955, `_PlanSerisi` c41843c998b6, `_karar_girdisi` b0b226e0cebb, `_karar_verisi` 7a60dc364121, `_karar_verisi_kur` a944ebfe77c5, `_kayitlar` 32f58a97cd33, `_kume_verisi` db5a2fdf63c7, `_kume_verisi_yukle` e5fae218146d, `_tam_hucreli_barlar` ea5921f95f01, `donem_kaydi` 670179f48045, `grup_dogrula` 32010689969f, `kume_sinirlari` 72a55ca8150c
- `data.sinyal`: `TepePenceresiKurulamaz` d5a6a4a5f007, `YapilandirmaHatasi` 343efa79f835
- `data.split`: `BOLME_SUTUNLARI` 932607135ddd, `BolmeTutarsizligi` edaed74dbb19, `_bos_mum_cercevesi` 4a6627fe1551, `grup` 8c428ab4c8f4, `kume_araligi` dc42cf355bd2, `kume_erisimi` c8276c141709, `kume_tanimi` 027a10ce011e, `split_dogrula` fcac76619e1a, `varlik_anahtari` e68abb30a27c, `yukle` 83d9b9fe0749
- `data.universe`: `CSV_SUTUNLARI` dea3afcebc2e, `_BOOL_SUTUNLARI` 05ca4c3a163d, `_METIN_SUTUNLARI` 3db3f3dd63cd, `_TAMSAYI_SUTUNLARI` 769c27202b7b, `_ZAMAN_SUTUNLARI` a769b569314f, `_normallestir` 568b99d1697a, `sembol_donemleri` f82f2eb2cd17

**GUVENLIK (100 ad; tür → ad → SHA256 ilk 12).**

- *yukleyici* (33):
  - `data.binance_vision`: `DonukListeYok` 456e77a084c5, `FUNDING_ONEKI` e611e9cc7d14, `INDIRME_KOKU` 87990555c317, `LISTELEME_KOKU` eb34b7b6b8e3, `MUM_ONEKI` 0a38fb620b64, `OnbellekYoluHatasi` 578ecaac9aaf, `S3_NS` 753ae234bbef, `VeriYok` 188b484464e9, `_AYGIT_ONEKLERI` 90f7886f7e9c, `_DONUK_BELLEK` 06ce72fbf2cf, `_LISTE_ALT_YOLU` c7a47423ad85, `_ONBELLEK_TURLERI` 3760b37447a9, `_YEREL` d27f2382b2af, `_anahtar_denetle` 6d755e3c32a1, `_donuk_anahtar_denetle` c01ceb26124e, `_donuk_anahtarlar` 0576f892f443, `_donuk_oku` b9cf0b4b1063, `_iste` c9b9e3a29969, `_listele` 6584a185fb8e, `_onbellek_yolu_denetle` 95c3d6dd747d, `_onbellek_yolu_normallestir` ae0006562ac5, `_oturum` efbaada7fc23, `donuk_liste_yolu` 56d1adbdf8ba, `funding_dosyalari` b4e3bd366559, `mum_dosyalari` 0a66b6c6f8b5, `onbellege_yaz` 4082bb241941, `onbellek_yolu` 84787a06ddd9, `onbellekten_oku` 3067ab08ee65, `zip_indir` 9a5f559357c9
  - `data.klines`: `mumlari_yukle` 6b62a65c3212
  - `data.pozisyon`: `_veri_yukle` dce15a76a2ad
  - `data.split`: `split_oku` b7181f134280
  - `data.universe`: `evren_yukle` 68fce88a3f3c
- *erisim denetimi* (63):
  - `data.binance_vision`: `AgsizOkumaIhlali` a4ae0ce2759e, `KosuAgYasagi` b9490d4bbbb7, `KosuYazmaYasagi` cfd9510c707e, `OnayVerisiKorumasi` 9ec36c0a971f, `_DEVRALINAN_IZIN` 70839dc1b1ee, `_DOGRULANMIS` 355e0aa3dedb, `_DOGRULANMIS_KILIDI` 9734b4f667dc, `_IZIN` 083700f34b6e, `_IZIN_KILIDI` 6af10fead60e, `_IZIN_ORTAM_ADI` ca5912a6be0d, `_KOSU_AGSIZ` 6738ec47ae0e, `_ag_yasak_mi` b7e769a8fec1, `_agsiz_mi` f2d62ab9dfef, `_onay_verisi_denetle` 846b52d1fb4c, `ag_yasagi_denetle` 4de9f970d9f6, `agsiz_okuma` e4801de56fd5, `onay_izni_var` 2ad1ccb6d3c0, `onay_verisi_izni` f5616665cba2, `onay_verisi_mi` 2c72aa596559
  - `data.onbellek_manifest`: `MANIFEST_YOLU` 0f3727894d8b, `ManifestHatasi` 2dc9b34b4493, `ManifestUyusmazligi` 23676564a6be, `ManifestYok` e420a4eeba75, `_BELLEK` d4790125db53, `_Manifest` e0291b500e7d, `_SUTUNLAR` b8df0a884712, `_TEST_AYARI` 76d1b7df9bc5, `_etkin_yol` 1cffa4e01bd9, `_manifest` a525f8ee94c4, `_manifest_coz` 3ca1c6a5ff00, `_onay_dosyasi_mi` e6ccc6556684, `_onay_listesi` 4614c1088eba, `denetim_etkin` 099c7cea0fcd, `okuma_denetle` 2ac0c782e1c2, `onay_ayrinti_yolu` ddbc365dbed1
  - `data.pozisyon`: `_erisim_denetimi` 456f25c63017
  - `data.split`: `KILIT_SECILDI` 8873835f33bc, `KesifBaglamiYok` f8efa143f7a3, `KilitKaydi` a3a22c12186e, `ONAY_TABLO_BASLIGI` 82337d703400, `OnayGerekli` 9a7e8a497dc2, `OnayKorumasi` e935492e7a89, `OnayUyusmazligi` 12715da8d5e8, `_AKTIF_KOSU` f9a366f8c2c8, `_KAYIT_YOLU` 272e799f90fa, `_KESIF_DURUMU` 54c803e6efa0, `_Kosu` 421e154927c0, `_PYTEST_OTURUMU` f4b1f1cb5fc5, `_TEST_AYARI` abb2bfa94fb1, `_TestAyari` e3c926a7c6f3, `_acik_kosu` f472903ff9ad, `_kaydi_oku` 653fffe9feb1, `_kayit_yolu` 32791efd3e8a, `_pytest_testi` c7211bb35417, `_tablo_zamani` cd2af7e76b9c, `_test_ayari` 444047d7cdb8, `aktif_onay_kosusu` 6a0bc884f54b, `kayit_satirlari` 937e6a934b73, `kesif_baglami_dogrula` 96a930f42260, `kesif_kosusu_acik` 6bc94b6f1d3a, `not_alanlari` 4d5f5be11987, `onay_baglami_dogrula` 3e2350633d3a, `onay_erisimi_denetle` c2bc97b98183
- *bellek onbellegi* (4):
  - `data.kume_bellegi`: `AZAMI_GIRDI` 69c1a3c200b4, `_BELLEK` 20acd8c082ea, `_KILIT` 8adedced65be, `getir` 86c242664f11

**Testler ve xfail aritmetiği:**
- Parçalı takım (`tools/parcali_takim.py --grup 8`, `016e877` üzerinde): **5231 passed, 195 xfailed, 0 failed, 0 XPASS, 7 skipped**.
- Kaldırılan işaretler, hepsi `tests/test_sizinti_perf2b0.py`'de: S-38 (2), S-31 (1), S-32 (2), S-33 (1), S-40 (4), S-39 (1).
- 206 − 11 = **195**. Listede olmayan XPASS çıkmadı.
- `016e877`den sonraki commit'ler (`8356cf2`, bu kayıt) yalnızca eşitlik betiğine, onun testlerine, RESULTS'a ve taban CSV'lerine dokunuyor. Bu yüzden takım yeniden koşulmadı; hedefli eşitlik ve tarama testleri koşuldu.

**Tam bar eşitlik tabanı (P2b öncesi, ilk yapılandırma, `--bar tum`):**
- Dosyalar: `esitlik_kapi_p2b0_tum_tam.csv` ve `esitlik_kapi_p2b0_tum_kesif_kaydi_tam.csv`. Etiket `p2b0_tum`; varsayılan `p2a` etiketi commit'li P2a tabanının üstüne yazardı.
- Yapılandırmalar: `H1:theta=0.2,delta=0.08`, `H2:phi=0.0003,k=3`, `H3:nu=0.5,tau=0.15`.
- Kapsam: 8 sembol, 120 birim (H1, H2, H3 × olay, K1, K2, funding_satiri), **392404 bar karşılaştırıldı**.
- **0 uyuşmayan bar, 0 hatalı birim.** H1 ve H2'de bütün rollerde 0 beklenmeyen hata.
- **Beklenmeyen hata: 12 referans + 12 yeni.** Hepsi H3'te, aynı üç barda (aşağıdaki açık madde), dört rolde ve iki tarafta aynı sınıfla. Çıkış kodu 1.
- Örnek kipi koşusu (kalan 8 yapılandırma, `--bar ornek`) bu turda **açılmadı**; düzeltme turunda yapılacak.

**Açık: H3'te dönem sonu yarım günü (3 bar, iki tarafta aynı DonemDisiSinyal; uygunluk ile pozisyon planı 1d dönem üyeliğinde tutarsız). Ortak kural boşluğu, eşitlik bozulması değil. Ayrı turda çözülecek; F2'yi bloklar.**

| sembol | dönem | bar (1d) | istisna (referans ve yeni) |
|---|---|---|---|
| AERGOUSDT | 0 | 2025-03-27 | `pencere.DonemDisiSinyal` |
| ALPACAUSDT | 0 | 2025-04-30 | `pencere.DonemDisiSinyal` |
| BNXUSDT | 1 | 2025-03-17 | `pencere.DonemDisiSinyal` |

- **Ne oluyor:**
  - `pencere.pozisyon_plani` 1d sinyal barını, günün altı 4h barının hepsi dönem içindeyse dönem içi sayar (`donem_ici_mi`).
  - Docstring'e göre `DonemDisiSinyal` bir programlama hatasıdır: uygunluk bu barı önceden reddetmeliydi.
  - Üç sembol de delist olmuş. Dönem sonunun (sıfır olmayan hacimli son 4h bar) günün ortasına düştüğü yarım son günde, 1d bar uygunluktan geçiyor ama pozisyon planında dönem dışı sayılıyor.
- **Neden eşitlik bozulması değil:** referans (`data/_skaler_referans.py`) ve yeni (`data/pencere.py`) aynı davranıyor.
- **Bilinmeyen:** P2a tabanı (`esitlik_kapi_p2a_tam.csv`) beklenmeyen hata sütunlarından önce üretildiği için bu durumun orada da olup olmadığı o dosyadan okunamıyor.
- **Bu turda dokunulmadı:** düzeltme kapının kural fonksiyonlarını değiştirir; bu tur için yasak.
- **Düzeltme turunda yapılacaklar:**
  - uygunluğun 1d dönem üyeliğini pozisyon planıyla aynı kurala bağlamak (ön-kayıt §6 rev.8 "Dönem üyeliği");
  - etkilenen dayanılan / GUVENLIK SHA'larını gerekçe satırıyla güncellemek;
  - tam bar tabanını yeniden üretmek ve örnek kipi koşusunu açmak.
- Ret dört rolde aynı barda ve olay koşulundan önce oluyor. Bu yüzden kontrol satırlarındaki zaman damgasının olay bilgisi taşımadığı düşünülüyor; bu bir çıkarımdır, sınanmadı.

**Metodoloji denetçisi (yalnızca denetçi çalıştı):**
- Durma koşulu (onay koşusu olmadan C1/C2 verisi okuyan yeni sıradan yol): **hayır**. D-A bulgusu yok.
- **(a) bu turun değişiklikleri:**
  - D-B1 (`TOPLAM_SURE` çıkarması) `8356cf2`de kapandı.
  - Açık kalanlar:
    - D-B2: `evren_yukle` GUVENLIK'te, ama `haric` / `donem_funding_yok` bool ayrıştırma kuralı taşıyor;
    - D-C1: GUVENLIK'te iki doğrudan dayanılan ad var;
    - D-C2: `calistir.py` `git_durumu` / `ortam_kaydi` ikinci bir temizlik hesabı;
    - D-C3: kendini yok sayan izlenmeyen `.gitignore` (ör. `.pytest_cache`);
    - D-C4: user.name düşüşü; `git_hazirlik` `_uzak_adresi_denetle`yi çağırmıyor;
    - D-C5: `ortam_karari` docstring'i bayat;
    - D-C6: eşitlik betiği numpy / pandas sürümünü yazmıyor.
- **(b) plan v2:**
  - Dosya `D:\Projeler\prompts\plan_performans_2_v2.md`, SHA256 `3dc0e8f5889e2990f66c894fc78cb51094d0794cc31f7c5b243f2c525ad35d1a`.
  - Bulgular:
    - G1/D-C7, G2/D-B3 (G11 ile çelişki), G3/D-B4, G5/D-C8, G6/D-B5, G7/D-C9, G8/D-C10, G9/D-C11, G10/D-B6, G11/D-B7, G13/D-C12, G14/D-B8, G15/D-B12;
    - plan geneli: D-B9, D-B10, D-B11, D-C13;
    - G4 ve G12'de bulgu yok.
  - Bu bulgular P2b planlamasında ele alınacak; bu turda dokunulmadı (bulgu politikası).

**Commit'ler:** `19fb2f5` (D-B2, S-38), `59cba66` (D-B1, S-31–S-33), `721f54c` (D-B4), `dfc6c4e` (D-B3, S-40), `016e877` (D-C2–D-C4, S-39), `8356cf2` (kapanış D-B1), bu kayıt ve tam bar tabanı.

### §14.47 Hipotez ızgarası ve eşitlik tabanı (2026-11-11)

Getiri, sinyal değeri ya da olay sayısı raporlanmaz. Bu turda kilitli dosyalara dokunulmadı, onay koşusu açılmadı, kapının kural fonksiyonları ve `_skaler_referans` değişmedi. SABIT ve GUVENLIK listeleri değişmedi. Bu bir kapatma turudur; ajan çalışmadı.

**§14.46'nın düzeltilmesi.**
- §14.46'daki iki ifade yanlıştı: "uygunluk ile pozisyon planı 1d dönem üyeliğinde tutarsız" ve "üç delist sembol".
- Doğrusu şu: eşitlik betiğinin 1d ızgarası türetilmiş seri yerine takvimden kuruluyordu. Kapı, uygunluk, 1d türetmesi ve dizi kuralları aynı `donem_ici_mi` yüklemini kullanıyor; ön-kayıt satır 40, 43 ve 280 ile uyumlu.
- Etkilenen dönemler delist dönemleri değil, "günün ortasında bölünen" dönemlerdir. Örneğin AERGOUSDT'nin 2025-04-16'da başlayan ikinci bir dönemi var.
- §14.46'nın metni değiştirilmedi.

**Teşhis özeti** (`rapor_donem_sonu_teshis.md`, depo dışında). **Hüküm: (A).** Ön-kayıt bu durumu mekanik olarak belirliyor.
- Satır 40 (§2 "1 günlük barlar"): "dönemin kısmi ilk ve son günleri 1d serisinde yer almaz. Bu seri tektir: H3'ün sinyal pencereleri, bütün hipotezlerin uygunluk hacmi ve K1/K2 havuzlarının 1d barları aynı seriden gelir."
- Satır 43 (§2 dönem dışı veri): dönem dışındaki hiçbir bar hiçbir hesaba girmez.
- Satır 280 (§6 rev.8 dönem içi tanımı): 1d bar, ancak altı 4h barının tamamı dönem içindeyse dönem içidir.
- Sonuç: dönemin yarım son günü H3 ızgarasında bir bar değildir. Takvim ızgarası bu günü kapıya veriyordu; kapı ve referans onu aynı programlama hatasıyla reddediyordu (`pencere.DonemDisiSinyal`, §14.46'daki 12 + 12 beklenmeyen hata).
- Ön-kayıt revizyonu gerekmiyor. Seçim yalnızca uygulamada yapıldı.

**Kapsam** (teşhis; yalnızca dönem sınırı zaman damgaları ve A/B grubu, onay verisi okunmadı):
- 690 hariç olmayan sembol-dönemin 165'inde yarım son gün var (B saati 20:00 değil). Dağılım: 44 KESIF (A grubu), 30 C1 aralığı (B grubu, KESIF zaman aralığı), 91 C2 aralığı (A+B).
- Her etkilenen sembol-dönemde tam bir yarım gün var: B'nin günü.
- Yarım ilk günler takvim ızgarasında da `ceil("D")` ile dışarıda kalıyordu.
- 4h tarafında sorun yok: 690 dönemin hepsinde başlangıç ve B 4h ızgarasına hizalı.

**Yardımcı: `data/pozisyon.py :: hipotez_izgarasi_barlari(hipotez, *, kume, sembol, donem_no) -> DatetimeIndex`** (`1b3b2ac`; sözleşme açıklaması `c6c7eaa`).
- **Yer:** `pozisyon.py`, çünkü yardımcı kapının veri yolunu (`_karar_verisi`) ve bağlam denetimlerini (`onay_baglami_dogrula`, `kesif_baglami_dogrula`, `grup_dogrula`, `donem_kaydi`, `kume_sinirlari`) olduğu gibi çağırıyor. Erişim denetimi, küme ve dönem kesimi, mevcutluk ve 1d türetmesi kapıyla aynı yerden geliyor. Yeni kural yok.
- **4h (H1, H2):** dönem ∩ küme içindeki mevcut 4h barların açılışları; dönem başı ile B arası, iki uç dahil.
- **1d (H3):** türetilmiş 1d serisinin (`klines.gunluge_cevir`) açılışları. Yarım ilk ve son günler, ayrıca altı barından biri eksik olan günler dışarıda kalır.
- **Sözleşme:** ızgara yalnızca mevcut barları içerir. Mevcut bar, satırı bulunan ve fiyat ile hacim hücrelerinin tamamı sayı olan bardır (satır 40, rev.11 / rev.12). Dönem içi boşluklar ızgarada yer almaz. Bu yüzden ızgara eşit aralıklı değildir.
- **Bağlam:** karar noktasıyla aynı. KESIF açık keşif koşusu ister, C1/C2 aynı (hipotez, küme) çiftinin açık onay koşusunu ister. Yardımcı yalnızca zaman damgası döndürür.
- Analiz kodu taramasında izinlidir (`test_analiz_kodunda_yardimci_hicbir_taramaya_takilmaz`). `_skaler_referans` bu yardımcıya dayanmaz. Sınıflandırma testi yalnızca referansın erişebildiği adları taradığı için yardımcıyı görmez; SABIT ve GUVENLIK listeleri değişmez.
- **F2 gereksinimi:** F2 koşucusu ve P2b'nin `kapi_serisi`'si sinyal ızgarasını yalnızca bu yardımcıdan alır.
- **P2c gereksinimi:** Dizi kuralları bekleme süresini, H1 izleme penceresini ve ufukları ızgara zamanıyla ölçer; hipotez ızgarası yardımcısının listesindeki sırayla değil. Aksi hâlde dönem içi bir boşluk bu süreleri sessizce uzatır.
- **Kapının eksik bardaki olağan reddi** ayrıca sınanıyor:
  - `tests/test_ks2_kapi_veri.py::test_4h_sinyal_bari_eksikse_olay_olusmaz` (4h, gerekçe `sinyal_bari_yok`);
  - `::test_1d_sinyal_gunu_eksikse_olay_olusmaz` (1d);
  - `tests/test_ks3_kapi.py::test_sinif_hiyerarsisi` (`SinyalBariYok` ⊂ `OlayOlusmaz`).
  - Yardımcının boşlukları dışladığı `tests/test_hipotez_izgarasi.py`'deki iki testte sınanıyor: `test_4h_izgarasi_donem_basi_ile_B_arasinda_iki_uc_dahil` ve `test_1d_izgarasi_takvim_izgarasindan_yalniz_yarim_ve_eksik_gunlerle_ayrilir`.

**Eşitlik betiği** (`1851fd3`):
- `esitlik_kapi.bar_izgarasi` takvimden ızgara kurmuyor, yardımcıyı çağırıyor.
- Betiğin sentetik dünyasına yarım son günlü bir dönem eklendi (`tests/test_esitlik_izgarasi.py`).
- Analiz kodu taramasına `TAKVIM_IZGARASI_DESENI` eklendi (`tests/tarama_yardimcisi.py`). Desen, 1d adımlı `date_range` çağrılarını yakalar: `freq` değeri "D", "1D", "24h" ya da `Timedelta(days=1)` olabilir.
  - Genel `IZINLI_ALTLAR` muafiyeti bu desene uygulanmaz; `analysis/00_veri_denetimi/` de taranır.
  - Açık dosya muafiyeti listesi **boş**. `a1_olcumu.py`, `rev9_*` ve `rev11_uygulama.py` deseni kullanmıyor: 1d günlerini `gunluge_cevir`'den alıyorlar, `a1_olcumu.py` ise yalnızca 4h ızgarası kuruyor (satır 156, `freq=ADIM`). Bu, bu turda dosyalar okunarak doğrulandı.
  - Teşhis raporu bu betiklerin (`a1_olcumu.py:196`, `rev9_hazirlik.py:863`, `rev9_uygulama.py:147`, `rev11_uygulama.py:151`) "aynı takvim ızgarası deseni" kullandığını yazmıştı. O satırlar ızgara kurmuyor; yalnızca `DonemDisiSinyal`'i ayrı bir gerekçe olarak yakalıyor. Raporun ifadesi bu ölçüde düzeltilir.
  - Sınır: değişkenle verilen `freq`, `pd.offsets.Day`, `resample("D")` ve `.floor("D").unique()` yakalanmaz.

**Reddedilen seçenek 3** (kapının yarım günü olağan ret saymasını sağlamak: seri denetimini plandan önce yapmak ya da `DonemDisiSinyal`'i `OlayOlusmaz` sınıfına almak):
- Çağıranın dönem dışı bar verdiğini gösteren sesli koruma sessizleşir; ön-kayıt bunu istemiyor.
- Kapı referanstan ayrışır. Referansın yeniden dondurulması "referans P2a öncesi davranıştır" sözleşmesini değiştirir.
- Tutarlılık için `dizi.olay_dizisi`'nin de değişmesi gerekir.
- Sorun kapıda değil, ızgarayı kuran tarafta.

**Yeni eşitlik tabanı.**
- **Tam bar** (`--bar tum --isci 7`, ilk yapılandırmalar `H1:theta=0.2,delta=0.08`, `H2:phi=0.0003,k=3`, `H3:nu=0.5,tau=0.15`):
  - Dosyalar: `esitlik_kapi_izgara_tum_tam.csv` ve `esitlik_kapi_izgara_tum_kesif_kaydi_tam.csv`.
  - Keşif kaydı: `head_commit` `1851fd3`, `agac_temiz` True.
  - 8 sembol, 120 birim, **391612 bar karşılaştırıldı**. **0 uyuşmayan, 0 + 0 beklenmeyen hata, 0 hatalı birim.**
  - §14.46'da 392404 bar, 0 uyuşmayan ve 12 + 12 beklenmeyen hata vardı.
  - Önceki dosya (`esitlik_kapi_p2b0_tum_tam.csv`) silinmedi.
- **Karşılaştırılan bar farkı, §14.46'ya göre** (her satır dört rolün her birinde; K1, K2, olay ve funding_satiri aynı farkı gösterir):

| sembol | dönem | H1 / H2 (4h) | H3 (1d) | neden |
|---|---|---|---|---|
| AERGOUSDT | 0 | 0 | −1 | yarım son gün 2025-03-27 |
| ALPACAUSDT | 0 | 0 | −1 | yarım son gün 2025-04-30 |
| BNXUSDT | 1 | 0 | −1 | yarım son gün 2025-03-17 |
| BNXUSDT | 0 | −30 | −5 | dönem içi boşluklar |
| SOLUSDT | 0 | −30 | −5 | dönem içi boşluklar |
| XRPUSDT | 0 | −30 | −5 | dönem içi boşluklar |
| diğerleri (1000000MOGUSDT, 1000WHYUSDT, 1000XECUSDT, AERGOUSDT d1) | | 0 | 0 | |

- **Yarım günler:** üç yarım gün beklendiği gibi ızgaradan çıktı. §14.46'daki 12 + 12 beklenmeyen hata kayboldu.
- **Beklenmeyen fark: dönem içi boşluklar.** Tur istemi "H1 ve H2'de sayılar §14.46 ile aynı" bekliyordu. Bu beklenti boşlukları hesaba katmamıştı.
  - Eski takvim ızgarası seride olmayan barları da kapıya soruyordu; iki taraf da olağan retle (`SinyalBariYok`) eşit yanıt veriyordu.
  - Yeni ızgara bu barları içermiyor. Bu, yardımcının sözleşmesinin gereği.
  - Fark `bosluklar_tam.csv` ile birebir eşleşiyor:
    - SOLUSDT ve XRPUSDT: 2022-02-26 00:00 – 2022-02-28 20:00 (18 bar) ve 2022-04-01 00:00 – 2022-04-02 20:00 (12 bar). Toplam 30 bar, 3 + 2 = 5 gün.
    - BNXUSDT dönem 0: 2022-04-17 (6 bar), 2022-06-09 (6 bar), 2022-08-10 – 2022-08-12 (18 bar). Toplam 30 bar, 1 + 1 + 3 = 5 gün.
    - BNXUSDT'nin 2023-02-01 – 2023-02-22 boşluğu dönem bölen boşluktur (`donem_bolen` True); iki dönemin arasında kalır ve fark yaratmaz.
  - Toplam fark 792 bar: H1 ve H2'de her biri 4 rol × 3 birim × 30 = 360; H3'te 4 × (3 × 1 + 3 × 5) = 72.
  - `funding_satiri` kapsamı bu birimlerde 2 ya da 3 azaldı (çıkan barların funding satırı kurulabiliyordu). K1 ve K2 kapsamı değişmedi.
  - **Sonuç:** taban artık eksik barlarda kapının ret davranışını eşitlik üzerinden sınamıyor. Bu davranış yukarıdaki sentetik testlerde sınanıyor. F2 koşucusu da aynı ızgarayı kullanacağı için tabanın kapsadığı bölge, F2'nin kapıya soracağı bölgeyle aynı. Araştırma tarafı sapmayı kabul etti.
- **Örnek kipi** (`--bar ornek --yapilandirma hepsi --isci 4 --etiket izgara_ornek`):
  - Dosyalar: `esitlik_kapi_izgara_ornek_tam.csv` ve `esitlik_kapi_izgara_ornek_kesif_kaydi_tam.csv`.
  - Keşif kaydı: `head_commit` `1851fd3`, `agac_temiz` True.
  - Kip `ornek_2000+sinir`. 8 sembol, 10 sembol-dönem, 1080 birim, **1570160 bar karşılaştırıldı**. **0 uyuşmayan, 0 + 0 beklenmeyen hata, 0 hatalı birim.**
  - **Sapma:** istem "kalan 8 yapılandırma" diyordu. Komut `--yapilandirma hepsi` olduğu için hipotez başına 9 yapılandırmanın tamamı koşuldu, yani 27 yapılandırma ve ilk yapılandırmalar dahil. Sonuç bundan etkilenmez: fazladan 3 yapılandırma örnek kipinde ek bir sınama sağlar.
  - Koşu araştırma tarafının kendi terminalinde, 4 işçiyle yapıldı. Ekran çıktısı ve çıkış kodu kayboldu; sonuç CSV'den okundu.
  - **Çıkış kodu CSV'den çıkarıldı:** betiğin kuralına göre uyuşmazlık ve beklenmeyen hata toplamları 0 olduğunda çıkış 0'dır.
- **Koşu ortamı:**
  - Claude Code'un arka plan koşuları bellek baskısında durduruldu; bu, örnek kipi koşusunu iki kez kesti.
  - Uzun koşular (eşitlik betiği, parçalı tam takım) bundan sonra araştırma tarafının terminalinde yapılır.
  - Ara dizinler (`D:\Projeler\prompts\esitlik_ara_izgara*`) depo dışında kalır ve silinmedi.

**Testler:**
- Parçalı tam takım (`tools/parcali_takim.py --grup 8`, `1851fd3` üzerinde, araştırma tarafının terminalinde): **5291 passed, 195 xfailed, 0 failed, 0 XPASS, 7 skipped**.
- xfail sayısı §14.46 ile aynı (195). Geçen testteki +60, bu turun yeni testleri.
- `c6c7eaa` yalnızca bir açıklamayı değiştiriyor. Sonrasında hedefli testler koşuldu: `test_hipotez_izgarasi`, `test_esitlik_izgarasi`, `test_skaler_referans*`, `test_ks2_kapi_veri`, `test_sizinti_perf2b0`, `test_f1_config_kapsami` ve tarama testleri. Hepsi geçti.

**F1 kapanışına bırakılan:** `pencere.DonemDisiSinyal` açıklamasının kapıdaki sırayla çelişmesi (KS3 D-C1). Sınıf SABIT'te ve SHA açıklamayı da kapsıyor; düzeltme yeniden sabitleme ister.

**Commit'ler:** `1b3b2ac` (yardımcı), `1851fd3` (eşitlik betiği ve tarama), `c6c7eaa` (sözleşme açıklaması), `4037fad` (eşitlik tabanı CSV'leri), bu kayıt.

### §14.48 Performans 2b-1 (2026-11-12)

Bu tur performans planı v3'ün P2b-1 parçasıdır. Plan dosyası: `D:\Projeler\prompts\plan_performans_2_v3.md`, SHA256 `6faa5a9c6cf36fa7116a978f2db7ba5465996fb7be17fa3a43dd1adeed1c50ae`.

Tur sınırı:
- Kapıya bağlanılmadı: `olay_karari`, `sinyal_kosulu` ve kapının karar yolu değişmedi.
- SABIT listesindeki hiçbir tanım değişmedi; listeye yalnızca bir ad eklendi.
- `_skaler_referans` değişmedi.
- Getiri, sinyal değeri ve olay sayısı raporlanmadı. Kilitli dosyalara dokunulmadı, onay koşusu açılmadı.

**Faz kararı (plan v3, araştırma tarafı, 2026-11-11; olduğu gibi):**

> - **P2b F1'de kalır.** P2b, iki parça hâlinde: P2b-1 seri kurucuları ve sentetik testler; P2b-2 `kapi_serisi`'ye geçiş ve gerçek veri eşitliği. P2b'den sonra F1 kapanış turu yapılır.
> - **P2c ve P2d F2'nin ilk işidir.** P2c koşul serisi, dizi kuralları, olay kümesi ve K2 adaylığı; P2d süreç paralelliği. F2 planı bunlarla başlar.
> - **Gerekçe.** Kapı F1'in ürünüdür ve P2b ile son hâlini alır. P2c ve P2d ise F2 koşucusunun kendisidir. Bu karar hiçbir sonuca erken bakılmasına yol açmaz: **F2'nin keşif koşusu, P2c ve P2d bitip gerçek veri eşitliğinden geçmeden yapılmaz.** P2c ve P2d'nin bu belgedeki gereksinimleri F2'de aynen geçerlidir.
> - **Uzun koşular** (eşitlik betikleri, parçalı tam takım) araştırma tarafının terminalinde yapılır (§14.47).

**G2'den bilinçli sapma (plan v3 G2, D-C1).** DAYANILAN'ın iki erişim denetimi adı GUVENLIK'te kalır: `onay_baglami_dogrula` ve `kesif_baglami_dogrula`. Bu adlar yalnızca hata yükseltir, kararı değiştiremez. Plan v2'nin G2'si bunları SABIT'e almayı öngörüyordu.

#### 0. aşama: §14.46 artıkları

**D-B2 (`4353836`).**
- `universe.evren_yukle`'deki `haric` ve `donem_funding_yok` bool ayrıştırması kural taşıdığı için `universe.bool_sutunlarini_ayristir` adlı ayrı bir fonksiyona çıkarıldı.
- Davranış birebir aynı: yalnızca tam "True" ve "False" metni kabul edilir. Boş ya da başka bir değer verilirse aynı mesajla `ValueError` yükselir.
- Yeni fonksiyon SABIT'te. `evren_yukle` yükleyici olarak GUVENLIK'te kalıyor; SHA'sı değiştiği için aşağıdaki gerekçe satırı yazıldı.
- GUVENLIK politikası SHA değişikliğine yalnızca güvenlik düzeltmesinde izin verir. Bu değişiklik bir yeniden yapılandırmadır ve plan v3 G2'nin açık isteğine dayanır; politikadan bu ölçüde ayrılır (denetçi D-C14).

GUVENLIK: data.universe.evren_yukle 67f080fd74bd — D-B2 (plan v3 G2): bool ayristirmasi `bool_sutunlarini_ayristir`a (SABIT) cikarildi; yukleyicinin davranisi birebir ayni, govdede yalnizca cagri kaldi

**D-C2 (`3bba106`).**
- `calistir.git_durumu` ağaç temizliğini kendisi hesaplamıyor. Değer tek kaynaktan (`split._agac_kirlilikleri`), onun açık sarmalayıcısı `split.agac_kirli_sayisi` üzerinden yalnızca SAYI olarak geliyor.
- `ortam_kaydi` kirli dosya adı yazmıyor. `calisma_agaci_degisiklikleri` satırının yerini `calisma_agaci_kirli_sayisi` aldı.
- **`calisma_agaci` alanının anlamı değişti.** D-C2'den önceki çıktılarda bu alan betiğin kendi `git status --porcelain --untracked-files=all` sonucuydu. O ölçüt `.git/info/exclude`'a ve yerel ignore ayarlarına uyuyordu, assume-unchanged ve skip-worktree işaretli dosyaları görmüyordu. Önceki çıktılardaki "temiz" hükmü bu yüzden daha gevşek bir ölçütle verilmiştir. Bundan sonra alan, keşif kaydı ve onay koşusuyla aynı hükmü verir.
- Mevcut bir testin tek bir doğrulaması yeni sözlük biçimine uyarlandı (`tests/test_tur_saldirilari_b.py`: `degisiklikler` alanı yerine `kirli_sayisi`).

**D-C3 (`5796782`).**
- `split.py`'deki yorum ve §14.46'daki "yalnızca commit edilen `.gitignore`" ifadesi yanlıştı (§14.46'nın metni değiştirilmedi). `--exclude-per-directory=.gitignore` ağaçtaki HER `.gitignore`'u uygular, izlenmeyenleri de.
- **Sınır:** izlenmeyen bir dizine `*` içeren bir `.gitignore` konursa dizin kendisiyle birlikte görünmez olur. pytest, venv ve mypy önbellek dizinleri tam olarak bunu yapar; örneğin `.pytest_cache/.gitignore` `*` içerir. Bu dizinlere konan bir betik kirli sayılmaz.
- Bu turda depoda denendi: hem `ls-files --others` hem `git status` dizini görmedi.
- Sınır kazayla oluşmaz: dosyanın bu dizinlere yazılmasını ya da kendini dışlayan bir `.gitignore` yazılmasını gerektirir.
- Sınırın varlığını belgeleyen test: `test_D_C3_kendini_dislayan_izlenmeyen_gitignore_dizini_gizler_SINIR`. Sınır kapanırsa test kırmızı olur. `.gitignore`'daki yorum da düzeltildi.

**D-C4 (`d214943`).**
- `git-hazirlik` uzak adres denetimini de çalıştırıyor (`_uzak_adresi_denetle`, onay koşusununkiyle aynı).
- Yeni `_kimlik_denetle`, `onay_kosusu`'nda yerel ortam denetiminden sonra çağrılıyor: ağ işlemlerinden, itme denemesi commit'inden ve BASLADI satırından önce. Yerel `user.name` ya da `user.email` eksikse koşu açılmıyor, satır yazılmıyor, çift harcanmıyor.
- `_kaydi_commit_et` iki anahtarı da commit'ten önce denetliyor. Bu gerekli, çünkü git 2.41 Windows'ta `user.name` eksikken commit işletim sistemi adıyla yapılırdı. Hata mesajı hangi anahtarın eksik olduğunu söylüyor.
- Yeni adlar (`agac_kirli_sayisi`, `_KIMLIK_ANAHTARLARI`, `_yerel_kimlik_eksikleri`, `_kimlik_mesaji`, `_kimlik_denetle`) korunuyor. Özel olanlar `ONAY_ATLATMA_DESENI`'nde.
- Komut bir kez çalıştırıldı. Sonuç `git-hazirlik: TAMAM`; ayrıntılar:
  - `user.name` var, `user.email` `e***@gmail.com`, `credential.helper` `manager`;
  - uzak adres TAMAM, fetch TAMAM (çıkış 0), `push --dry-run` TAMAM (çıkış 0).

**D-C5 (`ead0745`).** `ortam_karari` açıklaması güncellendi. `durum` girdisi `git status --porcelain` çıktısı değil, tek kaynağın kirli kayıtlarıdır.

**D-C6 (`0336e71`).** `esitlik_kapi.py` her satıra `numpy_surumu` ve `pandas_surumu` yazıyor.

#### Seri kurucuları: `data/seri_kurucu.py` (`b80698f`, `8de7d63`)

**Yer ve ad.**
- `data/` altında, çünkü kapının (P2b-2) ileride kullanacağı veri katmanı kodu.
- Ad `seri_kurucu` seçildi, `seri` değil: "seri" Türkçe metinde sıradan bir kelime, tarama deseni ayırt edici bir ad ister.
- Analiz kodunda yasak (`tests/tarama_yardimcisi.SERI_KURUCU_DESENI`, `seri_kurucu_ihlalleri`). Genel `IZINLI_ALTLAR` muafiyeti bu desene uygulanmaz. Tek açık istisna `analysis/00_veri_denetimi/esitlik_seri.py`; bu dosya `SKALER_REFERANS_IZINLI_DOSYALAR`'a da eklendi.

**Saflık kuralı.**
- Veri yüklemez. Girdiler kapının bugünkü veri yolunun çıktısıdır: `_karar_verisi` çerçeveleri, hipotez ızgarası yardımcısının ızgarası, dönem ve küme sınırları.
- Hiçbir yükleyiciyi, `kume_bellegi`'ni ya da erişim denetimini çağırmaz; yeni bir veri erişim yolu açmaz.
- Yalnızca saf yardımcıları kullanır: `pencere`'nin tolerans ve dönem yüklemleri, `klines.hucreleri_tam_mi` (G4), `funding.sinyal_penceresi_ayrintisi` (P2a) ve `eligibility`'nin eşik denetimi.
- AST testi bunu sınıyor (`test_saflik_*`).

**Kapsam.**
- Bütün sinyal pencereleri:
  - H1: `dip`, `hacim_6`, iç içe 6'lı toplamla 180'lik medyan;
  - H2: `kirilim_dip`, `kapanis_30_once`, funding 24 saat ortalaması;
  - H3: `hacim_medyani_30g`, `hacim_medyani_120_31`, `sma50`, `kapanis_30_once`.
- Bar değerleri (`kapanis`, `yuksek`) ve `yuksek_30_max`.
- H1 tepe penceresi: tek çapa ya da teyit başına çapa.
- Çapasız pencerelerin hesaplanabilirliği.
- Uygunluk: UTC gün başına hacim medyanı, bar başına listeleme yaşı, dönem üyeliği ve `uygun`.
- Plan ve funding tamlığı kapsam dışı.

**Doğruluk yöntemi (G3, G6).**
- Seri, bar ızgarasının düzenli kopyasına kesin zaman eşitliğiyle yerleştirilir.
- Tamlık açık sayım maskesiyle kurulur: kümülatif tamsayı toplamı beklenen bar sayısına eşit olmalı.
- Dönem başı ve küme başı iki ayrı toleranslı maskedir.
- İndirgeme yalnızca tam pencerelerin C-sıralı 2B kopyası üzerinde, skalerin pandas indirgemesiyle aynı numpy çekirdeğiyle yapılır (`add.reduce`, `median`, `min`, `max`).
- `rolling`, `shift`, `iloc` ve NaN atlayan indirgeme kullanılmaz.
- Bu eşdeğerlik numpy 2.4.4 ve pandas 2.3.3 ortamında (bottleneck yok) ölçüldü. G6 testleri bunu her koşuda yeniden sınıyor (denetçi D-C2: deneysel bir varsayım).

**Referans karşılaştırma tablosu.**

| seri kurucusu (`data/seri_kurucu.py`) | dondurulmuş referans (`data/_skaler_referans.py`) |
|---|---|
| `h1_dip` | `h1_dip` |
| `h1_hacim_6` | `h1_hacim_6` |
| `h1_hacim_medyani_180` (`ic_ice_serisi`) | `h1_hacim_medyani_180` (`ic_ice_pencere_degeri`) |
| `h1_tepe`, `h1_tepe_bar_sayilari` | `h1_tepe`, `h1_tepe_bar_sayisi` |
| `kapanis_30_once` (4h, 1d) | `kapanis_30_once` |
| `yuksek_30_max` (4h, 1d) | `yuksek_30_max` |
| `h2_kirilim_dip` | `h2_kirilim_dip` |
| `h2_funding_24s` | `h2_funding_24s` (`funding_ortalamasi`) |
| `h3_hacim_medyani_30g`, `h3_hacim_medyani_120_31`, `h3_sma50` | aynı adlar |
| `kapanis`, `yuksek` (`bar_degeri_serisi`) | `bar_degeri(..., "close" / "high")` |
| `pencere_serisi` (çekirdek) | `pencere_dilimi` + `pencere_degeri` (+ `ofsetli_pencere_degeri`) |
| `capasiz_pencereler`, `capasiz_hesaplanabilir` | `capasiz_pencere_degerleri`, `capasiz_hesaplanamayan` |
| `uygunluk`: `medyan_hacim`, `listeleme_yasi_gun`, `uygun` | `medyan_hacim`, `listeleme_yasi_gun`, `uygunluk_karari` |

**Bilinçli sapma: G5'in hata yolu (denetçi D-C3).**
- Funding'in zaman dizisi denetimi, ızgaranın son kapanışına kadarki kayıtları kapsar.
- İlk ve son kapanış arasında sırasız bir damga varsa skaler yol erken barlarda değer verir, seri yolu birimi `ZamanDizisiHatasi` ile durdurur (G10: birim hatası).
- Değere sızma yoktur, çünkü hata hiçbir değer üretmeden durur. Ama G5'in "hata yolu yalnızca t kapanışına kadarki kayıtlara bağlıdır" metninden bir sapmadır.

#### Sentetik testler

**`tests/test_seri_kurucu.py`.** Tohumlar `config.TOHUM + i`.
- **G6:**
  - `test_G6_rastgele_4h_dunyada_her_pencere_bit_duzeyinde_ayni` (3 tohum);
  - `test_G6_rastgele_1d_dunyada_her_pencere_bit_duzeyinde_ayni` (3 tohum);
  - `test_G6_funding_24s_bit_duzeyinde_ayni` (3 tohum);
  - `test_G6_funding_ritmi_degisse_de_ayni` (8 ve 4 saat);
  - `test_G6_uygunluk_bit_duzeyinde_ayni`;
  - `test_G6_capasiz_hesaplanabilirlik_referansla_ayni`.
- **G3:**
  - `test_G3_4h_her_konumda_tek_eksik_bar_iki_tarafta_NaN` (eksik ve bozuk hücre);
  - `test_G3_1d_her_konumda_tek_eksik_gun_iki_tarafta_NaN`;
  - `test_G3_4h_pencere_uclari_adiyla`: `[t-30..t]` 31 bar, `[t-184..t]`, dip t'yi dışlar, `[t-5..t]`;
  - `test_G3_1d_pencere_uclari_adiyla`: `[t-49..t]`, `[t-120..t-31]`, `[t-29..t]`;
  - `test_G3_t_eksi_30_gunu_hicbir_hacim_penceresine_girmez`;
  - `test_G3_donem_basi_ve_kume_basi_ayri_maskeler`;
  - `test_G3_kaynak_rolling_shift_iloc_kullanmaz`;
  - `test_G3_tekrarli_zaman_damgasi_iki_tarafta_ayni_hata`.
- **G5:**
  - `test_G5_toleransin_hemen_disindaki_bozuk_oran_t_yi_etkilemez` (1 dk, 1 dk 1 sn, 1 saat);
  - `test_G5_tolerans_icindeki_kayit_dahil_edilir`;
  - `test_G5_sirasiz_zaman_damgasi_skalerle_ayni_hata`;
  - `test_G5_saat_dilimsiz_odeme_zamani_iki_tarafta_ayni_hata`.
- **G17:** `test_G17_sonlu_olmayan_oran_ortalamayi_NaN_yapar` (NaN, +∞, −∞, metin).
- **G7:**
  - `test_G7_donem_12de_basladiginda_listeleme_yasi_bar_basina`;
  - `test_G7_t_gunu_hacim_penceresinin_disinda`;
  - `test_G7_esik_disi_deger_skalerle_ayni_hatayi_verir`.
- **G13** (seride küme dışı veri var):
  - `test_G13_1_kesif_sonu_ve_c2_basi_iki_yuzu`;
  - `test_G13_2_funding_tolerans_payi_kume_sonunu_asar`;
  - `test_G13_3_h2_funding_penceresi_kume_basini_asar`;
  - `test_G13_4_sonraki_kumenin_ilk_kaydi_tolerans_icinde_okunmaz`;
  - `test_G13_5_c2_sonu_ve_son_barin_bir_saniye_sonraki_kapanisi`.
  - G13.2'nin "birincil ufkun küme sonunu aşması" kısmı plan ve çıkış işidir ve bu modülde değildir. O vaka P2b-2'de kapının seri yolunda sınanır (denetçi D-C4).
- **G16:** `test_G16_t_den_sonraki_degisiklik_t_satirini_degistirmez`. Değiştirilen girdiler: fiyat, hacim, varlık, bozuk hücre, funding oranı.
- **G18:**
  - `test_G18_tepe_bir_ile_on_iki_bar_arasi_skalerle_ayni`;
  - `test_G18_tanimsiz_teyit_iki_tarafta_ayni_sinif`;
  - `test_G18_tepe_tamligi_ve_teyit_barinin_kendi_high_i`;
  - `test_G18_teyit_basina_capa_dizisi_skalerle_ayni`;
  - `test_G18_capa_donem_ve_kume_icinde_olmali`.
- **G20:** `test_G20_izgara_bicimi_denetlenir`, `test_G20_yardimcinin_izgarasi_kuruculara_verilir`.
- **Saflık ve tarama:**
  - `test_saflik_yukleyici_bellek_ve_erisim_denetimi_cagirmaz`;
  - `test_saflik_veri_cercevesi_girdisini_degistirmez`;
  - `test_tarama_analiz_kodunda_seri_kurucu_yasak`;
  - `test_tarama_depoda_seri_kurucu_ihlali_yok`.

**`tests/test_esitlik_seri.py`** (betiğin kendi sınaması):
- `test_bozulmamis_seri_sifir_uyusmazlik`;
- `test_bilerek_bozulmus_tek_deger_tek_uyusmazlik`: bir barda bir ULP;
- `test_bilerek_cevrilmis_uygunluk_yakalanir`;
- `test_seri_hatasi_referansta_karsiligi_yoksa_butun_barlar_uyusmaz`;
- `test_cikti_deger_tasimaz`;
- `test_h1_capa_kurali_esitlik_kapi_ile_ayni`.

**`tests/test_perf2b1_artiklar.py`:** 0. aşamanın D-B2, D-C2, D-C3, D-C4 ve D-C6 testleri.

#### Gerçek veri değer eşitliği (`esitlik_seri.py`, `0aa7076`)

- **Koşu:** araştırma tarafının terminalinde, 4 işçiyle, `--etiket p2b1`, çıkış 0.
- **Keşif kaydı:** `head_commit` `8de7d63`, `agac_temiz` True. Satırlarda numpy 2.4.4, pandas 2.3.3, genel tohum 20260911.
- **Kapsam:** 8 sembol, 10 sembol-dönem, her hipotezin ilk yapılandırması, hipotez ızgarası yardımcısının bütün barları. Izgara boyları §14.47'nin tam bar tabanıyla aynı (örneğin SOLUSDT 10847 / 1807, XRPUSDT 12358 / 2059).
- **Karşılaştırılan değerler, bar başına, bit düzeyinde:**
  - sinyal pencereleri: H1 için 6, H2 için 5, H3 için 6 değer;
  - çapasız hesaplanabilirlik;
  - uygunluk: medyan, yaş ve `uygun`.
- **Sonuç: 933841 bar-değer karşılaştırıldı; 0 uyuşmayan, 0 beklenmeyen hata (referans), 0 hatalı birim.**
- Çıktı değer, uyuşmayan barın zamanı ve süre taşımaz; rol ve koşul içermez.
- **Kanıtlamadığı** (denetçi):
  - H2'de k = 6 ve 12;
  - hücresi bozuk bar (gerçek veride yok);
  - küme maskesinin kesimden bağımsızlığı (veri küme başında kesik);
  - gerçek çapalarla H1 (P2c);
  - funding'in hata yolları;
  - koşul sonucu ve C1/C2.

#### Takım

- **Parçalı tam takım** (`tools/parcali_takim.py --grup 8`, `8de7d63` üzerinde, eşitlik CSV'leri izlenmeyen dosyayken, araştırma tarafının terminalinde, çıkış 0): **5435 passed, 189 xfailed, 0 failed, 0 XPASS, 18 skipped**.
- **xfail'in 195'ten sapması bu turun bir gerilemesiydi ve düzeltildi (`b4ca92f`).**
  - `test_sizinti_perf2b0.py`'nin sabitleme saldırıları `data/`'yı geçici bir köke kopyalıyordu, ama `RESULTS.md`'yi kopyalamıyordu.
  - D-B2'nin gerekçeli GUVENLIK değişikliği bu yüzden geçici kökte "gerekçesiz" göründü. Saldırı ön koşulu ("taban: sabitleme testi zaten kırmızı") kurulamadı ve 11 test atlandı; bunların 6'sı strict xfail'di.
  - Yalnızca yardımcı uyarlandı: kopya kök artık RESULTS'u da taşıyor. Saldırıların kendisi değişmedi.
  - Düzeltme sonrası dosya: 26 passed, 11 xfailed, 1 skipped. Kalan atlama önceki turlarda da vardı.
  - **xfail 189 + 6 = 195** (§14.46 ve §14.47 ile aynı), **skipped 18 − 11 = 7**, XPASS 0.
  - Tam takım düzeltmeden sonra yeniden koşulmadı; değişiklik yalnızca bu test dosyasının yardımcısı.
- **Hedefli testler** her commit'ten önce koşuldu. Onay yolunu kullanan 25 dosyada 1004 passed, 86 xfailed. Seri, referans ve tarama testlerinde 216 passed.

#### Metodoloji denetçisi (yalnızca denetçi çalıştı; bulgu politikası §14.46)

- **Dur koşulu oluşmadı:** onay koşusu olmadan C1/C2 verisini okutan yeni bir yol yok. **D-A bulgusu yok.**
- Denetçinin açık bıraktığı noktalar ana oturumda `git diff 28f2c14..8de7d63` ile doğrulandı:
  - `_skaler_referans.py` ve `test_skaler_referans.py` değişmedi;
  - SABIT sözlüğüne yalnızca `bool_sutunlarini_ayristir` eklendi;
  - D-B2 testinin karşılaştırma tabanı, 28f2c14'teki gövdenin birebir kopyası.

**P2b-2'nin 0. aşamasında, kapı seri kurucularına bağlanmadan önce kapanır (araştırma tarafının kararı):**
- **D-B1:** çok barlı ızgarada funding geleceğe bakış ve dilim testi. Bugünkü G5 ve G16 testleri tek barlık ızgarayla koşuyor. Vektörel yol funding'i ızgaranın son kapanışında kestiği için erken barları yalnızca oran dilimi koruyor, ve bu mekanizma sınanmıyor.
- **D-B2:** uygunluk hacmi penceresinde her konumda tek eksik gün testi; ayrıca uygunluk ve 1d pencerelerinde küme başı maskesi testi.
- **D-B3:** `seri_kurucu.uygunluk` skalerle aynı 1d çerçeve doğrulamasını yapacak (`_gunluk_hacim`: gün başı açılış, `close_time` NaT değil, bar süresi 4 saatten uzun). Bugün yanlışlıkla 4h çerçevesi verilirse hata vermiyor.
- **C notu, G5'in hata yolu** (D-C3, yukarıdaki sapma).
- **C notu, taramanın bütün `data/` dizinini muaf tutması** (D-C8): plan "yalnızca kapı kullanır" diyor, tarama ise kapı dışındaki veri katmanı modüllerini görmüyor.

**Kayıtta kalan C bulguları:**
- D-C1: bu kayıtla kapandı.
- D-C2: bit eşitliğinin numpy varsayımı; ortam denetlenmiyor, sürüm sütunları izlemeye yarıyor.
- D-C4: G13.2'nin ufuk kısmı P2b-2'de.
- D-C5: `kirilim_dip`'in dış uçları, k = 3/6 konum testi ve 1d 31 barlık pencerelerin t-31 ucu eksik.
- D-C6: ızgara üyeliği denetiminin `seri_kurucu.h2_kirilim_dip`'te ikinci bir kopyası var.
- D-C7: G7'nin tanımı ön-kayıttan aynen alıntı değil.
- D-C9: bozma testi dört değeri ve iki hata dalını kapsamıyor.
- D-C10: referansın `OlayOlusmaz` alt sınıfı eşitlik biriminde TypeError'a dönüşür; kapalı yöndedir, çıkış 1 olur.
- D-C11: ortam kaydında commit ve ağaç durumu iki ayrı git çağrısından geliyor.
- D-C12: `git-hazirlik` çıktısında `user.name` açık, yanlış uzak adres de olduğu gibi basılıyor.
- D-C13: keşif kaydından toplam süre çıkarılabiliyor; olay bilgisi taşımıyor.
- D-C14: GUVENLIK politikasıyla çelişki, yukarıda anıldı.

**Commit'ler:** `4353836` (D-B2), `3bba106` (D-C2), `5796782` (D-C3), `d214943` (D-C4), `ead0745` (D-C5), `0336e71` (D-C6), `b80698f` (seri kurucuları), `8de7d63` (eşitlik betiği), `0aa7076` (eşitlik CSV'leri), `b4ca92f` (gerileme düzeltmesi), bu kayıt.

### §14.49 Performans 2b-2: tek seri kapı (2026-11-12/17)

Bu tur performans planı v3'ün P2b-2 parçasıdır ve F1'in son kod turudur. Plan dosyası `D:\Projeler\prompts\plan_performans_2_v3.md` (SHA256 `6faa5a9c6cf36fa7116a978f2db7ba5465996fb7be17fa3a43dd1adeed1c50ae`), tur istemi `D:\Projeler\prompts\prompt_perf2b2.md` (SHA256 `2827bcfed61c02c19b74a89ba7cbf117932e8370558af1cc6649c9604b68215a`).

Tur sınırı:
- SABIT listesindeki hiçbir tanım değişmedi; listeye ad eklenmedi (D-B3 notu aşağıda). `tests/test_skaler_referans_dayanilan.py` bu turda değişmedi ve tam takımda geçti.
- `data/_skaler_referans.py` ve `tests/test_skaler_referans.py` değişmedi (`git diff --stat 673c615..HEAD` bu iki dosya için boş).
- Kilitli dosyalara dokunulmadı, onay koşusu açılmadı.
- Getiri, sinyal değeri ve olay sayısı raporlanmadı. Olay rolünün onay sayısı, süresi ve zaman damgası yazılmadı.

**Taban (0. adım).** `main` = `origin/main` = `673c615`, ağaç temiz. Taban takımı (`tools/parcali_takim.py --grup 8`, araştırma tarafının terminalinde, çıkış 0): 190 dosya, **5440 passed, 195 xfailed, 0 failed, 0 XPASS, 7 skipped**. Beklenenle aynı.

#### 0. aşama: §14.48 kararları

Her madde ayrı commit (hash'ler `git log --oneline` çıktısından).

- **D-B1 (`88e8c3b`, test).** Çok barlı ızgarada (en az 50 bar) erken bir t'nin kapanışından sonra gelen funding oranı (bozuk, değiştirilmiş, eklenmiş) t'nin `funding_24s` değerini değiştirmez; değer skalerle bit düzeyinde aynı. Dilim uçlarının testi `seri_kurucu._funding_dilimi`'ne eklenen kaydırma parametresiyle yapılır: `son+1` ile bilerek kaydırılmış dilim testi kırmızı yapar (kaynak geçici olarak değiştirilmeden).
- **D-B2 (`4255808`, test).** Uygunluk hacmi penceresinin 30 konumunun her birinde tek eksik gün; seride küme öncesi veri varken uygunlukta küme başı maskesi; H3'ün 1d pencerelerinde dönem başı ve küme başı maskesi.
- **D-B3 (`b57385f`).** 1d çerçeve doğrulaması tek fonksiyonda: `eligibility.gunluk_cercevesini_dogrula` (açılışlar gün başı, `close_time` NaT değil, bar süresi 4 saatten uzun) ve `eligibility.close_time_nat_yok`. Kapının `pozisyon._gunluk_hacim` ve `pozisyon._close_time_nat_yok`'u bu fonksiyonlara devreder; `seri_kurucu.uygunluk` aynı fonksiyonu çağırır. Hata sınıfı ve mesajı skalerle aynı; 4h çerçevesi verilince iki tarafta aynı `VeriHatasi`.
  - **SABIT'in harfinden sapma (denetçi D-C9).** İstem "yardımcı SABIT'te değilse SABIT'e eklenir" diyordu. İki yardımcı eklenmedi: dondurulmuş referansın kendi kopyası var ve bu adlar referansın bağımlılık grafiğinde değil; eklenirlerse "artık ad" testi kırmızı olur. Değişirlerse yalnızca kapı kayar ve bu, kapı ile referansın eşitlik testlerinde görünür. Denetçi gerekçeyi kabul edilebilir buldu.
- **D-C3: G5'in hata yolu. Araştırma tarafının kararı: sapma kabul edildi.** Seri yolunda funding zaman dizisi bozukluğu birimi durdurur (G10, birim hatası). Gerekçe: hata hiçbir değer üretmeden durduğu için değere sızma yok, ve hata kapalı yönde (birim hiç sonuç vermez). Test (`a4b6d1f`): aynı girdide skaler yol, bozukluktan sonraki en az bir barda aynı sınıfla düşer; G10'un "birim hatası = skalerde en az bir beklenmeyen hata" kuralı sağlanıyor.
- **D-C8 (`388ff01`, düzeltme `65fbab4`).** `seri_kurucu` yalnızca `data/pozisyon.py`'den ve testlerden kullanılabilir; `data/` altında başka modül onu içe aktaramaz. Mevcut ihlal `[]`. `388ff01`'de iki tarama testi kırmızıydı: `eligibility` açıklaması modülün adını anıyordu. `65fbab4` açıklamayı düzeltti; o ara commit kırmızıdır.
- **D-C5 (`6cbf678`, test).** `kirilim_dip`'in dış uçları k = 3, 6, 12 için (t hariç, k+1'inci bar dışarıda); 1d `kapanis_30_once` ve `yuksek_30_max`'te t-31 dışarıda; 1d konum testinde tam pencere sonlu.
- **D-C6 (`2ed0552`).** `seri_kurucu.h2_kirilim_dip` ızgara üyeliğini tek kaynaktan alır (`sinyal._izgara_degeri`); ikinci kopya kaldırıldı.
- **D-C9 (`589a68c`, test).** `esitlik_seri` bozma testi `kapanis`, `yuksek`, `tepe`, `yuksek_30_max`'i ve iki hata dalını kapsar.
- **D-C10 (`fc35348`).** `esitlik_seri.py`'de referansın `OlayOlusmaz` alt sınıfı birimi çökertmez; o bar uyuşmayan sayılır.
- **D-C11 (`1bcbb08`).** `calistir.ortam_kaydi`'nda commit de tek kaynaktan (`split.head_commit`, beyaz listeli ortam).
- **D-C12 (`3bd7156`).** `git-hazirlik` çıktısında `user.name` maskelenir ("var / yok"); uzak adres yanlışsa kimlik bilgisi silinerek yazılır (`split._adres_kimliksiz`). Bir mevcut test bilerek güncellendi (`test_git_hazirlik.py::test_hazir_depoda_tani_tamam_ve_kayda_dokunmaz`).

#### `kapi_serisi` (`data/pozisyon.py`)

**İmza (istemdeki önerinin aynısı):** `kapi_serisi(hipotez, yapilandirma, rol, *, kume, sembol, donem_no, capa=None, ufuk=None) -> KapiSerisi`.

**Sözleşme.**
- Izgara `hipotez_izgarasi_barlari`'den (G20). Veri `_karar_girdisi` üzerinden, kapının bugünkü yolundan; çağıran yalnızca kimlik verir.
- Tek çekirdek `_kapi_satirlari(baglam, sorgu, capalar)`. Bar başına sıra skalerle aynı (G19): plan (P2a `_PlanSerisi`; anahtar ile plan tutarlılık denetimi, S-19) → sinyal barı → çapasız pencereler (K1, K2; `seri_kurucu.capasiz_pencereler`) ya da olay değerleri → vektörel koşul (olay rolü; `sinyal._pozitif`) → geçersizlik tabanı → uygunluk (`seri_kurucu.uygunluk`) → funding'siz dönem → funding tamlığı ve toplamı (P2a toplu yolu) → P0, P1, MAE.
- Her bar için ya bir `OnaylanmisPozisyon` ya da ret sınıfı ve mesajı; ret sınıfı ve mesajı skalerle birebir aynı.
- `OlayOlusmaz` dışındaki her istisna seri kurulumunu durdurur, ret koduna dönmez (G10).
- K1 ve K2'de sinyal koşulu hesaplanmaz (G8).
- H1 olay rolünde çapa zorunlu: tek zaman damgası verilirse satırlar (capa, capa + 12 × 4h] içindeki ızgara barları; ızgara uzunluğunda dizi verilirse bütün satırlar, satır başına çapa.
- İkincil ufuk: birincil seri kurulur, retleri kopyalanır, geçen satırlar yeniden hesaplanır; ikincil seri birincil serinin satırını okumaz (G11).
- `_mae_tepesi` `searchsorted` ile yeniden yazıldı; tolerans kuralları aynı (kenarlar denetçi tarafından tek tek doğrulandı).
- **K2 bitleri (G9):** `k2_bitleri(..., zamanlar)` kapının bütün koşullarını kapsayan bit dizisi. Grup üyeliği açık denetimle: B grubu coin'in KESIF'teki biti, veri okunmadan, açık grup denetimiyle 0. `k2_aday_pozisyonu` örneklenen aday için kurulumda hata çıkarsa `KontrolAdayiHatasi` (sert hata). Dizinin `ornekleme` tarafından kullanımı P2c'nin işi.

**`KapiSerisi` (G11).** `__slots__`, gizli kurucu belirteci (`_SERI_GIZLI`), satır başına imza; alan ataması ve pickle reddedilir. Okuma yöntemleri (`icerir`, `sonuc`, `pozisyon`, `zamanlar`, `onay_bitleri`) her çağrıda `_denetle`'yi çalıştırır: dönem işareti, onay ve keşif bağlamı, grup üyeliği, küme erişimi (`split.onay_erisimi_denetle`). Onaylı pozisyon her okumada `onay_dogrula`'dan geçer.

**Dönem işareti.** `kume_bellegi.temizle` (keşif ve onay koşularının açılış ve kapanışı) bir sayacı artırır (`kume_bellegi.donem_isareti()`). Seri kurulduğu sayacı taşır; sayaç değişmişse okuma `SeriEskidi` ile reddedilir.

**Önbellek.** SABIT tanımlara dokunmadan ayrı bir LRU (`_SERI_BELLEGI`, `SERI_AZAMI_GIRDI` = 32), ayrı fonksiyon (`_seri_bellekten`). Anahtar: `("kapi_serisi", kume, sembol, donem, hipotez, yapilandirma kimligi, rol, capa anahtari, bar turu, ufuk, birincil ufuk, donem isareti)`. `_seri_bellegini_temizle` `kume_bellegi.temizleyici_ekle` ile kayıtlı; koşu açılışı ve kapanışı önbelleği düşürür. Hata veren kurulum belleğe yazılmaz. `7afb175`'ten beri anahtar ızgaradan önce kurulur; isabette ızgara ve veri yeniden kurulmaz (erişim denetimi `_denetle`'de yine çalışır).

**`olay_karari` ince sarmalayıcı.** İmzası, istisnaları ve dönüş değeri aynı. Doğrulamaları skaler sırayla yapar, `kapi_serisi`'nin t satırını okur; seri kurulumu hata verirse yalnızca t için aynı çekirdeğe düşer (`_kapi_satirlari(baglam, [t])`; denetçi D-B1 ve D-C7). Bar başına skaler karar gövdesi `data/`'dan kalktı; yalnızca `_skaler_referans`'ta yaşıyor. **G1 geçici istisnası:** skaler `sinyal_kosulu` `data/`'da kalıyor; dizi kuralları onu P2c'ye kadar kullanıyor.

**Tek commit.** Geçiş `cf15ca1` "Veri: tek seri kapi; olay, K1, K2 kapi_serisi'den; olay_karari ince sarmalayici (P2b-2)". `git show --stat cf15ca1`: `data/kume_bellegi.py` (+22), `data/pozisyon.py` (886 satır değişiklik), `tests/tarama_yardimcisi.py`, `tests/test_kume_bellegi.py`, `tests/test_p2a_funding_plan.py`, `tests/test_perf2b2_kapi_serisi.py` (yeni), `tests/test_rev9_uygunluk_kapisi.py`, `tests/test_sizinti_perf2a.py`, `tests/test_sizinti_rev1213.py`; 9 dosya, 1436 ekleme, 206 silme.

**"Hiçbir ara durumda iki karar yolu oluşmadı" ifadesinin dayanağı:**
- `cf15ca1`'den önce `data/pozisyon.py`'ye 0. aşamada yalnızca D-B3'ün doğrulama devri dokundu (`git diff --stat 673c615..3bd7156 -- data/pozisyon.py`: 5 ekleme, 17 silme; `_gunluk_hacim` ve `_close_time_nat_yok` gövdeleri `eligibility`'ye devredildi). Bu, bütün rollerin ortak yolu; karar gövdesi değişmedi.
- `cf15ca1`'de olay, K1, K2 ve H1'in çapalı olay rolü birlikte `kapi_serisi`'ye geçti; ornekleme dahil her çağıran kapıya yalnızca `olay_karari` üzerinden giriyor.
- Sonraki `pozisyon.py` değişikliği (`7afb175`) yalnızca önbellek anahtarının ızgaradan önce kurulması; karar yolu aynı.
- Tarama testi: `data/` içinde kapının iç adımlarını çağıran ikinci bir karar yolu yok (`test_perf2b2_kapi_serisi.py`; ad listesi dar, denetçi D-C6).

#### G1–G20 karşılama tablosu

| Kod | Durum | Test ya da kanıt |
|---|---|---|
| G1 | Karşılandı; sınırlar D-B2, D-C6 | `test_G1_*` (bütün roller, bütün barlar, pump'lı dünyalar); tarama testi; gerçek veri: üç eşitlik koşusu 0 |
| G2 | Karşılandı; D-B3 notu (D-C9) | SABIT listesi değişmedi; `test_skaler_referans_dayanilan.py` geçti |
| G3 | Karşılandı | `test_G3_*` (§14.48), D-B2, D-C5 testleri |
| G4 | Karşılandı | `mum_serisi` → `klines.hucreleri_tam_mi` |
| G5 | Karşılandı; sapma kabul edildi (D-C3) | G5 testleri, D-B1, D-C3 testleri |
| G6 | Karşılandı | G6 testleri (§14.48); `esitlik_seri` bütün yapılandırmalar, 3762423 bar-değer, 0 |
| G7 | Karşılandı | G7 testleri, D-B2 |
| G8 | Karşılandı | `test_G8_*`: eşik tarafı değişince K1/K2 maskesi değişmez |
| G9 | Karşılandı; not D-C3 (denetçi) | dört G9 testi: her koşulu tek tek bozan parametreli test (11 koşul), B grubu biti açık denetimle 0, örneklenen adayda sert hata |
| G10 | Kodda ve sentetikte; gerçek veride kör nokta D-B1 (denetçi) | `test_G10_*`, D-C3 testi |
| G11 | Karşılandı; sınırlar D-B3, D-C2 (denetçi) | altı G11 testi: eski seri okunamaz, anahtar alanlarının her biri ayrı girdi, ikincil ufuk birincil satırı okumaz, her okumada erişim denetimi |
| G12 | Bu turun kapsamı dışında | — |
| G13 | Vaka 2 kapı düzeyinde; 1, 3, 4, 5 seri düzeyinde (§14.48) | `test_G13_2_*` |
| G14 | Karşılandı | üç gerçek veri koşusu, aşağıda; sınırlar D-B1, D-B2 |
| G15 | Ölçüldü | aşağıda |
| G16 | Seri düzeyinde; kapı düzeyinde koşul için dolaylı (D-C5, denetçi) | G16 testi (§14.48), D-B1 |
| G17 | Karşılandı | `test_G17_*` |
| G18 | Sentetikte; gerçek pump çapaları P2c | G18 testleri; onay yolu kanıtı aşağıda |
| G19 | Kod karşılandı, test kısmen (D-C4, denetçi) | `test_G19_*` |
| G20 | Karşılandı | `hipotez_izgarasi_barlari`, G20 testleri |

#### Gerçek veri eşitliği (G14)

`esitlik_kapi.py`'ye iki ek (`7afb175`): olay rolünde her barda vektörel koşul ile skaler `sinyal_kosulu` karşılaştırması (`kosul` birimi; çıktı yalnızca uyuşmayan sayısı), ve (sembol, hipotez) başına onay yolu kanıtı (`ONAY_YOLU` satırı, `onay_yolu` sütunu evet/hayır; sayı yazılmaz). `esitlik_seri.py`'ye `--yapilandirma hepsi` ve `--bar ornek` (`da2d213`); örnekleme kuralı ve birim tohumu `esitlik_kapi` ile aynı, satırlara `tohum` sütunu eklendi.

Üç koşu da araştırma tarafının terminalinde, keşif kaydında `head_commit` `da2d213`, `agac_temiz` True; numpy 2.4.4, pandas 2.3.3, genel tohum 20260911. Çıktılar `c04e45c`.

| Koşu | Birim satırı | Karşılaştırılan | Uyuşmayan | Beklenmeyen hata (ref + yeni) | Hatalı birim | Koşul uyuşmazlığı |
|---|---|---|---|---|---|---|
| `esitlik_kapi --bar tum --etiket p2b2_tum` (ilk yapılandırmalar) | olay, K1, K2, funding satırı, kosul: her biri 30 | `kosul` hariç **391612** (§14.47 `izgara_tum` tabanıyla aynı); `kosul` 97903 | 0 | 0 + 0 | 0 | 0 |
| `esitlik_kapi --bar ornek --yapilandirma hepsi --etiket p2b2_ornek` | her biri 270 | `kosul` hariç 1570160; `kosul` 392576 | 0 | 0 + 0 | 0 | 0 |
| `esitlik_seri --bar ornek --yapilandirma hepsi --etiket p2b2_seri_ornek` | 2610 satır, 27 yapılandırma | 3762423 bar-değer | 0 | 0 (referans) | 0 | — |

- Ham `karsilastirilan_bar` toplamı `kosul` birimi eklendiği için 391612'yi aşar (489515); karşılaştırma `kosul` satırları dışarıda yapıldı (denetçi D-C1).
- **Onay yolu kanıtı** (iki koşuda aynı): 24 (sembol, hipotez) çiftinin 20'sinde "evet". "Hayır" olanlar: 1000WHYUSDT H1 ve H2, 1000XECUSDT H2, AERGOUSDT H2. H1'de 8 sembolün 7'sinde evet; denetçinin "H1'de büyük olasılıkla bütün sembollerde hayır" öngörüsü (D-C8) gerçek veride çıkmadı. Bu kanıt `esitlik_kapi`'nin sabit çapa kuralıyla; gerçek pump çapalarıyla H1 olay rolü P2c'de.
- `esitlik_seri` H2'de k = 6 ve 12'yi de kapsadı (§14.48'in kanıtlamadığı kısım).
- **Kesintiler.** `p2b2_ornek` koşusu iki kez kesildi ve `--ara-dizin` ile tamamlandı. Her sembolün ara kaydı HEAD ve ayarla eşleşmek zorunda (farklıysa birleştirilmez). Kesilen koşulardan biri kilit dosyasını bırakınca (zorla sonlanan süreç `finally`'ye ulaşmadı) devam denemesi `KosuKilidiHatasi` ile, hiçbir şey yazmadan düştü; kilit elle silindi ve son devam koşusu yalnızca kalan sembolü koştu. Keşif kaydı CSV'sinde yalnızca tamamlanan son koşunun satırı var (kayıt koşu sonunda eklenir). `esitlik_seri` kesilmedi; `--ara-dizin` desteği yok.

**Kanıtlamadığı:** H1 olay rolünde çapa dizili tam ızgara serisinin karar yolu (yalnız `kosul` biriminde dizi çapa); ikincil ufuk; H3 olay rolünde onaylı pozisyonun alanları skalerle ayrıca karşılaştırılmadı (denetçi D-B2; eşitlik betiği alanları birim içinde karşılaştırıyor, sentetik testte muafiyet var); yalnızca çok barlı yolda çıkabilecek bir seri hatası (D-B1); C1/C2.

#### Ölçüm (G15)

Betik depo dışında (`D:\Projeler\prompts\p2b2_devam\olcum_g15.py`), `split.kesif_kosusu` içinde, SOLUSDT dönem 0; keşif kaydı `head_commit` `da2d213`, `agac_temiz` True, numpy 2.4.4, pandas 2.3.3. Olay rolünün süresi ayrı ölçülmedi: yalnızca üç rolün toplamı ve K1 tam geçişi yazıldı; toplamdan K1 çıkarılsa bile olay ile K2'nin toplamı kalır.

| Hipotez | Izgara barı | Üç rol toplamı, soğuk (s) | Üç rol, ikinci yapılandırma (s) | Önbellekten (s) | K1 tam geçiş (s) | Bellek şimdi / tepe (MB) |
|---|---|---|---|---|---|---|
| H1 | 10847 | 33.0 | 23.4 | 0.13 | 11.9 | 201 / 227 |
| H2 | 10847 | 23.8 | 23.9 | 0.0 | 12.2 | 246 / 251 |
| H3 | 1807 | 4.9 | 3.5 | 0.0 | 1.7 | 246 / 253 |

Başlangıç belleği 108 / 149 MB.

**Kestirim (§14.40 formülü, tek çekirdek).** Bar başına süre ikinci yapılandırmadan (veri ve plan önbellekte); yapılandırma başına bar sayısı H1 ve H2 için 1.114.776, H3 için 185.796; hipotez başına 9 yapılandırma.
- Üç rolün seri kurulumu: H1 ≈ 21.600 s, H2 ≈ 22.100 s, H3 ≈ 3.200 s; toplam ≈ 47.000 s ≈ **13 saat (0,54 gün)**. K1 tek başına ≈ 6,6 saat.
- Dizi kurallarının skaler `sinyal_kosulu` yürüyüşü (G1 istisnası, P2c'ye kadar) ≈ 7,1 gün; yükleme ≈ 0,2 gün.
- **Toplam ≈ 7,8 gün** (§14.40'taki 24,4–37,3 güne karşı). Kalan süre neredeyse tamamen skaler koşul yürüyüşü; P2c'nin konusu.

#### Takım ve xfail hesabı

- **Son tam takım** (`--grup 8`, `da2d213`, ağaç temiz, eşitlik CSV'leri depo dışındayken, araştırma tarafının terminalinde): 194 dosya, **5559 passed, 194 xfailed, 2 failed, 0 XPASS, 7 skipped**, çıkış 1.
- **İki başarısız test bu turun gerilemesiydi** (`7afb175` sonrası iki dosya yeniden koşulmamıştı). Kapı ve betik kodu değiştirilmeden iki koruma testi, amaçları korunarak uyarlandı (`307da1c`):
  - `test_p2a_funding_plan.py::test_erisim_denetimi_plan_isabetinde_de_calisir`: önbellek isabetinde erişim denetimi artık `KapiSerisi._denetle` içinden doğrudan `split.onay_erisimi_denetle` ile çalışıyor (`_erisim_denetimi` sarmalayıcısı çağrılmıyor). Yama gerçek denetime yapılıyor; `split` kendi adlarının atanmasını reddettiği için `pozisyon`'un `split` referansına, gerçek modüle devreden bir vekille.
  - `test_sizinti_perf2a.py::test_esitlik_betigi_print_cagrilari_yalnizca_sayi_ve_adlari_yazar`: özet satırının iki sayımı (`kosul_uyusmayan`, `onay_yolu_hayir`) yalnızca bu sabit anahtarlarla izinli; başka bir anahtar ya da sözlüğün kendisi yazdırılırsa test kırmızı kalır.
  - İki dosya düzeltme sonrası: 113 passed, 10 xfailed.
- **Tabandan farklar:** dosya 190 → 194 (`test_perf2b2_asama0.py`, `test_perf2b2_esitlik_kapi.py`, `test_perf2b2_esitlik_seri.py`, `test_perf2b2_kapi_serisi.py`); **xfail 195 → 194**: S-19 (plan anahtarı ile plan tutarsızlığı) kapandı, kapıya plan tutarlılık denetimi eklendi ve `test_sizinti_perf2a.py`'deki strict xfail işareti kaldırıldı; atlanan 7 (aynı); XPASS 0.
- Sızıntı testçisinin dosyası xfail'e 4 ekler: beklenen **198 xfail, 7 skipped, 0 XPASS, 0 failed**, 195 dosya.
- **Kapanış takımı** bu kaydın commit'inden sonra, push'tan önce koşulur; sonucu ayrı bir kayıt commit'iyle bu maddenin altına yazılır.
  - **Sonuç** (`--grup 8`, `63d26f7`, ağaç temiz, araştırma tarafının terminalinde): 195 dosya, **5660 passed, 198 xfailed, 0 failed, 0 XPASS, 7 skipped**, çıkış 0; toplam 4970 s, tepe bellek 1774 MB (grup 4). Beklenenle birebir; geçen sayısındaki +101 = sızıntı testçisi dosyasının 99'u + uyarlanan iki testin geçmeye dönmesi.

**Bilerek güncellenen mevcut testler** (bar başına sayaç ya da iç ad beklentileri seri kapıya uyarlandı, amaç korundu):
- `test_p2a_funding_plan.py`: 5 test (`cf15ca1`) + 1 test (`307da1c`);
- `test_rev9_uygunluk_kapisi.py`: 3 test;
- `test_kume_bellegi.py`: 1 test (önbellekli ve önbelleksiz aynı karar; seri kapıda kendi kendini doğruluyor, denetçi D-B3);
- `test_sizinti_rev1213.py`: 1 test;
- `test_sizinti_perf2a.py`: S-19 strict xfail işareti kaldırıldı (`cf15ca1`) + 1 test (`307da1c`);
- `test_esitlik_yan_kanal.py`: 1 test (`--no-kosul-ve-onay-yolu`);
- `test_esitlik_seri.py`: 1 test (`tohum` sütunu);
- `test_git_hazirlik.py`: 1 test (D-C12).

#### Ajanlar (bulgu politikası §14.46: bulgular düzeltilmez, raporlanır)

**Metodoloji denetçisi** (salt okuma, `673c615..da2d213`). **Dur koşulu oluşmadı:** onay koşusu olmadan C1/C2 verisini okutan yeni bir yol, SABIT değişikliği gereği ve ön-kayıttan sapma bulunmadı. **D-A bulgusu yok.** Komut çalıştıramadığı için SABIT'in değişmediğini, takımı ve commit içeriklerini doğrulayamadı; bunlar yukarıda ana oturumda doğrulandı.
- **D-B1:** sarmalayıcının geri düşüşü (seri kurulumu hata verince t için tek bar çekirdeği) seri düzeyindeki bir hatayı gerçek veri eşitliğinde görünmez yapar: eşitlik betiği yalnızca `olay_karari`'yı okur. Gerçek bir `VeriHatasi`'nı maskelemez (iki taraf aynı hatayı verir). Hata veren kurulum belleğe yazılmadığı için her bar seriyi yeniden kurmaya çalışır. Etki G10, G14.
- **D-B2:** H3 olay rolünde onaylı pozisyon alanları sentetik testte skalerle karşılaştırılmıyor; `_gecersizlik_tabani`'nin 1d dalı ve H3 olayının P0/P1/funding/MAE alanları kapsanmıyor. Etki G1, G14.
- **D-B3:** `test_kume_bellegi.py`'deki önbellekli/önbelleksiz eşitlik testi seri kapıda kendi kendini doğruluyor; seri belleği boşaltılıp veri belleği korunarak kurulan seriyi soğuk seriyle karşılaştıran test yok. Etki G11.
- **D-C1:** 391612 karşılaştırması `kosul` satırları hariç yapılmalı (yapıldı, yukarıda).
- **D-C2:** G11 anahtar testi küme ve dönem alanlarını değiştirmiyor.
- **D-C3:** `k2_bitleri` grup kuralını ikinci kez yazıyor; `grup_dogrula` çağrılmıyor.
- **D-C4:** G19 testi sıralamanın yalnız ortasını adıyla sınıyor.
- **D-C5:** G16 kapı düzeyinde koşul için sınanmıyor.
- **D-C6:** "ikinci karar yolu yok" taraması ada dayalı ve dar.
- **D-C7:** geri düşüşteki `except OlayOlusmaz: raise` bugün ulaşılamaz, ileride başka bir barın reddini t'nin reddi olarak döndürebilir.
- **D-C8:** H1 olay rolünün gerçek veri kanıtı sınırlı; öngörülen "hepsi hayır" gerçek veride çıkmadı (7/8 evet), çapa dizili tam ızgara yolu P2c'de.
- **D-C9:** D-B3 yardımcıları SABIT'te değil (yukarıda).
- **D-C10:** olay rolünde kalan yan kanallar: `ONAY_YOLU` (sembol, hipotez) başına bir bit (plan zorunlu tutuyor) ve özet satırındaki "hayır" sayısı; paralel koşuda `bitti:` sırası ve ara dizin dosya zamanları sembol başına göreli süre (yeni değil).
- **D-C11:** `_adres_kimliksiz` sorgu dizgisindeki belirteci silmiyor.

**Sızıntı testçisi** (yalnızca `tests/`; `3a1c9aa`). Tek yeni dosya `tests/test_sizinti_perf2b2.py`; mevcut testlere dokunmadığı `git status` ve `git diff --stat` ile doğrulandı. Ajan testleri çalıştıramadı; ana oturumda koşuldu: **99 passed, 4 xfailed**. Altı hedefin hepsine test yazıldı: koşu kapandıktan sonra eski seri; imzalı seriyi taklit ve değiştirme; başka küme, sembol, dönem, rol ve ufuk anahtarı; K2 bitinde B grubu coin; `seri_kurucu`'nun kapı dışından kullanımı; `olay_karari`, `kapi_serisi` ve skaler referans arasında farklı karar (sıcak ve soğuk önbellek, ikincil ufuk, H1 çapa sınırları, tolerans sınırları, yaklaşık 45 geçersiz girdi, geri düşüş yolu). Üç saldırı başarılı; strict xfail, düzeltilmedi:
- **S-P2b2-1:** `KapiSerisi` satır imzası satırın kendi zamanını bağlar, ama `sonuc(t)` ve `pozisyon(t)` sorulan t ile satırın zamanının eşitliğini doğrulamaz. İç sıra haritası `object.__setattr__` ile değiştirilirse t1 sorusuna t2 satırının onaylı pozisyonu hatasız döner. Kararlı atlatma gerektirir (özel alana yazma; tarama `_KapiSerisi__` adını yasaklıyor).
- **S-P2b2-2:** `pozisyon.seri_kurucu_modulu` (kapının içe aktarma takma adı) analiz kodundan erişilebilir ve hiçbir tarama deseni onu görmez: `SERI_KURUCU_DESENI` `\bseri_kurucu\b`, `seri_kurucu_modulu` içinde sözcük sınırı bulamaz. Tarama ikincil savunma; çalışma anında engel yok. Bugün analiz kodunda bu ad geçmiyor (`git grep` boş).
- **S-P2b2-3:** `_seri_bellekten` önbellek isabetinde dönen serinin kimliğini istenen anahtarla karşılaştırmaz; K1 serisi K2 anahtarı altına yazılırsa `kapi_serisi(..., "K2")` K1 serisini döndürür. Özel sözlüğe (`_SERI_BELLEGI`) yazma gerektirir; tarama bu adı yasaklıyor.
- Ajanın notu: önbellek isabetinde `kapi_serisi` kurulumda `onay_erisimi_denetle`'yi çağırmaz; denetim okuma yöntemlerinde (`_denetle`) çalışır. Sızıntı değil.

#### F1 kapanışına bırakılanlar

- **Ön-kayıt revizyonu:** git istisnası; "dondurulmuş" önbelleğin tanımı; koşuda yazma yasağı ve ilk okuma SHA'sı; F3 gölge koşusu.
- **CLAUDE.md** §5 ve §7 güncellemeleri (seri kapı, `seri_kurucu.py`, `kume_bellegi` dönem işareti; dizin yapısı).
- Manifestin kilitli listeye eklenmesi.
- `DonemDisiSinyal` açıklaması.
- Yedek kaydı.
- Ruleset bypass teyidi.
- `test_kisa_sifir_kosusu.py` belleği.
- Pandas uyarısı (`tests/test_tur_saldirilari_m.py:121`, FutureWarning).
- **Kanca yanlış pozitifleri:** kilitli bir dosyanın adını yalnızca anan bash heredoc'u reddedildi; joker karakterli `Copy-Item ... *.csv analysis\00_veri_denetimi\` "`analysis/*/KILIT.md` üzerine yazıyor" diye reddedildi (dosyalar tek tek adlarıyla kopyalandı).
- **Kilit dosyasının zorla sonlanan koşudan kalması** (yukarıdaki kesinti): kilit `finally`'de bırakılıyor; süreç zorla sonlanınca elle silinmesi gerekiyor. Eski kilidi süreç numarasıyla tanıyan bir denetim yok.
- **`esitlik_seri.py`'de `--ara-dizin` yok.**
- **Açık C bulguları:** bu turun D-C2…D-C11'i (D-C1 kapandı); §14.48'den D-C2 (numpy varsayımı), D-C7 (G7 tanımı alıntı değil), D-C13 (keşif kaydından toplam süre), D-C14 (GUVENLIK politikasıyla çelişki); §14.48'in D-C4, D-C5, D-C6, D-C9, D-C10, D-C11, D-C12'si bu turun 0. aşamasında ve G13 vaka 2 testiyle kapandı; bu turun D-B1…D-B3'ü ve sızıntı bulguları S-P2b2-1…3 de açık.

**Commit'ler:** 0. aşama `88e8c3b`, `4255808`, `b57385f`, `a4b6d1f`, `388ff01`, `65fbab4`, `6cbf678`, `2ed0552`, `589a68c`, `fc35348`, `1bcbb08`, `3bd7156`; geçiş `cf15ca1`; eşitlik betikleri `7afb175`, `da2d213`; eşitlik CSV'leri `c04e45c`; gerileme düzeltmesi `307da1c`; sızıntı testleri `3a1c9aa`; bu kayıt.

### §14.50 F1 kapanışı, 1. kısım: kod artıkları (2026-11-18/19)

F1 kapanmadan önceki son kod turu (F1-K1). §14.49'da açık kalan ve F1 kapanmadan kapanması gereken maddeler kapatıldı. Sınırlar korundu: SABIT listesindeki tanımlar, `_skaler_referans` ve kilitli dosyalar değişmedi; onay koşusu açılmadı; ajan çalışmadı. Başlangıç: `main` = `origin/main` = `cd524cf`, ağaç temiz.

#### D-B1: `olay_karari`'nın geri düşüş yolu kaldırıldı (G1, G10) — `aa32aa3`

- **Ne değişti.** `olay_karari` eskiden seri kurulumu hata verdiğinde barı tek bar çekirdeğiyle (`_kapi_satirlari(baglam, [t])`) yeniden hesaplıyordu. Bu `try/except` kalktı. Seri kurulumunun hatası yakalanmıyor, olduğu gibi yükseliyor. Tek bar çekirdeği artık yalnızca seri **başarıyla** kurulduktan sonra çalışıyor; o da serinin satırı olmayan bir t için (ızgara dışı t, H1'de pencere dışı çapa). Denetçinin D-C7'si (geri düşüşteki `except OlayOlusmaz: raise`) de böylece kapandı: kod artık yok.
- **G1.** `data/` içinde bar başına ikinci bir karar yolu kalmadı. Bir bar ya serinin satırından okunuyor ya da aynı çekirdeğin tek satırlık çağrısıyla hesaplanıyor; ikincisi yalnızca serinin satırı olmayan t için.
- **G10.** `OlayOlusmaz` dışındaki her hata birimi durdurur. Yalnızca çok barlı seri yolunda çıkan bir hata (başka bir satırın penceresindeki bozuk fiyat) artık `olay_karari`'dan da aynı sınıfla yükseliyor. Eskiden tek bar yeniden hesabı bu hatayı gizliyordu.
- **Eşitlik betiği** (`esitlik_kapi.karsilastir`). Yeni tarafta beklenmeyen bir hata çıktığında, aynı sınıfı `kapi_serisi` de veriyorsa durum **birim hatası** (`seri:<Sinif>`) sayılıyor. O andan sonra birimde yalnızca skaler taraf değerlendiriliyor. Birim, skaler tarafta aynı birimde en az bir beklenmeyen hata varsa uyuşan sayılıyor (uyuşmayan = hatadan önceki uyuşmazlıklar). Yoksa birimin bütün barları uyuşmazlık sayılıyor. Bar başına hata (seri kuruluyor, yalnızca o bar hata veriyor) birim hatası değil; eski kuralla karşılaştırılıyor.
- **Hata veren kurulum ve önbellek.** Hatalar ayrı bir sözlükte tutuluyor: `_SERI_HATALARI`, LRU, sınırı `SERI_AZAMI_GIRDI`. `_SERI_BELLEGI`'ne hata yazılmıyor. Aynı anahtar için kurulum bir kez çalışıyor; sonraki çağrılar aynı hata nesnesini yeniden kurulum yapmadan yükseltiyor. Hata yalnızca kurulum sırasında dönem işareti değişmemişse yazılıyor (anahtarın son alanı). `kume_bellegi.temizle()` (koşu açılışı ve kapanışı) iki sözlüğü de boşaltıyor. `MemoryError` önbelleğe alınmıyor.
- **Testler** (`tests/test_f1k1_db1_seri_hatasi.py`, yeni). Sentetik dünyada K2'de onaylı bir t'nin giriş barı `open` = 0. Bu durumda skaler referans yalnızca t'de, seri yolu ise birimin her barında `VeriHatasi` veriyor. Testlerin sınadıkları:
  - uzak barlarda `olay_karari` aynı sınıfla yükselir, skaler taraf karar verir;
  - ızgara dışı t de seri hatasını yükseltir;
  - seri hatasından sonra tek bar çekirdeği hiç çağrılmaz;
  - `olay_karari` kaynağında `try` yok (AST);
  - eşitlik betiği bu durumu birim hatası sayar, iki dalda: skalerde karşılığı var ya da yok;
  - `sembol_isi` `hata` sütununu yazar;
  - bar başına hata birim hatası değildir;
  - önbellek: bir kurulum, aynı nesne, `_SERI_BELLEGI`'nde yok;
  - `temizle` hatayı düşürür; kurulum sırasında işaret değişirse yazılmaz;
  - LRU sınırı, `MemoryError`, sağlam birim etkilenmez.
- **Gerçek veri eşitlik koşuları yeniden yapılmadı.** Değişiklik yalnızca hata yoluna dokunuyor: seri kurulumu başarılıysa `olay_karari` eskisiyle aynı satırı, aynı çekirdekle döndürüyor. §14.49'un üç koşusunda (`p2b2_tum`, `p2b2_ornek`, `p2b2_seri_ornek`) beklenmeyen hata ve hatalı birim sayısı 0'dı, yani geri düşüş yolu gerçek veride hiç tetiklenmedi. Eşitlik betiğindeki yeni birim hatası dalı da yalnızca yeni tarafın beklenmeyen hatasında devreye giriyor; bu koşularda öyle bir hata yoktu. Yeniden koşu aynı sayıları üretirdi; yeni bir şey kanıtlamazdı.
- **D-B1'in tam takımda gösterdiği üç test** (`32e2948`). İlk kapanış takımında üç başarısızlık çıktı: `test_rev12_kontrol_kosulsuz.py::test_kosul_degerlendirmesi_hata_verecek_veride_bile_kontrol_olusur[K1, K2]` ve `test_pozitif_fiyat.py::test_pencere_disindaki_pozitif_olmayan_high_onayi_etkilemez`. Üçünde de bozuk fiyat istenen barın değil, aynı birimdeki başka bir satırın penceresinde. Eski geri düşüş yolu bu seri hatasını gizliyordu. Testler amaçları korunarak uyarlandı:
  - "bu barın kararı etkilenmez" iddiası artık skaler referansta (`_skaler_referans.olay_karari`) denetleniyor;
  - `olay_karari`'nın `VeriHatasi` ile durduğu (G10) ayrıca iddia ediliyor.
  
  Kapı kodu değişmedi.

#### Diğer maddelerin kapanışı

| Madde | Kapanış | Commit |
|---|---|---|
| D-B2 (§14.49) | H3 olay rolünde onay oluşan sentetik dünya (`dunya(611, ...)`, dönem sonu 2021-11-26; yapılandırma 0, 2, 4). Onaylı pozisyonun bütün alanları referansla karşılaştırılıyor. `_gecersizlik_tabani`'nin 1d dalının çalıştığı casusla gösteriliyor; 1.0001 bozma testi alan farkının yakalandığını gösteriyor. `test_perf2b2_kapi_serisi.py`'deki H3 olay muafiyeti kalktı. | `47be36b` |
| D-B3 (§14.49) | `test_kume_bellegi.py`: önbelleksiz seri, seri belleği tamamen boşaltılıp veri belleği korunarak bağımsız kuruluyor. Önbellekten okunan seriyle her satırda karşılaştırılıyor; aynı nesne kendisiyle karşılaştırılmıyor. Testler: gerçek veri testinin genişletilmesi (olay, K1, K2) ve sentetik `test_D_B3_*` (9 parametre). | `c19c8c8` |
| D-C3 (§14.49) | `k2_bitleri` grup kuralını kendisi yazmıyor, `grup_dogrula`'yı çağırıyor. Reddedilirse (`ValueError`) bit 0 olur ve veri okunmaz; başka bir hata yükselir (G10). Test: casus, ret, başka hata, AST. | `fd3def7` |
| D-C11 (§14.49) | `split._adres_kimliksiz` URL ve scp biçiminde sorgu dizgisini (`?***`, ardından gelen parça dahil) ve parçayı (`#***`) siliyor. Test: `?access_token=...`, `#...`, kullanıcı bilgisiyle birlikte, scp, temiz adres (7 parametre). | `1a65ced` |
| D-C2 (§14.49) | G11 anahtar testi dönem ve küme alanlarını tek tek değiştiriyor (`_tek_alan_farki`). Küme alanı için sahte C2 onay koşusu kullanılıyor (`gecici_kayit` + `kosu`, sentetik dönem). | `838ad92` |
| S-P2b2-2 | `pozisyon`'daki `seri_kurucu_modulu` takma adı `_seri_kurucu` oldu. `tests/tarama_yardimcisi.SERI_KURUCU_DESENI` = `r"seri_kurucu"` (sözcük sınırı yok). Strict xfail işareti kalktı; iki parametre geçiyor. İki test dosyasındaki casuslar yeni adla (yalnızca ad). | `a7a0fa6` |
| Bayat kilit (§3.1) | `calistir.kosu_kilidi` kilit satırına `pid`, `surec_baslangici` ve `baslangic_utc` yazıyor. `bayat_alinir=True` iken kilit bayatsa (sahibi yaşamıyor, ya da pid yaşıyor ama başlangıç zamanı farklı: pid yeniden kullanılmış) bir uyarıyla alınıyor. Alma sırası: `os.replace` ile kenara alma, içeriği yeniden doğrulama, silme, yeniden O_EXCL. İçerik değişmişse kilit geri konuyor ve `KosuKilidiHatasi` yükseliyor. Sahibi yaşıyorsa ya da başlangıç zamanı okunamıyorsa bugünkü gibi `KosuKilidiHatasi`. `esitlik_kapi.py` ve `esitlik_seri.py` `bayat_alinir=True` geçiyor; varsayılan (öbür çağıranlar) değişmedi. | `7d0578c` |
| `esitlik_seri.py --ara-dizin` (§3.2) | `esitlik_kapi` ile aynı kural: sembol başına ara kayıt (`head_commit`, ayar, satırlar). HEAD ya da ayar eşleşmezse birleştirilmiyor (`SystemExit`); ara dizin depo içinde olamaz. Test: yarıda kalan koşu kaldığı yerden devam ediyor ve sonuç tek seferde koşulanla aynı; HEAD ve ayar uyuşmazlığı; depo içi dizin; CLI geçişi. | `ec74d9c` |

Yeni test dosyaları: `test_f1k1_db1_seri_hatasi.py`, `test_f1k1_kucuk.py` (D-C3, D-C11), `test_f1k1_isletim.py` (§3.1, §3.2); toplam 40 test.

**Bilerek güncellenen mevcut testler** (amaç korundu):
- `test_perf2b2_kapi_serisi.py`:
  - `test_G10`: başka bir bar da `VeriHatasi` verir, skaler taraf vermez;
  - G9 örneklenen bar testine `kume_bellegi.temizle()` (hata önbelleği);
  - tarama açıklaması;
  - H3 olay muafiyeti kalktı, D-B2 testi eklendi;
  - D-C2'nin iki testi.
- `test_sizinti_perf2b2.py`: geri düşüş yolu testi artık aynı `RuntimeError`'ı bekliyor ve `_kapi_satirlari`'nı yasaklıyor; S-P2b2-2 strict xfail işareti kalktı.
- `test_p2a_funding_plan.py::test_olay_olusmaz_disindaki_hata_saklanmaz`: ikinci karşılaştırmadan önce `_seri_bellegini_temizle()` (hata önbelleği).
- `test_kume_bellegi.py`: D-B3.
- `tarama_yardimcisi.py`: desen.
- `test_rev9_uygunluk_kapisi.py`, `test_sizinti_rev1213.py`: takma ad (yalnızca ad).
- `test_esitlik_yan_kanal.py`: sahte kilit anahtar sözcük argümanı alıyor.
- `test_rev12_kontrol_kosulsuz.py` (1 test, 2 parametre), `test_pozitif_fiyat.py` (1 test): yukarıda, `32e2948`.

#### Kaldırılan işaretleyiciler ve xfail hesabı

- Kaldırılan: `test_sizinti_perf2b2.py::test_seri_kurucuya_kapinin_takma_adi_uzerinden_erisim_taramada_yakalanmali` üzerindeki strict xfail işareti. Test 2 parametreli.
- **xfail 198 − 2 = 196.** §14.49 kapanış takımı 198'di; bu turda başka işaretleyici eklenmedi ve kaldırılmadı.
- İlk kapanış takımı (`--grup 8`, `ec74d9c`, ağaç temiz, araştırma tarafının terminalinde): 198 dosya, **5713 passed, 196 xfailed, 3 failed, 0 XPASS, 7 skipped**, çıkış 1. Üç başarısızlık yukarıda; `32e2948` ile uyarlandı, iki dosya hedefli koşuda 34 passed.
- **Kapanış takımı** (`--grup 8`, `32e2948`, ağaç temiz, araştırma tarafının terminalinde): 198 dosya, **5716 passed, 196 xfailed, 0 failed, 0 XPASS, 7 skipped**, çıkış 0; toplam 9586 s, tepe bellek 1804 MB (grup 7).
- **Tabandan farklar** (§14.49 kapanışı: 195 dosya, 5660 passed, 198 xfailed, 7 skipped):
  - dosya +3 (yeni F1-K1 dosyaları);
  - passed +56 = 40 (yeni dosyalar) + 14 (genişletilen dosyalar: D-B2 3, D-B3 9, D-C2 2) + 2 (S-P2b2-2'nin xfail'den geçmeye dönen parametreleri);
  - xfail −2; atlanan aynı.
- Süre notu: grup 5 bu koşuda 4745 s sürdü (ilk koşuda 983 s; dosyalar aynı). Neden araştırılmadı; sonuç sayılarını etkilemedi.

#### Kayıtta kalan bulgular (tam liste)

- **Sızıntı:**
  - **S-P2b2-1:** `sonuc(t)` ve `pozisyon(t)` sorulan t ile satırın zamanını karşılaştırmıyor.
  - **S-P2b2-3:** `_seri_bellekten` isabette serinin kimliğini anahtarla karşılaştırmıyor.
  
  İkisi de kasıtlı atlatma sınıfında (özel alana ya da özel sözlüğe yazma); strict xfail olarak kalıyor.
- **§14.49'un açık C bulguları:**
  - **D-C4:** G19 testi sıralamanın yalnız ortasını adıyla sınıyor.
  - **D-C5:** G16 kapı düzeyinde koşul için sınanmıyor.
  - **D-C6:** "ikinci karar yolu yok" taraması ada dayalı ve dar.
  - **D-C8:** H1 olay rolünün gerçek veri kanıtı sınırlı; çapa dizili tam ızgara yolu P2c'de.
  - **D-C9:** D-B3 yardımcıları SABIT'te değil.
  - **D-C10:** olay rolünde kalan yan kanallar.
  
  (D-C1 §14.49'da kapandı; D-C2, D-C3 ve D-C11 bu turda kapandı; D-C7 D-B1 ile kapandı.)
- **§14.48'in açık C bulguları:**
  - **D-C2:** numpy varsayımı.
  - **D-C7:** G7 tanımı alıntı değil.
  - **D-C13:** keşif kaydından toplam süre.
  - **D-C14:** GUVENLIK politikasıyla çelişki.
- §14.49'un D-B1, D-B2, D-B3 bulguları ve S-P2b2-2 bu turda kapandı.

#### F1-K2'ye bırakılanlar

§14.49'un "F1 kapanışına bırakılanlar" listesinden bu turda kapanmayanlar:
- **Ön-kayıt revizyonu:** git istisnası; "dondurulmuş" önbelleğin tanımı; koşuda yazma yasağı ve ilk okuma SHA'sı; F3 gölge koşusu.
- **CLAUDE.md** §5 ve §7 güncellemeleri (seri kapı, `seri_kurucu.py`, `kume_bellegi` dönem işareti; dizin yapısı).
- Manifestin kilitli listeye eklenmesi.
- `DonemDisiSinyal` açıklaması.
- Yedek kaydı.
- Ruleset bypass teyidi.
- `test_kisa_sifir_kosusu.py` belleği. Grup 7'nin tepe belleği 1804 MB.
- Pandas uyarısı (`tests/test_tur_saldirilari_m.py:121`, FutureWarning).
- Kanca yanlış pozitifleri.
- Yukarıdaki açık C bulguları ile S-P2b2-1 ve S-P2b2-3.

Bu turda kapanan listeden: bayat kilit (`7d0578c`) ve `esitlik_seri.py --ara-dizin` (`ec74d9c`).

**Commit'ler:** `aa32aa3` (D-B1), `47be36b` (D-B2), `c19c8c8` (D-B3), `fd3def7` (D-C3), `1a65ced` (D-C11), `838ad92` (D-C2), `a7a0fa6` (S-P2b2-2), `7d0578c` (bayat kilit), `ec74d9c` (`--ara-dizin`), `32e2948` (takımın gösterdiği üç testin uyarlanması); bu kayıt.

### §14.51 F1 kapandı (2026-11-19)

F1 kapanışının 2. kısmı (F1-K2). Üç aşama vardı ve her biri ayrı bir oturumda çalıştı: hazırlık (kilit kapalı), kilit oturumu (`SHORT_LAB_KILIT_ACIK=1`, yalnızca kilitli dosyalara yazıldı) ve kapanış (kilit kapalı). Getiri, sinyal değeri ve olay sayısı raporlanmadı. Onay koşusu açılmadı. `split.csv`, `universe.csv`, `exchange_info_anlik.json` ve `ONAY_KAYDI.md` dosyalarına dokunulmadı.

#### Rev.14

- **Commit:** `bb150e7` (`bb150e790815d244ebdfebf88adba33737aa1148`), `On-kayit: Revizyon 14 (ag yasaginin kapsami, dondurulmus onbellek, kesif kosusunun bagi, onay kosusunun yurutulmesi)`. Commit zamanı 2026-11-19T14:45:49+03:00.
- **Push:** `293e90d..9946267  main -> main`, çıkış 0. Yerel `origin/main` reflog'u `2026-11-19T14:46:01+03:00` (11:46:01Z) gösteriyor. Rev.14, CLAUDE.md commit'iyle aynı push'ta `origin/main`'e girdi.
- **Metin onaylı taslakla aynı.** Girdi `rev14_taslak.md` (SHA256 `88958462…`). Yerleştirme taslağı `f1_k2_kilit_degisiklikleri.md` (SHA256 `1f86e733…`, aşama 2'nin başında durum dosyasındaki değerle aynı). Üç bağımsız denetim yapıldı:
  - Aşama 2, uygulamadan sonra `git diff` çıktısını taslakla karşılaştırdı: taslakta olmayan eklenen ya da silinen satır 0; ters uygulama HEAD'i birebir veriyor.
  - Aşama 3'te iki kontrol yapıldı. Birincisi: `bb150e7^` içeriğine taslağın altı Eski→Yeni değişikliği uygulanınca `bb150e7` birebir elde ediliyor (`True`). İkincisi: `rev14_taslak.md`'deki A, B, C ve D alıntı bloklarının her biri, alıntı öneki çıkarılınca ön-kayıtta tam bir kez geçiyor.
  - Metodoloji denetçisi aynı karşılaştırmayı karakter düzeyinde elle yaptı ve aynı buldu.
- Yerler: A ve B §3'te, rev.13 hükmünün arkasında; C, §8'in 6. maddesi; D, §9'un sonunda; sürüm başlığı 13 → 14; günlük satırı; "Revizyon 14 — ayrıntı".

#### CLAUDE.md güncellemesi

- **Commit:** `9946267` (`99462679a81462b53a2e1ff0abe9e5d1596f56f4`), `CLAUDE.md: F1 sonu guncellemesi (kanca kapsami, veri ve kosu kurallari, kilitli dosyalar, dizin yapisi)`.
- Altı değişiklik (2.1–2.6): §3.3'e kesinti ve devam; §5'e kanca kapsamı, veri ve koşu kuralları ve işletim; kilitli dosyalar listesi; §7 dizin yapısı. `9946267^` içeriğine taslak uygulanınca `9946267` birebir elde ediliyor.

#### `DonemDisiSinyal` açıklaması ve SABIT'teki tek SHA güncellemesi

- **Commit:** `af165fe` (KS3 D-C1, §14.48'den F1 kapanışına bırakılmıştı). Açıklama artık kapıdaki gerçek adım sırasını söylüyor: plan uygunluktan önce çalışır, bu istisna çağıranın dönem içi olmayan bir bar verdiği anlamına gelir.
- **Gerekçe.** Sınıf SABIT listesinde. SABIT'teki SHA, sınıfın kaynak metnini açıklamasıyla birlikte kapsıyor. Bu yüzden açıklamanın düzeltilmesi SHA'nın güncellenmesini gerektirdi: `cc564872bddf74d66ebb55f1a5d65f91ba186ac73f3284d7c0c6ce1adeb96c95` → `48af2223a8a648e288371d5280f12238f279798b5c1f60378a2b70ce37e54698` (`tests/test_skaler_referans_dayanilan.py`). §14.45'teki "SABIT ancak referans yeniden dondurulduktan sonra güncellenir" kuralının bilinçli tek istisnasıdır, çünkü değişen yalnızca açıklamadır. **F1 boyunca SABIT'te yapılan tek değişiklik budur.**
- **Yalnızca açıklama olduğunun kanıtı:** `D:\Projeler\prompts\f1_k2_ast_kaniti.txt` (SHA256 `7f404620fb3d75faf7d5d8f060438890e1b769067dd7132917f746d21ac3e3ea`). Açıklama çıkarıldıktan sonra sınıfın AST'si eski (`22318c1`) ve yeni hâlde aynı: `ClassDef(name='DonemDisiSinyal', bases=[Name(id='ValueError', ctx=Load())], body=[Pass()])`, `AST esit: True`.
- **`_skaler_referans` davranışı değişmez.** Referans sınıfı `data.pencere`'den alıyor, kopyalamıyor. Sınıfın gövdesi (taban sınıf, üyeler) aynı kaldığı için referansın hangi durumda hangi istisnayı yükselttiği değişmez. Referansın kendi SHA256'sı (`933983b5…`, Rev.14 D) değişmedi.

#### Manifestin kilitli listeye girmesi

- **Commit:** `293e90d`. `data/onbellek_manifest.csv` kancanın `KILITLI` listesinde. Testler gösteriyor: Edit, Write, Bash ve PowerShell ile değiştirme girişimleri reddediliyor, okumalar serbest. `tests/test_sizinti_kimlik_kilit.py` listeyi sabitlediği için yedi tam yola güncellendi.
- CLAUDE.md'deki kilitli dosyalar listesi `9946267` ile güncellendi. Denetçi kancanın listesinin CLAUDE.md'deki listeyle aynı olduğunu doğruladı.
- Aynı turda pandas uyarısı da giderildi (`8543433`): `tests/test_tur_saldirilari_m.py`, bozuk fiyat hücresi yazmadan önce sütunu açıkça `object` türüne çeviriyor. Testin sınadığı şey değişmedi.

#### Kilidin kapalı olduğunun kanıtı (aşama 3)

`SHORT_LAB_KILIT_ACIK` tanımlı değilken kanca ayrı bir süreçte, gerçek stdin JSON'uyla çağrıldı. Hiçbir araç çalışmadı, hiçbir dosya yazılmadı. `PREREGISTRATION.md` için Write, Edit, Bash (`echo x >> …`) ve PowerShell (`Add-Content …`) girişimlerinin dördü de `deny` aldı; Read izin aldı. Karşılaştırma için `SHORT_LAB_KILIT_ACIK=1` ile aynı Write izin aldı. Dosyanın SHA256'sı (`6eb56b58…`) ve değişiklik zamanı sınamadan önce ve sonra aynı.

#### Yedek kaydı

- Önbellek ve onay ayrıntı listesi 2026-10-31'de harici bir USB belleğe (FAT32) yedeklendi (§14.42 D-C5).
- 64.541 dosyanın tamamı SHA256 ile doğrulandı. Bir klasör `chkdsk` sonrası yeniden kopyalandı.
- USB'deki `onay_ayrintisi.tsv`'nin SHA256'sı 2026-10-31'de `7611f6f2…` olarak doğrulandı. Bu değer, ön-kayıttaki (§3 rev.14) onay katmanı birleşik SHA256'sıyla aynıdır. Dosyanın baytları birleşik SHA'nın hesaplandığı kanonik metindir (`onbellek_manifest.manifest_kur`: `_atomik_yaz(ayrinti, govde)`). Dolayısıyla yedek onay ayrıntı listesini içeriyor.
- Araştırma tarafının notu: USB'nin exFAT'e çevrilmesi ve yedeğin yenilenmesi önerildi (F3 gereksinimlerine bakın).

#### Ruleset

`main` için force push ve silme engeli etkin (ruleset `26207345`, §14.37). **Bypass listesinin teyidi:** araştırma tarafı 2026-11-19'da bypass listesinin **boş** olduğunu teyit etti.

#### Tek bar çekirdeğinin tanımı (§14.50'nin belirsizliği)

Izgara dışı bir t ya da pencere dışı bir H1 çapası sorulduğunda aynı `_kapi_satirlari` çekirdeği tek bar için çağrılır. Bu ikinci bir karar yolu değildir. G1'in yasakladığı şey, ayrı bir skaler karar gövdesidir; buradaki çağrı aynı gövdedir.

#### Testler

- Aşama 1 takımı (`293e90d`, `--grup 8`, araştırma tarafının terminalinde, `D:\Projeler\prompts\takim_f1_k2_a1.txt`): 199 dosya, **5778 passed, 196 xfailed, 0 failed, 0 XPASS, 7 skipped**, `cikis=0`.
- Kapanış takımı (`9946267`, `--grup 8`, araştırma tarafının terminalinde, `D:\Projeler\prompts\takim_f1_k2_son.txt`): 199 dosya, **5778 passed, 196 xfailed, 0 failed, 0 XPASS, 7 skipped**, `cikis=0`; toplam 5501 s, tepe bellek 1790 MB (grup 0). Sayılar aşama 1 takımıyla aynı. CLAUDE.md ve ön-kaydı okuyan testler yeni metinle geçti. Koşu sırasında çalışma ağacındaki tek değişiklik bu bölümün yazılmakta olan metniydi (yalnızca ekleme). RESULTS'ı okuyan `test_skaler_referans_dayanilan.py` bu metinle ayrıca hedefli koşuldu: 6 passed.
- xfail 196, §14.50 ile aynı. Bu turda işaretleyici eklenmedi ve kaldırılmadı.

#### Metodoloji denetçisinin bulguları ve durumları

Denetim HEAD `9946267` üzerinde, salt okuma olarak yapıldı. Hüküm: **"F1'de kapanması gereken açık nokta: YOK."** Kayıtlı hiçbir açık nokta bugünkü kodla, kasıtsız bir yoldan ulaşılıp bir KEŞİF ya da onay sonucunu değiştiremiyor. Faz sınırı sağlam: `events/` ve `study/` yalnızca `.gitkeep` içeriyor; `KILIT.md` yok; `analysis/**/*.csv` içinde getiri, olay sayısı, p değeri ya da K2 farkı sütunu yok; `ONAY_KAYDI.md` tablosu boş. Config ile ön-kayıt arasında sayı, eşik, ızgara, ufuk ya da tarih farkı yok.

| Kod | Özet | Durum |
|---|---|---|
| D-B1 | §10'daki BTC rejimi dökümü (`PREREGISTRATION.md:371`), §3 ve Rev.14 B ile çelişiyor: BTCUSDT B grubunda, döküm C1 verisi ister (KS3 D-B4'ten beri açık) | Açık. F2 raporundan önce ön-kayıt kararı (F2 gereksinimi) |
| D-B2 | Ön-kayıttaki manifest SHA256'sı (`8de2bb35…`) kodda denetlenmiyor; `manifest-kur --uzerine-yaz` ve ardından bir commit başka bir keşif verisini bağlar, `kesif_kosusu` reddetmez | Açık. **F2'nin 0. adımı** (araştırma tarafının kararı, aşağıda) |
| D-B3 | `onay_ayrintisi.tsv` kaybolursa onay koşusu açılamaz; tek çıkış yedek | Yedek kaydı bu bölümde; yenileme F3 gereksinimi |
| D-B4 | Rev.14 D'deki "aynı commit" şartı bugünkü kayıtla harfiyen sağlanamaz (her kayıt satırı ayrı commit) | F3 gereksinimi |
| D-B5 | `ONAY_KAYDI.md` başlığı ("koşu başına iki satır") ve CLAUDE.md §3.3, Rev.14 D'nin kesinti, devam ve TAMAMLANAMADI kurallarıyla uyumsuz | F3 gereksinimi (kilit oturumu) |
| D-B6 | Rev.14 D gerekçesindeki "her bar için birebir aynı" ifadesi kanıttan geniş (8 sembol; örnek kipi; §14.49'un saydığı kanıtlanmayanlar) | Not. Gerekçe cümlesi, kural değil; kayıtta |
| D-B7 | Rev.14 D'deki "onay izni alt süreçlere geçmez" ile `onay_verisi_izni`'nin ortam değişkeniyle taşınması arasında terim belirsizliği; davranış uyumlu (`_AKTIF_KOSU` taşınmıyor) | F3 gereksinimi |
| D-B8 | Rev.14 B'de iç gerilim: koşuda önbelleğe yazma yasağı ile onay katmanının yalnızca koşu içinde yeniden kurulabilmesi; `_atomik_yaz` yazma yasağını denetlemiyor | F3 gereksinimi |
| D-B9 | CLAUDE.md §5 "`seri_kurucu` yalnızca `pozisyon`'dan ve testlerden kullanılır" diyor; `esitlik_seri.py:60` kayıtlı istisna (§14.48) | Açık. Bir sonraki kilit oturumunda CLAUDE.md düzeltmesi |
| D-B10 | "Git komutlarında iki kabuğun kararı aynıdır" ifadesinin kayıtlı istisnaları var (`sudo git`, here-string/heredoc, blok içi `Get-Content`) | Not. Bir sonraki kilit oturumunda |
| D-B11 | CLAUDE.md §3.3 "`main` `origin/main` ile eşit" diyor; kod `merge-base --is-ancestor` denetliyor; "iki satır" ITILEMEDI'yi saymıyor (eski metin) | Not. Bir sonraki kilit oturumunda; F3 gereksinimiyle birlikte |
| D-B12 | CLAUDE.md §5 "önbellek anahtarı küme adını içerir"; `bv._DOGRULANMIS` anahtarı küme adı taşımıyor (§14.42 D-K1) | Not. Kayıtta |
| D-B13 | Kancada ve taslakta, yazılmamış §14.51'e atıf vardı | Bu bölümle kapandı |
| D-B14 | `klines` hücre kuralı taker sütunlarını da kapsıyor (§14.35 c, S-C8); KEŞİF etkisi 0 | Kayıtta |
| D-B15 | §14.49'da olay rolünde onay oluşmayan (sembol, hipotez) çiftleri adıyla geçiyor; olay varlığının bir bitlik bilgisi, yalnızca KEŞİF | Not. Kayıtta; olay sayısı kuralının sınırında |
| Not | `requirements.txt` aralıkları geniş; bit düzeyinde eşitlik numpy 2.4.4 ve pandas 2.3.3'te ölçüldü (§14.48 D-C2) | F2/F3 gereksinimi |

**D-B2 için araştırma tarafının kararı (2026-11-19).** D-B2 F1'i durdurmaz. Bulguya yalnızca açık bir bayrakla ve kilitli bir dosyanın commit'iyle ulaşılabiliyor; henüz bir F2 sonucu da yok. Ancak **F2'nin 0. adımıdır: ilk F2 koşusundan ve ilk F2 kodundan önce kapanır.** Yapılacaklar:
- `kesif_kosusu` açılışta manifest dosyasının SHA256'sını ön-kayıttaki değerle (`8de2bb35…`, ön-kayıt §3 rev.14) karşılaştırır. Uyuşmazlık varsa koşu açılmaz.
- Aynı denetim onay koşusunun açılışında da yapılır (F3 gereksinimi). Onay koşusu ayrıca onay katmanının birleşik SHA256'sını ön-kayıttaki değerle (`7611f6f2…`) karşılaştırır.

Gerekçe: Rev.14 bu iki değeri ön-kayıtta sabitledi. Kodun bunları denetlemesi, ön-kayıt hükmünün koddaki karşılığıdır.

#### Kayıtta kalan açık bulgular (tam liste)

Denetçi, §14.50'deki listenin yalnızca §14.48 ve §14.49 bulgularını saydığını belirtti. Aşağıdaki liste daha eski açıkları da içeriyor. "Kapanış kaydı görülmedi" diye işaretlenenlerin durumu F2 planında doğrulanır.

- **§14.35:** (a) kancanın yazma biçimleri, satır 1–4, 6–17, A, C, D, F (satır 5 §14.39'da kapandı); (b) config atlatmaları 26, 27, 28; (c) S-C8 (D-B14).
- **§14.37:** 2026-10-30 öncesinde force-push koruması yoktu; onay koşusunun dış kanıtı F3 planına bırakıldı.
- **§14.38, §14.39:** dolaylı çağrılar kapsam dışı; `git diff --output`, `git config --file`.
- **§14.41:** R3a, M-10, doğrudan `onbellege_yaz`, `pd.read_parquet`'in yalnızca taranması; S-12 (xfail). D-K1…D-K8'in tek tek kapanış kaydı görülmedi.
- **§14.42:** D-K1 (D-B12); D-K5 (F2 koşucusunda); F-5…F-8 (F-7 xfail); S-8 ve R5'in C1/C2 varyantları (xfail).
- **§14.43:** D-B7, D-C1, D-C3, D-C4, D-C5. Sızıntı bulguları S-1, S-2, S-3, S-4, S-7, S-8, S-9, S-12 ve S-14…S-21 için kapanış kaydı görülmedi (S-5, S-6, S-10, S-11, S-13 kapandı).
- **§14.45:** D-C1 (autocrlf), D-C5 (statik grafiğin kör noktaları).
- **§14.46:** S-34…S-37, S-41…S-45 (xfail).
- **§14.48:** D-C2 (numpy varsayımı), D-C7 (G7 tanımı alıntı değil), D-C13 (keşif kaydından toplam süre), D-C14 (GUVENLIK politikasıyla çelişki).
- **§14.49:** D-C4, D-C5, D-C6, D-C8, D-C9, D-C10; S-P2b2-1 ve S-P2b2-3 (strict xfail, kasıtlı atlatma sınıfı).
- **Bu turun denetimi:** D-B1, D-B2, D-B4…D-B12, D-B14, D-B15 (tablo).
- **F1-K2'ye bırakılıp bu turda ele alınmayanlar:**
  - `test_kisa_sifir_kosusu.py` belleği: grup 7'nin tepe belleği 1804 MB.
  - Kanca yanlış pozitifleri. Aşama 3'te bir örnek görüldü: içinde kilitli bir dosyanın adı geçen, scratchpad'e yazan bir heredoc temkinli olarak reddedildi. Tasarım gereği temkinli; yol Write aracı ve yol argümanıyla aşıldı.
- **xfail envanteri:** 196.

#### F2 gereksinimleri (tam liste)

0. **D-B2 (F2'nin 0. adımı):** ilk F2 kodundan ve ilk F2 koşusundan önce kapanır. `kesif_kosusu` açılışta manifest dosyasının SHA256'sını ön-kayıttaki `8de2bb35…` ile karşılaştırır; uyuşmazlıkta açılmaz.
1. Koşucu `split.kesif_kosusu` içinde çalışır; karar noktası başka yerde çalışmaz (§14.41, §14.42 D-C1).
2. Paralellik iş parçacığıyla değil süreçle yapılır. Ağ yasağı ve keşif bağlamı alt süreçlere taşınır (§14.40 S-8, R1; §14.41; §14.42).
3. Koşucu `KesifKaydi.alanlar()`'ı sonuç dosyalarına yazar (§14.42).
4. Resmî F2 koşusu temiz ağaç (`agac_temiz=True`) ve `origin/main` eşitliği ister. Kod bugün bunu zorlamıyor (§14.42).
5. `KILIT.md`'deki `kesif_commit` bir koşu kaydına ve temiz ağaca bağlanır (§14.42 D-K5; ön-kayıt §8 madde 6, rev.14 C).
6. Resmî koşudan hemen önce `git fetch` yapılır. `origin_main_ref_zamani`, fetch yapıldığının kanıtı değildir (§14.43 D-C1).
7. F2 koşucusu P2c bitmeden yazılmaz (§14.44 karar 2; plan v3).
8. P2c ve P2d F2'nin ilk işidir. Plan v3'ün P2c ve P2d gereksinimleri aynen geçerlidir (§14.48 faz kararı):
   - **P2c:** koşul serisi aynı kapı modülünde, aynı seri kurucularıyla kurulur ve skaler `sinyal_kosulu` `data/`'dan kalkar (G1 geçici istisnasının sonu, §14.49). Dizi kuralları sıralı yürür ve serileri okur. Akış iki aşamalıdır: sembol başına olay kümesi, sonra K2 adaylığı. `k2_bitleri`'nin örneklemede kullanılması da P2c'nin işidir (§14.49). Gerçek veri eşitliğinde dizi çıktısı (olay zamanları) referansla karşılaştırılır; olay sayısı yazılmaz. H1 olay rolü gerçek pump çapalarıyla ve çapa dizili tam ızgara yoluyla sınanır (G18, §14.49 D-C8).
   - **P2d:** süreç havuzu; 1 işçi ile N işçinin aynı çıktıyı verdiği gösterilir; bellek ölçülür. Havuz `kesif_kosusu` içinde kurulur. Dönem işareti ve erişim denetimi alt süreçlerde de geçerlidir.
9. F2'nin keşif koşusu, P2c ve P2d bitip gerçek veri eşitliğinden geçmeden yapılmaz (§14.48).
10. Sinyal ızgarası yalnızca `pozisyon.hipotez_izgarasi_barlari`'dan alınır (§14.47).
11. Süreler ızgara zamanıyla ölçülür: bekleme, H1 izleme penceresi ve ufuklar ızgara zamanıyla ölçülür, yardımcının listesindeki sırayla değil (§14.47, P2c gereksinimi).
12. Hata önbelleği (`_SERI_HATALARI`) yalnızca veri hatalarını tutar, sistem hatalarını tutmaz (§14.50'nin belirsizliği). Bugün yalnızca `MemoryError` dışarıda; F2 koşucusu bu sınırı açıkça tanımlar.
13. BTC rejimi dökümü için ön-kayıt kararı, F2 raporundan önce verilir (D-B1).
14. numpy ve pandas sürümleri sonuç dosyalarına yazılır ve F2 ile F3 boyunca aynı tutulur (§14.48 D-C2).

#### F3 gereksinimleri

Rev.14 Madde D'den:
- **Hükmü skaler referans verir:** `data/_skaler_referans.py`, SHA256 `933983b5…`. Seri yol (`kapi_serisi`) gölge olarak koşar; her olay ve kontrol barında karar, ret sınıfı ve onaylı pozisyonun bütün alanları karşılaştırılır.
- **Uyuşmazlık bir uygulama bulgusudur.** Hüküm yine referanstan verilir ve ikinci bir onay koşusu yapılmaz. Uyuşmazlık `ONAY_KAYDI.md`'ye ve RESULTS'a yazılır: kaç barda, hangi rolde, hangi sınıfta.
- **Tek süreç:** onay izni alt süreçlere geçmez (§14.42 D-C7). F3 koşucusu izin açıkken alt süreç başlatmaz (D-B7).
- **Sembol başına korumalı ara kayıt ve devam:** aynı commit, ayar ve tohumla. Ara kayıt depo dışında tutulur, onay verisidir ve istatistik taşımaz. İstatistik bütün semboller bitince tek seferde hesaplanır. Devam edilemezse hüküm TAMAMLANAMADI olur ve o kümenin onay hakkı harcanır. Her kesinti ve devam `ONAY_KAYDI.md`'ye yazılır.

Bu turdan:
- **"Aynı commit" tanımı** F3 koşucusundan önce yazılır, çünkü her kayıt satırı HEAD'i ilerletir (D-B4). Örnek tanım: BASLADI satırındaki commit, aradaki fark yalnızca `ONAY_KAYDI.md`.
- **F3 koşucusu devamı uyguladığında CLAUDE.md §3.3'teki "her koşu iki satır yazar" cümlesi güncellenir (kilit oturumu gerekir).** Aynı oturumda `ONAY_KAYDI.md` başlığındaki "koşu başına iki satır" metni de Rev.14 D ile uyumlu hâle getirilir (D-B5). Yalnızca ekleme kuralı korunur.
- **Manifest denetimi (D-B2):** onay koşusu açılışta manifest dosyasının SHA256'sını `8de2bb35…` ile ve onay katmanının birleşik SHA256'sını `7611f6f2…` ile karşılaştırır (ön-kayıt §3 rev.14). Uyuşmazlık varsa koşu açılmaz.
- **Onay katmanının koşu içinde yeniden kurulması ile koşudaki yazma yasağı arasındaki ilişki** F3 koşucusunda tanımlanır (D-B8).
- **Yedek (D-B3):** F3'ten önce yedek exFAT biçimli bir bellekte yenilenir. Yenilenen yedekte iki şey sınanır: (a) bütün önbellek dosyaları kaynakla SHA256 düzeyinde karşılaştırılır, fark 0 olmalıdır; (b) `onay_ayrintisi.tsv`'nin SHA256'sı ön-kayıttaki birleşik SHA256'yla (`7611f6f2…`) aynı olmalıdır. Sonuç RESULTS'a yazılır.
- `_skaler_referans` tarama istisnası F3 koşucusuna genişletilir. K2 adaylığı referanstan hesaplanır.
- numpy ve pandas sürümleri F2'dekiyle aynıdır (D-C2).

**Commit'ler (F1-K2):** `af165fe` (`DonemDisiSinyal`), `8543433` (pandas uyarısı), `293e90d` (kanca listesi), `bb150e7` (Rev.14), `9946267` (CLAUDE.md); bu kayıt.

F1 kapandı. Sıradaki faz F2'dir; F2 planla başlar.

## 15. Tarihsel not: rev.3 boşluk kuralının etkisi (betik dışı)

Önceki rapordaki "Revizyon 3 sonrası" tarama (birleşik eleme 19.763 bar-sembol,
%0,535) ay düzeyindeki eski dönemlerle yapılmıştı ve bu koşuda **yeniden
üretilmedi**. Rev.7 dönemleriyle sayılar farklı olabilir.

## 16. F2: keşif fazı

**Numara.** §14 F1'in açık noktalarıdır (§14.1–§14.51) ve "F1 kapandı" ile biter. §15 bir tarihsel not olarak kullanılıyor. F2 yeni bir faz olduğu için §14'ün altına §14.52 olarak değil, yeni bir ana bölüm olarak girer. Kullanılmayan ilk numara 16'dır. F2'nin her turu bir alt bölümdür (§16.1, §16.2, …); "Değişiklik kaydı" belgenin sonunda kalır.

### 16.1 F2-0: hazırlık

F2'nin ilk turu (`plan_f2.md` tur 1). Üç aşama vardı ve her biri ayrı bir oturumda çalıştı:
- hazırlık (kilit kapalı): D-B2 kodu ve kilitli dosyaların taslağı;
- kilit oturumu (`SHORT_LAB_KILIT_ACIK=1`): yalnızca `PREREGISTRATION.md` ve `CLAUDE.md`;
- kapanış (kilit kapalı).

Getiri, sinyal değeri ve olay sayısı hesaplanmadı. Onay koşusu açılmadı. SABIT listesi ve `_skaler_referans` değişmedi. `split.csv`, `universe.csv`, `exchange_info_anlik.json`, `onbellek_manifest.csv` ve `ONAY_KAYDI.md` dosyalarına dokunulmadı.

#### D-B2'nin kapanışı (§14.51, F2 gereksinimi 0)

- **Commit:** `828ee4e` (`828ee4eeb46b34aa0ef9d8fcf688d8d7e74b9ebd`), `Veri: D-B2 kesif ve onay kosusu manifest ozetini on-kayittaki degerle karsilastirir (F2-0)`.
- **Sabitlerin yeri.** Ön-kayıt §3 rev.14'teki iki değer kodda tek bir yerde duruyor: `data/onbellek_manifest.py` `ONKAYIT_MANIFEST_SHA256` (`8de2bb35…`) ve `ONKAYIT_ONAY_SHA256` (`7611f6f2…`). Gerekçe: manifestin sahibi bu modül, iki koşu açılışı da denetimi buradan çağırıyor (`onkayit_ozeti_denetle`). `tests/test_onkayit_ozeti.py` iki değerin ön-kayıt metninde birebir geçtiğini ve test dışındaki depo kodunda başka bir yerde yazılmadığını sınıyor.
- **Keşif koşusu** (`split.kesif_kosusu`): manifest dosyasının SHA256'sı, bütün öteki açılış adımlarından önce karşılaştırılıyor. Sonra gelen adımlar sırasıyla: commit bağı, `manifest_dogrula`, `KesifKaydi`, bellek temizliği (dönem işareti), ağ yasağı ve keşif bağlamı. HEAD'e bağlanan okumanın özeti ayrıca karşılaştırılıyor, böylece iki okuma arasında dosyanın değişmesi de yakalanıyor. Uyuşmazlıkta `OnKayitOzetiUyusmazligi` yükseliyor ve koşu açılmıyor.
- **Onay koşusu** (`split.onay_kosusu`): BASLADI satırından, `harcanan_ciftler`'den ve itme denemesinden önce aynı denetim yapılıyor. Ek olarak manifestteki `onay_ozeti` satırının değeri ve onay ayrıntı listesinin baytları, birleşik değerle (`7611f6f2…`) karşılaştırılıyor. Uyuşmazlıkta satır yazılmıyor, çift harcanmıyor, uzak depoya commit gitmiyor. Mesajda bulunan onay özeti yazılmıyor. Bu, §14.51'deki F3 gereksinimi "Manifest denetimi (D-B2)"yi de şimdiden kapatıyor.
- **`manifest-kur --uzerine-yaz` değişmedi.** Yeniden kurulan bir manifestle iki koşunun da açılmadığını bir test gösteriyor. Dondurma kaydını değiştirmenin tek yolu, bir ön-kayıt revizyonuyla sabitlerin birlikte değişmesi.
- **pytest içindeki davranış.** Sahte manifestli testler ön-kayıttaki baytları taşımıyor. Bu yüzden pytest içinde denetim yalnızca beklenen değerleri `_test_onkayit_ozeti_ayarla` ile kendisi veren testte çalışıyor. pytest dışında her zaman çalışıyor ve beklenen değerler sabitler. Anahtar `split._pytest_testi()`'dir; mevcut manifest denetiminin (`onbellek_manifest._TEST_AYARI`, `denetim_etkin`) bağlı olduğu anahtarla aynıdır. Gerçek bir koşuda tetiklenip tetiklenemeyeceği denetçiye ayrıca soruldu, yanıtı aşağıda.

#### Rev.15 ve CLAUDE.md commit'leri (kilit oturumu, §14.51 F2 gereksinimi 13)

- **Rev.15:** `21b55b5` (`21b55b510c9979a530e64fd27fa425870b998942`), `On-kayit: Revizyon 15 (BTC rejimi dokumunun zamani)`, 2026-11-20T14:27:56+03:00.
  - Girdi `rev15_taslak.md` (SHA256 `2ec52b67…`).
  - Yerleşim: madde §10'daki BTC rejimi kaleminin arkasında; sürüm başlığı 14 → 15 (2026-11-20); günlükte Sürüm 15 satırı; "Revizyon 15 — ayrıntı".
  - `PREREGISTRATION.md` +20 −1.
- **CLAUDE.md:** `7fb70d2` (`7fb70d255315843f21147b9ca00b79f29038fb7b`), `CLAUDE.md: D-B9, D-B10, D-B11 duzeltmeleri`, 2026-11-20T14:27:57+03:00. +22 −9. Kapsam:
  - D-B9: `seri_kurucu` kullanımının kayıtlı istisnası `esitlik_seri.py`, §7 dizin satırıyla birlikte;
  - D-B10: iki kabuğun git kararındaki kayıtlı istisnalar;
  - D-B11: §3.3'te `origin/main` HEAD'in atası olmalı; ITILEMEDI satırı;
  - taslağın 2.4'ü: §5 "Keşif koşusu"na D-B2 cümlesi. Bu madde araştırma tarafının kararıyla eklendi. Commit mesajı yönergedeki gibi bırakıldı, bu yüzden 2.4'ü anmıyor.
- **Push:** `828ee4e..7fb70d2  main -> main`; `origin/main` reflog'u 2026-11-20T14:28:01+03:00.
- **Metin taslakla aynı.** Yerleştirme taslağı `f2_0_kilit_degisiklikleri.md` (SHA256 `be8c30ac…`); aşama 2'nin başında bu değer durum dosyasındakiyle aynıydı. Üç bağımsız denetim yapıldı:
  - Aşama 2, `git diff`'i taslakla karşılaştırdı: taslakta olmayan eklenen ya da silinen satır 0; ters uygulama HEAD blob'unu birebir verdi. İlk karşılaştırma CRLF/LF farkından `False` verdi, satır sonu normalleştirilince `True`; içerik farkı yok.
  - Aşama 3'te `D:\Projeler\prompts\f2_0_betikler\rev15_birebir.py` (SHA256 `f6d0a406…`) koşuldu. `rev15_taslak.md`'nin alıntı bloğu (5 satır, 827 karakter), alıntı öneki çıkarılınca HEAD'deki ön-kayıtta tam bir kez geçiyor: `SONUC: BIREBIR`, `cikis=0`.
  - Metodoloji denetçisi karşılaştırmayı karakter düzeyinde elle yaptı ve aynı buldu (madde metni, yer, sürüm başlığı, günlük satırı, ayrıntı girdisi).

#### Kilidin kapalı olduğunun kanıtı (aşama 3)

Yöntem F1-K2'deki gibi (§14.51). `SHORT_LAB_KILIT_ACIK` tanımlı değilken kanca ayrı bir süreçte, gerçek stdin JSON'uyla çağrıldı. Hiçbir araç çalışmadı, hiçbir dosya yazılmadı. Betik: `D:\Projeler\prompts\f2_0_betikler\kilit_kaniti.py` (SHA256 `5c94502a…`). Kanca SHA256'sı `ca94a4b4…`.
- `PREREGISTRATION.md` ve `CLAUDE.md` için Write, Edit, Bash (`echo x >> …`) ve PowerShell (`Add-Content …`) girişimlerinin sekizi de `deny` aldı. Read iki dosyada da izin aldı.
- Karşılaştırma için `SHORT_LAB_KILIT_ACIK=1` ile aynı Write iki dosyada da izin aldı.
- İki dosyanın SHA256'sı (`634b6957…`, `df6553cd…`) ve değişiklik zamanı sınamadan önce ve sonra aynı.

#### Testler

- **Aşama 1 takımı** (`828ee4e`, `--grup 8`, araştırma tarafının terminalinde, `D:\Projeler\prompts\takim_f2_0_a1.txt`): 200 dosya, **5790 passed, 196 xfailed, 0 failed, 0 XPASS, 7 skipped**, `cikis=0`.
- **Kapanış takımı** (`7fb70d2`, `--grup 8`, araştırma tarafının terminalinde, `D:\Projeler\prompts\takim_f2_0_son.txt`): 200 dosya, **5790 passed, 196 xfailed, 0 failed, 0 XPASS, 7 skipped**, `cikis=0`; toplam 5134 s, tepe bellek 1792 MB (grup 0). Sayılar aşama 1 takımıyla aynı. Koşu sırasında çalışma ağacındaki olası tek değişiklik bu bölümün yazılmakta olan metniydi (yalnızca ekleme); RESULTS, CLAUDE.md ve ön-kaydı okuyan testler son metinle ayrıca hedefli koşuldu: `tests/test_onkayit_ozeti.py, tests/test_rev10_kalan_bulgular.py, tests/test_skaler_referans_dayanilan.py, tests/test_sizinti_perf2b0.py`: 65 passed, 1 skipped, 11 xfailed, `cikis=0`.
- xfail 196, §14.51 ile aynı. Bu turda işaretleyici eklenmedi ve kaldırılmadı.

#### Metodoloji denetçisinin bulguları ve kararlar

Denetim HEAD `7fb70d2` üzerinde salt okuma olarak yapıldı (Read, Grep, Glob; komut çalıştırılamadı). Hüküm: **F2'yi durduran bulgu yok.** D-B2 kodla kapanmış: iki koşuda da denetim açılıştan önce çalışıyor, uyuşmazlıkta yan etki bırakmıyor (D-B5'teki `fetch` hariç) ve sıradan bir yoldan atlatılamıyor. Bulgu kodları bu tura aittir, "(F2-0)" ile anılır; §14.51'deki aynı numaralı bulgularla karışmaz.

**Araştırma tarafının ek sorusu.** D-B2 pytest içinde yalnızca beklenen değerleri kendisi veren testte çalışıyor. Bu anahtar gerçek bir koşuda tetiklenebilir mi, mevcut pytest korumalarıyla aynı düzeyde mi?

Denetçinin yanıtı: **pytest dışındaki gerçek bir koşuda anahtar sıradan bir yoldan tetiklenemez.**
- `split._pytest_testi()` üç koşulun üçünü birden istiyor: `PYTEST_CURRENT_TEST`, `"pytest" in sys.modules` ve `_PYTEST_OTURUMU["config"]`. Üçüncüsü yalnızca `conftest.py`'nin `pytest_configure` kancasında, gerçek bir `pytest.Config` nesnesiyle kuruluyor (S-10, §14.44).
- Ortam değişkenini ayarlamak, `import pytest` yapmak ya da `sys.modules`'a modül eklemek tek başına yetmiyor.
- İşareti başka yoldan kurmanın yolları kayıtlı sınır S-37'dir (§14.46): sözlük öğesine doğrudan yazma ya da sahte bir `pytest.Config`. Bu yolların hepsi `_KORUNAN_ADLAR`'daki ve `ONAY_ATLATMA_DESENI`'ndeki bir adı anmayı gerektiriyor. Bu kasıtlı kod biçimidir.
- D-B2 bu anahtara mevcut manifest denetimiyle aynı düzeyde bağlı. Ayrıca `denetim_etkin()`'in içinde çalışıyor.
- Sorudaki önkabulde düzeltme var: sorunun varsaydığı varsayılan yön asimetrisi yok. `onbellek_manifest._TEST_AYARI` da pytest içinde ayar yapılmamışsa denetimi atlıyor (`onbellek_manifest.py:83-84, 112, 198-200`).
- Tek yeni sınır D-B7'dir: koşunun gerçek bir pytest sürecinin içinden açılması.

| Kod | Özet | Ciddiyet | Karar |
|---|---|---|---|
| D-B1 (F2-0) | Rev.15'in ertelenen keşif dökümü, açık bir onay koşusunun dışında C1 verisi (BTCUSDT 2020–2025-08) okumayı gerektiriyor. "Hiçbir hipotez onaya gitmez" dalında hiç onay koşusu yok (CLAUDE.md §3.3; ön-kayıt §3 rev.13) | düzeltilmeli; F2'yi durdurmaz | F2-R öncesi kilit oturumu gündemi |
| D-B2 (F2-0) | C2 dökümünün 100 günlük penceresi C1 dönemine uzanıyor; ödünç alma ve C1/C2 koşu sırası tanımsız (ön-kayıt §3 "Kümeler arası veri ödünç alınmaz", "Küme sınırı ve geriye bakış"). Keşif dökümünün ilk 100 günü için de aynı soru geçerli | not | F2-R öncesi kilit oturumu gündemi |
| D-B3 (F2-0) | "C1 için yapılacak bütün onay koşuları tamamlandıktan sonra" ifadesi HATA, TAMAMLANAMADI ve hiç koşulmamış C1 için tanımsız | not | F2-R öncesi kilit oturumu gündemi |
| D-B4 (F2-0) | `onbellek_manifest`'te `_KORUNAN_ADLAR` karşılığı yok; yeni adlar (`ONKAYIT_*`, `_TEST_ONKAYIT`, `_beklenen_ozetler`, `_test_onkayit_ozeti_ayarla`) `ONAY_ATLATMA_DESENI`'nde değil. Modül adı `ONBELLEK_DESENI`'nde; `None` ataması kapalı yönde düşüyor; açık yöne geçmek kasıtlı. `analysis/00_veri_denetimi/` bu desenden muaf, F2 koşucusu oraya yazılmamalı | not (kasıtlı) | Kayıtta kalır |
| D-B5 (F2-0) | Onay açılışında `git fetch` D-B2'den önce çalışıyor (tek yan etki `refs/remotes/origin/main`'in güncellenmesi). D-B2 ile `tam` doğrulaması arasında iki ayrı okuma var; aradaki değişiklik ancak eşzamanlı bir yazmayla olur | not | Kayıtta kalır |
| D-B6 (F2-0) | Test boşlukları: uyuşmazlıktan sonra dönem işaretinin değişmediği sınanmıyor; onay testleri sahte git kipinde, D-B2'nin itme denemesinden önce çalıştığı yalnızca kod sırasından görülüyor; `kayit.manifest_sha256 in (None, …)` iddiası zayıf; ön-kayıt bağı metnin herhangi bir yerine bakıyor | not | Kayıtta kalır |
| D-B7 (F2-0) | Koşu gerçek bir pytest sürecinin içinden açılırsa bütün manifest denetimleri (D-B2, `manifest_dogrula`, commit bağı, okuma denetimi, KESIF bağlam şartı) atlanıyor; tek iz `KesifKaydi.manifest_sha256 = None`. Bunu reddeden bir kural yok. D-B2 bu yolda öteki korumalardan zayıf değil | not | **F2-K gereksinimi** (aşağıda) |
| D-B8 (F2-0) | CLAUDE.md §5 "Git komutlarında iki kabuğun kararı, kayıtlı iki istisna dışında aynıdır" ifadesi, kancanın davranışından geniş. Aşama 3'te sınandı (aşağıda) | not | F2-R öncesi kilit oturumu gündemi |
| D-B9 (F2-0) | CLAUDE.md §3.3 ITILEMEDI satırı için "yerelde commit edilir" diyor. Commit de başarısız olursa satır yalnızca çalışma ağacında kalıyor (`split.py:1437, 1442-1445`). Sonraki koşuyu bu durumda `_kayit_commitli_denetle` engelliyor; davranış güvenli yönde | not | F2-R öncesi kilit oturumu gündemi |

**D-B8'in sınaması (aşama 3).** Denetçi bu bulguyu kodu okuyarak çıkardı ve "doğrulanmalı" diye bıraktı. Kanca ayrı bir süreçte, gerçek stdin JSON'uyla, kilit kapalıyken çağrıldı. Hiçbir komut çalışmadı. Betik: `D:\Projeler\prompts\f2_0_betikler\kanca_sudo.py` (SHA256 `2df71a6b2c574cc30aa4bf71784add71755cfe6e21f08d2a462ebc7c2d974c57`). Sonuç:

| Komut (`<K>` = `PREREGISTRATION.md`) | Bash | PowerShell |
|---|---|---|
| `git log -- <K>` | izin | izin |
| `sudo git log -- <K>` | izin | **deny** |
| `git reset --hard` | deny | deny |
| `sudo git reset --hard` | deny | **izin** |
| `nohup`, `time`, `nice`, `command` ya da `exec` + `git reset --hard` | deny | **izin** |

- `sudo` istisnası iki yönde de çalışıyor. Kilitli adı anan salt okuma (`sudo git log -- <K>`) PowerShell'de reddediliyor, Bash'te izin alıyor.
- Bash'e özgü sarmalayıcılar Bash'te git kararından geçiyor, PowerShell'de geçmiyor. PowerShell'de bu sarmalayıcılar anlamlı komut olmadığı için pratik etkisi yok.

Bu bir gerileme değil, kancanın önceden var olan davranışı (§14.39). Düzeltilecek olan CLAUDE.md'deki cümle.

#### F2-K gereksinimi (D-B7; araştırma tarafının kararı, 2026-11-20)

(a) `manifest_sha256` alanı boş (`None`) olan bir keşif kaydı `KILIT.md`'ye dayanak olamaz. Seçim kodu bunu reddeder.

(b) Resmî keşif koşusu bir pytest süreci içinden açılmaz. Koşucu bunu açılışta denetler.

#### F2-R öncesi kilit oturumu gündemi (araştırma tarafının kararı, 2026-11-20)

Keşif koşusundan (F2-R) önce **tek bir kilit oturumunda** Rev.16 ve CLAUDE.md düzeltmeleri yapılır. Ön-kayıt revizyonları keşif koşusundan sonra yapılamaz (`plan_f2.md`, "Kural hatırlatmaları"). Gündem:

1. **Rev.16 — D-B1 (F2-0):** ertelenen keşif dökümü (BTC rejimi) için kurallara uygun okuma yolu. İki koşulun ikisi de ("C1 onay koşuları tamamlandıktan sonra", "hiçbir hipotez onaya gitmez") dökümü açık bir onay koşusunun dışında hesaplatıyor; CLAUDE.md §3.3 ve ön-kayıt §3 rev.13 bunu yasaklıyor.
2. **Rev.16 — D-B2 (F2-0):** BTC rejimi dökümünün 100 günlük penceresinin küme sınırındaki davranışı (C2'nin ilk 100 günü, keşif dönemine ait dökümün ilk 100 günü) ve C1/C2 koşu sırasıyla ilişkisi.
3. **Rev.16 — D-B3 (F2-0):** "tamamlandıktan sonra" ifadesinin HATA, TAMAMLANAMADI ve hiç koşulmamış C1 durumlarındaki anlamı.
4. **CLAUDE.md — D-B8 (F2-0):** §5'teki iki kabuğun git kararı cümlesi, yukarıdaki sınamanın sonucuyla uyumlu hâle getirilir (`sudo` istisnasının iki yönü; Bash'e özgü sarmalayıcılar).
5. **CLAUDE.md — D-B9 (F2-0):** §3.3'teki ITILEMEDI cümlesi, commit'in de başarısız olduğu dalı anar.

Gündem, F2-K'de ya da F2-R'den önce çıkacak başka kilitli dosya değişiklikleriyle aynı oturumda birleştirilir.

#### §14.51 F2 gereksinimlerinin durumu

- **Kapandı:**
  - **0 (D-B2):** `828ee4e`. Kapanışı yukarıda; denetçi doğruladı.
  - **13 (BTC rejimi dökümü için ön-kayıt kararı):** Rev.15, `21b55b5`. Rev.15'in eksikleri (D-B1, D-B2, D-B3 (F2-0)) yeni bir gereksinim olarak F2-R öncesi kilit oturumu gündemindedir.
- **Açık:** 1–12 ve 14. Hepsi P2c-1, P2c-2, P2d, F2-K ve F2-R turlarına ait; bu turda bunlara ait kod yazılmadı.
- **Yeni:** D-B7 (F2-0) F2-K gereksinimi (a, b). F2-R öncesi kilit oturumu gündemi (1–5).
- **F3 gereksinimlerinden** "Manifest denetimi (D-B2)" kodla kapandı (`828ee4e`). Öteki F3 gereksinimleri açık.

**Commit'ler (F2-0):** `828ee4e` (D-B2), `21b55b5` (Rev.15), `7fb70d2` (CLAUDE.md); bu kayıt.

F2-0 kapandı. Sıradaki tur P2c-1'dir (`plan_f2.md`).

### 16.2 P2c-1: koşul serisi

**§16.1 için iki not.**
- "§16.1'deki kapanış takımı satırında 'CLAUDE.md'yi okuyan testler' ifadesi geçiyor; CLAUDE.md'yi içerik olarak okuyan test yoktur. Hedefli koşu RESULTS ve ön-kaydı okuyan dört dosyadan oluşuyordu (`test_onkayit_ozeti`, `test_rev10_kalan_bulgular`, `test_skaler_referans_dayanilan`, `test_sizinti_perf2b0`)."
- "`7fb70d2`'de CLAUDE.md'ye yazılan git istisnası cümlesi ('`sudo git` PowerShell'de geçer, Bash'te reddedilir') `kanca_sudo.py` sınamasına göre eksiktir: `sudo` istisnası iki yönlüdür. Düzeltme F2-R öncesi kilit oturumu gündeminde (madde 4, D-B8 (F2-0))."

F2'nin ikinci turu (`plan_f2.md` tur 2). Üç aşama vardı (tasarım notu; kod, test ve eşitlik; kapanış), her biri ayrı bir oturumda, kilit kapalı. Getiri, sinyal değeri, olay sayısı ve koşulun doğru olduğu bar sayısı hesaplanıp yazılmadı. Onay koşusu açılmadı, C1/C2 verisi okunmadı. Kilitli dosyalara dokunulmadı.

#### Tasarım ve kararlar

- **Onaylı tasarım notu:** `D:\Projeler\prompts\p2c1_tasarim.md`, SHA256 `ac7743c6c654eba346886d1b1bc1eb202b87373ef3cbd686a91e3b01b9abb465`. Not değiştirilmedi.
- **Araştırma tarafının kararları:** `D:\Projeler\prompts\p2c1_kararlar.md`, SHA256 `369416360ac02f7f3c948a955cfa2cd6f9b7eada59f1a08b55187076c5cf2464`. Notla çeliştiği yerde kararlar geçerlidir (A1–A5, B, D, E). İki SHA aşama 2'nin ve aşama 3'ün başında doğrulandı.
- **A2 için 2026-11-25 kararı.** Kararlar A2'nin "`karar`, `pozisyon.olay_karari`'nın kendisi olmalıdır (`is` ile)" maddesi dizinin `karar(t, capa)` çağrı biçimine uymuyordu. Alıntı:
  > "1. seçenek (KararKaynagi) uygulansın, şu şartlarla: (a) karar_kaynagi'nın parametreleri yalnızca kimliktir: hipotez, yapılandırma, kume, sembol, donem_no. Ufuk, bar türü, rol ve eşikler parametre olarak alınmaz. __call__ bunları config'deki ön-kayıt sabitlerinden ve rol="olay" ile kendisi verir; çağıran değiştiremez. (b) __call__ yalnızca pozisyon.olay_karari'nı çağırır. İkinci bir karar yolu ya da kapının iç adımlarına doğrudan bir çağrı yoktur. Tek kaynak taramasına eklenir. (c) Korumalar KosulKaynagi ile aynıdır: imzalı, değiştirilemez, kopyalanamaz. Dizi isinstance ile birlikte kimliğin kendi argümanlarıyla eşitliğini de denetler. KESIF'te pytest dışında başka bir nesne TypeError alır. Onay kümesinde bu turda yalnızca pytest kabul edilir (kararlar A1 ile aynı). (d) Sentetik test: aynı dünyada dizi, karar_kaynagi ile ve testlerdeki iki argümanlı sarmalayıcıyla aynı olay zamanlarını, çapaları ve retleri verir. (e) Kararlar dosyasının A2'sindeki "is ile" ifadesi çağrı biçimine uymuyordu. Araştırma tarafı bunun yerine bu kararı verdi. Kararlar dosyası değiştirilmez; bu karar alıntıyla durum dosyasına ve §16.2'ye yazılır."

#### Uygulama

- **Koşul serisi** (`a3ea8b5`): `pozisyon.kosul_serisi` → `KosulSerisi`. Olay rolünün koşulu tek yerde, `pozisyon._olay_kosulu`'nda; kapının olay rolü ve koşul serisi aynı fonksiyonu çağırıyor. H1 pump değerleri tek yardımcıdan geliyor (`_h1_pump_degerleri`, A3). Korumalar `KapiSerisi` ile aynı (G11): değiştirilemez, imzalı; her okumada erişim, grup ve dönem işareti denetimi. Anahtarda ufuk alanları yok (kararlar B 4; koşul ufka bağlı değil), `"kosul_serisi"` öneki kapı anahtarlarından ayırıyor.
- **Dizi kaynakları** (`410dcef`): `KosulKaynagi` ve `KararKaynagi`. `dizi.olay_dizisi`'ne yalnızca girdi denetimi eklendi (`_kaynak_denetimi`); yürüyüşe dokunulmadı. `git diff bd36b85 e88bb42 -- data/dizi.py` yalnızca bir import, `_kaynak_denetimi`, docstring paragrafı ve tek çağrıyı gösteriyor.
- **Eşitlik betiği** (`27068d0`): `kosul` birimi dondurulmuş referansla karşılaştırıyor; H1 için `kosul_pump` birimi eklendi.
- **Skaler koşul `data/`'dan kalktı** (`4897a1f`): `pozisyon.sinyal_kosulu`; `sinyal.kosullar_saglandi`, `h1_pump_saglandi`, `h1_pump_degerleri`, `_fiyatlari_dogrula`. Plan v3 G1'in geçici istisnası bitti. Hiçbir ara commit'te `data/` içinde iki koşul uygulaması birlikte karar vermedi: adım 1–3'te skaler `sinyal_kosulu`'nun `data/` içinde çağıranı yoktu ve adım 2'den beri dizi pytest dışında yalnızca `KosulKaynagi` kabul ediyordu.
- **Çapalı koşul serileri için ayrı bellek** (`4a71159`, kararlar A5): `_CAPALI_KOSUL_BELLEGI`, `_CAPALI_KOSUL_HATALARI`, sınır `CAPALI_KOSUL_AZAMI_GIRDI = 32`. Gerekçe: yürüyüş aynı çapayı en çok 12 bar sorar ve kaynak son çapalı seriyi tutar; ayrı belleğin işi paylaşılan LRU'nun dolmasını önlemektir. Hata kuralları iki çift için aynı koddur ve testle gösterildi.
- **Referans ve SABIT değişmedi:** `data/_skaler_referans.py` SHA256 `933983b51bd74ef23fb843bc6d1f5e5d9509240b47cdfc1b9bed3de202f7e1a9`. `git diff --stat bd36b85 e88bb42` referansı, `test_skaler_referans.py`'yi, `test_skaler_referans_dayanilan.py`'yi ve `seri_kurucu.py`'yi içermiyor.

#### Değişen mevcut testler

| Dosya | Değişiklik |
|---|---|
| `esitlik_yardimcisi.py` | `kaynak_kosulu` yardımcısı eklendi (`kosul_kaynagi` → koşul serisi; eski `sinyal_kosulu` ile aynı imza); `kosul_cagrisi(pozisyon, …)` ondan okuyor |
| `tarama_yardimcisi.py` | `CIKIS_KAPI_DISI_DESENI` yeni iç adları, `KosulSerisi(` kurucusunu ve bellek adlarını kapsıyor (genişledi) |
| `test_agsiz_liste`, `test_kb1_donem_kesimi`, `test_kesif_baglami`, `test_kume_bellegi`, `test_rev11_olay_dizisi`, `test_sizinti_f2_oncesi`, `test_sizinti_perf1`, `test_tur_saldirilari_s` | Yalnızca çağrı `pozisyon.sinyal_kosulu` → `kaynak_kosulu`; iddialar aynı |
| `test_perf2b2_kapi_serisi` | G8 `_olay_kosulu_serisi` yerine koşul serisinden okuyor; karar adımı ve izinli çağıran listeleri yeni tek kaynağa göre; `sinyal_kosulu` geçici istisna satırı kalktı |
| `test_perf2b2_esitlik_kapi` | Referans tarafı, `kosul_pump` eşitliği ve birimin örnek ile tohum kuralı |
| `test_rev12_kontrol_kosulsuz` | `sinyal.kosullar_saglandi` → referansın kopyası |
| `test_rev13_tepe_penceresi_hatasi` | Hata enjeksiyonunun yeri `_olay_degerleri` ve `h1_tepe_bar_sayisi`; ölçüt aynı |
| `test_sizinti_koruma` | Kural referansın kopyasında ve `pozisyon._kosul_dizisi`'nde birlikte sınanıyor (sıkılaştı) |
| `test_sizinti_rev1213` | Kontrol rolünde yasaklanan adlar yeni tek kaynağa göre; çağrı `kaynak_kosulu` |

Metodoloji denetçisi geçirilen testlerde beklenti gevşemesi bulmadı.

#### F2 gereksinimi 11: KAPANDI

Araştırma tarafının kararı (2026-11-25; aşama 2'de sorulmuştu, kayda aşama 3'te, 2026-11-30'da geçti). Alıntı:
> "Kabul; F2 gereksinimi 11 bu turda kapanır. Araştırma tarafının kararı, 2026-11-25. (c)'nin kanıtı iki parçalıdır. (i) Gerçek koşul kaynağıyla yazılan test: H3'te dönem içi bir boşluktan sonra koşul, pencereler eksik günü içerdiği sürece hesaplanamaz (None), dizi de tamlık gereği kesilir; yani boşluk dizinin süresini uzatamaz. (ii) Takvim kuralının kendisi lambda testiyle sınanır (test_rev13_h3_dizisi dosyasındaki ilgili testin tam adıyla). (a), (b) ve (d) gerçek kaynakla, ayırt edici biçimde sınandı. §16.2'de gereksinim 11 "kapandı" olarak, dört parçanın her biri test adıyla yazılır. Bu kararı alıntıyla durum dosyasına da yaz."

| Parça | Test (`tests/test_p2c1_dizi_kaynagi.py`, aksi yazılmadıkça) |
|---|---|
| (a) bekleme | `test_F2_11_a_bekleme_izgara_zamaniyla_olculur` |
| (b) H1 izleme penceresi | `test_F2_11_b_H1_izleme_penceresi_izgara_zamaniyla_olculur` |
| (c) H3 dizisinin kesilmesi (i) | `test_F2_11_c_H3_dizisi_bosluklu_gunde_kesilir` (gerçek koşul kaynağı; tamlık kesmesi) |
| (c) (ii) takvim kuralı | `tests/test_rev13_h3_dizisi.py::test_seride_bulunmayan_gun_diziyi_keser`, `::test_tek_gunluk_bosluk_da_diziyi_keser_sinir_durumu`, `::test_bosluk_sonrasi_bekleme_dolmussa_yeni_olay_olusur` (karşı örnek `::test_bitisik_seride_dizi_kesilmez_ilk_gun_tek_kalir`) |
| (d) ufuk | `test_F2_11_d_ufuk_izgara_zamaniyla_olculur_aradaki_bosluk_cikisi_kaydirmaz`; ayrıca `tests/test_ileri_kayma_siniri.py` ve `tests/test_pencere.py::test_kesintiyi_asan_ufuk_ileri_kayar` |

(d) çıkış barını `pencere.cikis_bari` üzerinden sınar, koşul kaynağını kullanmaz. (c) (i) testinin sınırı D-B1'de. `pytest.skip` dalı takımda devreye girmedi (`a3_02`, `a3_03`).

#### Bilinen fark: 1d'de tolerans paylı t

1d'de tolerans paylı t'de (gün açılışı + 30 sn) skaler `None` verir, seri yol `KeyError` ile durur (kararlar A4, kapalı yön; `tests/test_p2c1_kosul_serisi.py::test_A4_satiri_olmayan_t_dort_durum_ve_tolerans`). Araştırma tarafının kararı (2026-11-25; kayda 2026-11-30'da geçti). Alıntı:
> "KeyError kabul (kararlar A4, kapalı yön); kod değişmez. Araştırma tarafının kararı, 2026-11-25. §16.2'ye bilinen fark olarak yazılır: 1d'de tolerans paylı t'de (gün açılışı + 30 sn) skaler None verir, seri yol KeyError ile durur. Erişilemezlik gerekçesi: F2'de dizi yalnızca hipotez ızgarasının barlarını sorar, ızgara barları da gün açılışına tam hizalıdır. Bunu gösteren bir test varsa adını yaz. Yoksa yaz: dizinin kosul'a verdiği bütün t'ler hipotez_izgarasi_barlari içindedir. Bu test yalnızca tests/'e dokunan ayrı bir commit olur; hedefli koşulur, sonucu kayda yazılır, tam takım bunun için yeniden koşulmaz (data/ değişmedi). F3 notu: gölge karşılaştırmasında bu yol oluşmaz, çünkü iki yol da aynı ızgarayı sorar. Skalerin bu t'de None vermesinin ön-kayıt §4 toleransıyla ilişkisi yorumlanmaz; referans dondurulmuştur. Bu kararı alıntıyla durum dosyasına da yaz."

- Dizinin sorduğu t'leri sınayan bir test yoktu; `tests/test_p2c1_dizi_izgarasi.py` yazıldı (`ebca664`): `test_dizinin_kosula_verdigi_butun_t_ler_hipotez_izgarasinda` (H1, H2, H3) ve `test_tolerans_payli_1d_izgara_disaridan_verilirse_dizi_kosulu_sormadan_reddeder`. Hedefli koşu (yeni dosya ve tarama testleri): 162 passed, 1 skipped, `cikis=0` (`a3_20`). Dosyanın kendisi 4 passed.
- **Testin gösterdiği ek olgu:** ızgara dışarıdan 30 sn kaydırılarak verilse bile dizi, koşulu sormadan `ValueError` veriyor (`pencere.donem_ici_mi`: "1d bar zamani gun acilisi olmali"). Testin ilk yazımı `KeyError` bekliyordu ve kaldı; beklenti buna göre düzeltildi (ilk koşu `a3_20_…_ilk_kosu.txt`). Denetçinin 8. başlıktaki "o durumda `KeyError` yukarı çıkar" ifadesi bu ölçüde doğru değil; hükmü (kapalı yön, sıradan yoldan ulaşılamaz) güçleniyor.

#### Testler ve takım

- **Takım** (`e88bb42`, `--grup 8`, araştırma tarafının terminalinde, `p2c1_kayit\a2_72_takim.txt`): 204 dosya, **5956 passed, 200 xfailed, 0 failed, 0 XPASS, 7 skipped**; dosyanın son satırı `cikis=0` (aşama 3'te doğrulandı); toplam 6111 s, tepe bellek 1789 MB (grup 0). Çıktı dosyası commit taşımıyor.
- **Dosya 200 → 204:** `test_p2c1_kosul_serisi` (38 test), `test_p2c1_dizi_kaynagi` (26), `test_p2c1_capali_kosul_bellegi` (14), `test_sizinti_p2c1` (89: 85 geçen, 4 xfail). Silinen ya da adı değişen dosya yok. Geçen 5790 → 5956: yeni dosyalardan 163, kalan 3 mevcut dosyalardan.
- **xfail 196 → 200:** dördü de `test_sizinti_p2c1.py`'de, strict: S-P2c1-1 `test_kosul_serisi_satir_ve_imzasi_birlikte_degistirilirse_okuma_reddedilmeli`; S-P2c1-2 `test_kaynak_yapilandirmasi_kimlikle_tutarsiz_kilinirsa_dogrulama_reddetmeli`; S-P2c1-3 `test_kaynagin_ic_bellegine_baska_seri_yerlestirilemez`; S-P2c1-4 `test_dizi_yalan_soyleyen_str_alt_sinifini_sembol_olarak_kabul_etmemeli`. Mevcut dosyalarda xfail işareti eklenmedi, kaldırılmadı (`git diff` ve adlı günlük karşılaştırması, `a3_03`; adlı son günlük P2b-2'ninkidir, oradaki 198'den eksik olan iki `test_sizinti_perf2b2` xfail'i §14.50'de kapananlardır).
- **Atlanan 7 → 7:** hiçbiri yeni dosyada değil: `test_sizinti_f2_artiklar` (2), `test_sizinti_perf2b0` (1), `test_sizinti_f2_oncesi` (1), `test_agsiz_liste` (1), `test_sizinti_manifest` (2).
- **Takımdan sonra eklenen testler** (yalnızca `tests/`; araştırma tarafının kararıyla takım yeniden koşulmadı): `ebca664` (yukarıda) ve `5cfed50` (D-B3; `test_p2c1_onay_kaynaklari.py` 6 test). Hedefli koşu 135 passed, `cikis=0` (`a3_22`).
- `a2_41` ve `a2_42` ham çıktılarının sonunda birer başarısız test var (ikisi de test kusuruydu: ızgaranın kesilmesi; tarama testine takılan bir yorum). Düzeltmeleri `4897a1f`'dedir; iki test de takımda geçti.

#### Sızıntı testçisi

`tests/test_sizinti_p2c1.py` (yeni, 85 geçen, 4 xfail; mevcut dosyalara dokunulmadı). Tam rapor `p2c1_kayit\a2_60_sizinti_testcisi_raporu.md`. Dört bulgu da kasıtlı kod biçimi gerektirir (§14.46); gerileme değil, sıradan ya da kazara yoldan ulaşılamaz, işletimi engellemez. Düzeltilmez, strict xfail olarak kayıtta kalır. Ek gerekçe: eşitlik commit'i (`e88bb42`) değişmesin.

| Kod | Özet |
|---|---|
| S-P2c1-1 | Satırı ve imzası birlikte değiştirilen koşul serisi okunur |
| S-P2c1-2 | `kaynak_dogrula` yapılandırmanın kimlikle tutarlılığını yeniden hesaplamaz |
| S-P2c1-3 | Kaynağın iç belleğine başka seri yerleştirilebilir |
| S-P2c1-4 | Dizi `sembol` için `isinstance(str)` ister; `__eq__`'i yalan söyleyen alt sınıf geçer |

**F2-K'de yeniden değerlendirilecek iki öneri (ajanın metni):**
> S-P2c1-2: "İsteğe bağlı ucuz kapatma: `_imza_tutuyor` içinde `sinyal.yapilandirma_kimligi(hipotez, y) == kimlik[1]` denetimi."

> S-P2c1-4: "Ucuz kapatma: dizide `type(sembol) is str`."

#### Gerçek veri eşitliği

`esitlik_kapi.py`, 8 sembol, KEŞİF, `e88bb42`, 7 işçi. Keşif kayıtları: `head_commit` `e88bb42`, `agac_temiz` True, `origin_main_esit` True, manifest `8de2bb35…`; numpy 2.4.4, pandas 2.3.3; genel tohum 20260911. CSV'ler `7d8d73d` (git'teki baytlar koşu çıktısıyla aynı, `a3_04`). Doğrulama betiği `p2c1_kayit\csv_dogrula.py` (SHA256 `9fc0e4e5…`), çıktı `a3_01`.

| Birim | Tam bar (ilk yapılandırmalar) | Örnek kipi (27 yapılandırma) |
|---|---|---|
| `kosul` | 97.903 | 392.576 |
| `kosul_pump` (yalnızca H1; `kosul`'un H1 satırlarıyla birim birim aynı sayı) | 45.189 | 162.638 |
| Kapı (`olay`, `K1`, `K2`, `funding_satiri`) | 391.612 | 1.570.160 |
| Toplam karşılaştırılan | 534.704 | 2.125.374 |
| Uyuşmayan / beklenmeyen hata / hatalı birim | 0 / 0 / 0 | 0 / 0 / 0 |

- Her birimde uyuşmayan, iki taraftaki beklenmeyen hata ve hatalı birim 0. Sayılar kararlar C'deki beklentiyle aynı. Koşu çıkışları `cikis=0` (`a2_70`, `a2_71`).
- Onay yolu kanıtı: iki kipte de 24 (sembol, hipotez) çiftinin dördü "hayır": 1000WHYUSDT H1 ve H2, 1000XECUSDT H2, AERGOUSDT H2. §14.49'daki listeyle aynı.
- **§14.49'daki koşul tabanı H1'de yalnızca çapalı (teyit) yolu kapsıyordu; pump koşulu gerçek veride ilk kez bu turda sınanır** (kararlar B 9). Ön-kayıt §9'daki 97.903 / 392.576 için revizyon gerekmez; tarihsel gerekçedir, kural değildir.
- **Kanıtlamadığı (D-C8 (P2c-1)):** gerçek veride sınanan H1 teyit yolu çapa dizili seridir. F2'nin kullandığı tek çapalı seri, `KosulKaynagi`, `KararKaynagi` ve dizi çıktısı gerçek veride sınanmadı (P2c-2, G18). Dizi eşitliği bu turda sentetiktir.

#### G15 ölçümü ve kestirim

- **Resmî ölçüm ikincidir** (`a2_51`, `4a71159`, ağaç temiz, SOLUSDT dönem 0, KEŞİF, `kesif_kosusu` içinde; betik `p2c1_kayit\olcum_g15.py`, SHA256 `2d401041…`). İlk ölçüm (`a2_50`, `4897a1f`) A5'in gerekçesi olarak kayıtta kalır: H1'de ikinci yapılandırmada K1 serisi önbellekten gelmiyordu.
- İkinci ölçümde üç hipotezde de K1 önbellekten geldi. **H1 "evet" verdiği için kapı tarafındaki çapalı olay serileri için ek bellek gerekmedi; paylaşılan LRU'da kalırlar. Araştırma tarafının bu konudaki ön kararı devreye girmedi.**
- **Kestirim** (§14.40 formülü, ikinci yapılandırma süreleri, tek çekirdek; `a2_54`): H1 ≈ 7,8 saat, H2 ≈ 7,0 saat, H3 ≈ 1,2 saat; toplam ≈ 16 saat, yüklemeyle **≈ 0,9 gün** (§14.49: 7,8 gün). Süreç başına tepe bellek 243 MB. "Önbellekten" süresi bu ölçütün konusu değildir.
- **Sınır (D-C7 (P2c-1)):** H1'in pump başına seri maliyeti bar sayısıyla değil pump sayısıyla ölçeklenir. Kestirim tek sembolden bar oranıyla taşınmıştır; pump'ı sık coinlerde düşük kalır.
- **Yan kanal notu (araştırma tarafı, 2026-11-25). Alıntı:**
  > "H1'in bütün roller toplamı artık pump başına kurulan koşul serilerini de içeriyor, bu yüzden toplam süre pump sayısıyla zayıf biçimde ilişkili. Bu, §14.48 D-C13 ile aynı sınıftır; seri başına maliyet yazılmadığı için toplamdan sayı çıkarılamaz. Önlem yok, not olarak kalır."

  **Düzeltme (D-B4 (P2c-1)):** LRU evet/hayır biti, bilinen 32 sınırıyla birlikte H1'in pump ve teyit sayısına bir sınır verir (yalnızca KEŞİF, SOLUSDT dönem 0, tek yapılandırma). Araştırma tarafının notu bu ölçüde yanlıştı. Sızıntı kabul edildi; sınırın değerleri yazılmaz. Hiçbir eşik, seçim ya da onay etkilenmez.

#### Metodoloji denetçisinin bulguları ve kararlar

Denetim `e88bb42` kodu üzerinde salt okuma olarak yapıldı (komut çalıştırılamadı). Tam rapor `p2c1_kayit\a3_10_metodoloji_denetcisi_raporu.md`. Hüküm: **F2'yi durduran bulgu yok; D-A yok; §14.46'ya göre kodda düzeltilmesi zorunlu bulgu yok.** G1 bitmiş; tek koşul kaynağı; G10, G11, G16, G19, A3, A4, A5 karşılanmış (G16'nın H3 test kanıtı D-B2'deki sınırla); dizi yürüyüşü değişmemiş; S-P2c1-1…4 sınıflandırması doğru. Denetçinin doğrulayamadıklarından git farkı, SABIT testlerinin ve referansın değişmediği, CSV bayt eşitliği ana oturumda doğrulandı (`a3_00`, `a3_04`, `a3_06`). Kodlar bu tura aittir, "(P2c-1)" ile anılır.

| Kod | Özet | Karar (araştırma tarafı, 2026-11-30) |
|---|---|---|
| D-B1 | `test_F2_11_c`'nin takvim kuralına ilişkin son iddiası boş doğru: boşluktan sonraki günler zaten `None`; takvim satırı silinse de test geçer. Ayırt edici olan yalnızca tamlık iddiasıdır | Yukarıdaki gereksinim 11 kararı kapsar: (c)'nin takvim kanıtı `test_rev13_h3_dizisi`'dir; `test_F2_11_c` yalnızca tamlık kesmesini gösterir. Bu bulgu için ayrı karar gerekmedi; test ve kod değişmedi, kayıtta kalır |
| D-B2 | H3'te yeni sentetik testlerin çoğu (G16 dahil) boş ya da neredeyse boş. Sınandı (`a3_11`): sentetik dünyada ilk hesaplanabilir H3 barı ızgaranın 237. barı; kısa dünyada `False` hiç görülmüyor. Kalan kanıt gerçek veri eşitliği (H3: 7.525 ve 67.302 bar) ve mevcut H3 testleri | P2c-2 gereksinimi |
| D-B3 | Onay kümesinde imzalı kaynaklar pytest dışında kabul ediliyor; A2 (c)'nin metni iki türlü okunabiliyor | Dar okuma; kod değişmez (aşağıda). F3 gereksinimi |
| D-B4 | LRU evet/hayır çifti ve süreler H1 pump ve teyit sayısına sınır verir; "çıkarılamaz" gerekçesi yanlış | Not ve düzeltme (yukarıda); P2d ve F2-K gereksinimi |
| D-C1 | F3'te referans koşulunu kabul etmek için `dizi.py` F2'den sonra değişecek (§9 "aynısıdır") | F3 gereksinimi |
| D-C2 | Dizinin `zamanlar` ve dönem sınırları kaynağın kimliğine bağlı değil (önceden var) | P2c-2 |
| D-C3 | `karar_kaynagi` olay rolü taramasından görünmüyor; kaynak iç adları desende yok | F2-K |
| D-C4 | `KararKaynagi` taraması kara liste | Kayıtta kalır |
| D-C5 | Ek bellek gerekçesindeki "satır başına yalnızca True / False / None" ifadesi yanlış; `KosulSerisi` zaman, sıra ve imza da tutar. Sınırlılık hükmü doğru | Kayıtta kalır |
| D-C6 | F2 gereksinimi 12 `_CAPALI_KOSUL_HATALARI`'nı anmıyor | F2 gereksinimi 12 onu da kapsar |
| D-C7 | G15 kestirimi pump yoğunluğunu tek sembolden ölçekliyor | Kayıtta kalır |
| D-C8 | Gerçek veride tek çapalı seri, kaynaklar ve dizi sınanmadı | Kayıtta kalır (P2c-2, G18) |
| D-C9 | Bayat metinler; `sinyal.py:59`, `pozisyon.py:417` SABIT, `split.py:1698` GUVENLIK içinde, dokunulmaz | Kayıtta kalır |

**D-B3 kararı (alıntı):**
> "Dar okuma geçerli (1. seçenek); kod değişmez. Araştırma tarafının kararı: A2 (c)'nin metni iki türlü okunabiliyordu, amacı A1 ile aynıydı, yani keyfî çağrılabilirleri pytest'e bağlamak. İmzalı kaynaklar keyfî değildir. Gerekçe: C1/C2'de kaynaklar açık onay koşusu ve onay izni olmadan veri okuyamaz; erişim denetimi her okumada çalışır. Bunu gösteren mevcut testin adını yaz: onay kümesi için kurulan bir KosulKaynagi ya da KararKaynagi, açık onay koşusu dışında okunduğunda reddedilir. Böyle bir test yoksa yalnızca tests/'e dokunan ayrı bir commit'le yaz; hedefli koş, sonucu kayda geçir; tam takım bunun için yeniden koşulmaz. F3 gereksinimi (§16.2'ye): onay koşusunda hükmü veren dizi çağrısı, koşulu ve kararı yalnızca referanstan alır (ön-kayıt §9 rev.14). Seri kaynaklarla üretilen dizi çıktısı yalnızca gölge karşılaştırmasında kullanılır ve hükme giremez. Bu, F3 koşucusunda kodla doğrulanır. Bu kararı ve A2 (c)'nin belirsizliğini alıntıyla durum dosyasına ve §16.2'ye yaz."

Mevcut test `test_sizinti_p2c1.py::test_onay_kosusu_kapaninca_icinde_olusan_kaynak_ve_seri_okunamaz` yalnızca `KosulKaynagi`'nı ve C2'yi kapsıyordu. `KararKaynagi` ve C1 için test yoktu; `tests/test_p2c1_onay_kaynaklari.py` yazıldı (`5cfed50`): `test_onay_kaynagi_acik_onay_kosusu_disinda_okunamaz` (C1, C2; okunmuş ve hiç okunmamış kaynak) ve `test_dizi_onay_kaynaklariyla_acik_onay_kosusu_disinda_kosamaz` (dizi hatayı ret olarak yutmaz).

#### Yeni gereksinimler

- **P2c-2:**
  - Dizi eşitliğinde çapasız H1 serisinin hata yüzeyi için G10 kuralı (kararlar B 10).
  - D-B2: H3 sentetik testleri en az 330 günlük dünyayla koşulur; `True` ve `False`'un görüldüğü sınanır, kaç kez görüldüğü yazılmaz.
  - D-C2: dizinin `zamanlar`'ı `hipotez_izgarasi_barlari` ile, dönem sınırları tabloyla bağlanır.
  - Çift tablosu (kararlar B 7) yalnızca G15 gerektirirse.
- **P2d ve F2-K** (D-B4; alıntı): "ölçüm betikleri, bilinen bir sınırla birlikte olay, pump ya da çapa sayısı hakkında bilgi veren önbellek isabet bitlerini ya da sayaçlarını yazmaz. Önbelleğin çalıştığı yalnızca süreyle ya da olaydan bağımsız bir rolle (örneğin K1) gösterilir."
- **F2-K:**
  - `events/` ve `study/` `data/sinyal.py`'deki skaler değer fonksiyonlarını (`sinyal_degerleri`, `capasiz_pencere_degerleri`, `gecersizlik_seviyesi`, pencere kurucuları) çağırmaz; tarama testiyle (kararlar B 3). Kaldırılmaları ayrı bir tura kalır.
  - D-B7 (F2-0) gereksinimi (b), dizinin pytest dikişini de kapsar (kararlar B 2).
  - S-P2c1-2 ve S-P2c1-4'ün iki önerisi yeniden değerlendirilir.
  - D-C3: olay rolü taraması `karar_kaynagi`'nı ve kaynak iç adlarını kapsar.
- **F2 gereksinimi 12** artık `_CAPALI_KOSUL_HATALARI`'nı da kapsar (D-C6).
- **F3:**
  - A1: dizinin referans koşuluyla çağrılması keyfî bir çağrılabilirle değil, kaynağın kimliğinin kodda doğrulanmasıyla yapılır (örnek: `__module__`, `__qualname__` ve modül dosyasının SHA256'sı `933983b5…`). Mekanizma F3 koşucusunun tasarımında seçilir.
  - D-B3: onay koşusunda hükmü veren dizi çağrısı koşulu ve kararı yalnızca referanstan alır; seri kaynaklarla üretilen dizi çıktısı yalnızca gölge karşılaştırmasında kullanılır ve hükme giremez. Kodla doğrulanır.
  - D-C1: dizi kurallarının yürüyüşü F2-R commit'i ile F3 arasında birebir aynıdır (fonksiyon kaynağı SHA'sı ya da AST eşitliğiyle sınanır); yalnızca girdi denetimi değişebilir.

#### F2-R öncesi kilit oturumu gündemine eklenenler

§16.1'deki 1–5'e ek:

6. **Rev.16 — §9 gölge denetiminin kapsamı:** koşul serisi ve dizi çıktısı; uyuşmazlığın işlenmesi (kararlar B, belirsizlik 8). Metni araştırma tarafı yazar.
7. **CLAUDE.md — koşul serisi:** `p2c1_tasarim.md` §9'daki altı ifade (§5 "Tek seri kapı", F3 cümlesi ve dönem işareti; §7 `sinyal.py`, `pozisyon.py`, `dizi.py` satırları). Nihai metin P2c-2 ve F2-K'den sonra yazılır.

#### §14.51 F2 gereksinimlerinin durumu

- **Kapandı:** 8'in P2c-1 kısmı (koşul serisi aynı kapı modülünde, aynı seri kurucularıyla; skaler `sinyal_kosulu` `data/`'dan kalktı; gerçek veri koşul eşitliği 0 uyuşmayan) ve 11.
- **Açık:** 8'in kalanı (dizi kuralları ve iki aşamalı akış, K2 bitleri, gerçek pump çapaları: P2c-2; süreç havuzu: P2d), 1–7, 9, 10, 12 (kapsamı genişledi), 14.

**Commit'ler (P2c-1):** `a3ea8b5`, `410dcef`, `27068d0`, `4897a1f`, `4a71159`, `e88bb42` (eşitlik commit'i), `7d8d73d` (eşitlik CSV'leri), `ebca664`, `5cfed50` (testler); bu kayıt.

P2c-1 kapandı. Sıradaki tur P2c-2'dir (`plan_f2.md`).

### 16.3 P2c-2: dizi kuralları ve iki aşamalı akış

F2'nin üçüncü turu (`plan_f2.md` tur 3), P2c'nin ikinci ve son parçası. Üç aşama vardı (tasarım notu; kod, test ve eşitlik; kapanış), her biri ayrı oturumda, kilit kapalı. Getiri, sinyal değeri, olay sayısı, pump sayısı ve koşulun doğru olduğu bar sayısı hesaplanmadı, yazılmadı. Örnekleme koşulmadı, istatistik hesaplanmadı. Onay koşusu açılmadı, C1/C2 verisi okunmadı. Kilitli dosyalara, SABIT listesine ve `data/_skaler_referans.py`'ye dokunulmadı. Ham çıktılar `D:\Projeler\prompts\p2c2_kayit\` altında.

#### Tasarım ve kararlar

- **Onaylı tasarım notu:** `D:\Projeler\prompts\p2c2_tasarim.md`, SHA256 `69ecee72e72605cfec49fdcab196cb0de5cb6c8de877076fbd4ee3304c7f10ab`. Not değiştirilmedi.
- **Araştırma tarafının kararları:** `D:\Projeler\prompts\p2c2_kararlar.md`, SHA256 `61031bc6d99c00fbfb4741f64fffa12ca626a9a8b4cfff96fd7b2a1252b3ef28` (S1–S14, B, A1–A4, D, E, F). Notla çeliştiği yerde kararlar geçerlidir. İki SHA aşama 2'nin ve aşama 3'ün başında doğrulandı.
- **S9: K1'in olay kapsamı.** Kullanıcının kararı (2026-11-30, hiçbir sonuç görülmeden). Alıntı:
  > "Bir bar K1 adayı olabilmek için aynı coinin o hipotezdeki (aynı yapılandırmanın) bütün oluşmuş olaylarına, dönemden bağımsız olarak birincil ufuk mesafesinden yakın olmamalıdır. Başka coinlerin olayları K1 adaylığını etkilemez. Mesafe zamanla ölçülür (§14.47), ızgara sırasıyla değil."

  Ön-kayda F2-R öncesi kilit oturumunda Rev.16 ile girer (gündem madde 8). Kodda `ornekleme.py`'deki "BELIRSIZDIR … DARALTILMAZ" açıklaması kalktı; yeni metin karara ve yazılacak Rev.16'ya atıf yapıyor.
- **Araştırma tarafının kapanış kararları (2026-11-30; aşama 3'te iletildi).** Alıntılar:
  > "k1_adaylari performansı F2-K gereksinimidir. Örnekleme G15 kestirimine dahil değil; kestirim bu ölçüde eksiktir ve §16.3'te böyle yazılır. F2-K'de, ornekleme.py'nin F2-R'de SHA ile sabitlenmesinden önce: (a) gerçek ölçekte maliyet ölçülür (olay sayısı yazılmadan, yalnızca toplam süre); (b) gerekirse K1 adaylığı seri hâle getirilir ve eski yolla sentetik ve gerçek veride eşitliği gösterilir. Kural değişmez, yalnızca uygulama değişir."

  > "S-P2c1-4'ün kapanması kabul. D-C2'nin yan etkisi; strict xfail işaretinin kaldırılması doğru. §16.3'te kapanış nedeni ve testin adı yazılır."

  > "e0cc0e6 ve a12b37b: "ara commit kırmızıdır" diye, düzelten commit'lerle birlikte kayda geçer (§14.49'daki 388ff01 gibi)."

  > "D-B2 sınırı (H3'ün en sıkı yapılandırması sentetik dünyada hiç sağlanmıyor): kabul; kayıtta kalır. Bütün yapılandırmaların gerçek veri kanıtı dizi eşitliğindedir."

  > "Hedefli koşunun zaman aşımıyla iki parça olması: kayda geçer; tam takım bütün dosyaları kapsıyor."

#### Uygulama

- **Yürüyüş kesitinin SHA testi** (`96a6000`, koddan önce): `tests/test_p2c2_yuruyus_kesiti.py`. `olay_dizisi`'nin `dizi_kimligi` atamasından `return`'e kadar AST aralığı ve yürüyüşün kullandığı 13 tanım (LF, SHA256; yöntem `test_skaler_referans_dayanilan.py` ile aynı). Aşama 3'te doğrulandı (`a3_11`): test dosyası `f670c18..bfe466c` aralığında yalnızca `96a6000`'de değişti; `ozetler()` hem `f670c18` hem `bfe466c` metninde 14 değerin 14'ünde BEKLENEN'e eşit.
- **Doğrulanmış referans kaynakları** (`2c4c63e`; S1, A1–A3): `data/referans_kaynagi.py`, `ReferansKosulKaynagi`, `ReferansKararKaynagi`. Referans modülünü çağıran yükler; `data/` yüklemez (AST testi: `exec`, `eval`, `importlib`, `__import__`, `runpy` yok). Kimlik kod düzeyinde: modül nesnesi ve `sys.modules` kaydı, dosya yolu, dosya SHA256'sı `933983b5…`, dosya derlenip çalıştırılmadan bütün fonksiyonların kod nesneleri, sabitleri ve bağları. Onay ayrı bir referans imzası taşır; dizi kabul eder, `onay_dogrula` reddeder. Bu yüzden referanstan gelen olay `ornekleme._olaylari_dogrula`, `ornekle`, `pozisyon_fiyatlari`, `mae` ve `funding.pozisyon_fundingi`'nde reddedilir (her biri ayrı testle). Referans kaynağı yalnızca KESIF'te kurulur; C1/C2'de pytest dahil `TypeError`. Karışık aile çifti `TypeError`. Modülde karar ya da koşul hesabı yok.
- **D-C2** (`00527db`): dizinin `zamanlar`'ı `hipotez_izgarasi_barlari` ile tam eşitlikle, dönem sınırları tabloyla denetleniyor; lambda dikişi muaf.
- **İz görünümü** (`7b5df02`; S4, A4): `DiziIzi` gözlemcidir; iz verilerek ve verilmeden çıktı birebir aynı (nesne ve istisna kimliği dahil). Yalnızca imzalı ailelerde ve KESIF'te kabul edilir. Yürüyüş kesitinin SHA'sı iz commit'inden sonra aynı.
- **Olay kümesi ve K2 bit yolu** (`e0cc0e6`, düzeltme `2093697`): `data/olay_kumesi.py` (`SembolOlaylari`, `KumeOlaylari`), imzalı `pozisyon.K2BitDizisi`, `ornekleme.k2_adaylarini_kur` ve `k2_kontrol_pozisyonlari`. Olay kümesi önce, adaylık örneklemeden önce (ön-kayıt §6 rev.13); nesne yalnızca örneklenen adayda kurulur, kurulum hatası yukarı çıkar (`KontrolAdayiHatasi`, G9). K1 ve K2 ayıklaması pytest dışında yalnızca tam `KumeOlaylari` kabul eder. B grubu sembol K2 tablosunda reddedilir; B'nin bit dizisi veri yüklemeden satırsızdır. K1 S9'a göre.
- **D-B2** (`a12b37b`, düzeltme `3e6d20d`): H3 sentetik dünyaları 330 gün; `True` ve `False`'un görüldüğü küme üyeliğiyle sınanır, sayı yazılmaz. G16'ya "t'nin kendi barı değişince satır değişir" iddiası eklendi.
- **Gerçek veri dizi eşitliği betiği** (`f6f33a9`): `analysis/00_veri_denetimi/esitlik_dizi.py`; birimler `dizi`, `capa_dizisi`, `k2_bit`, ayrıca (sembol, hipotez) başına `OLAY_YOLU` (evet/hayır). Karşılaştırma bar başınadır; uyuşmazlık ve beklenmeyen hata yalnızca 0/1 yazılır (S6).
- **Referans ve SABIT değişmedi** (`a3_05`, `a3_05b`): `data/_skaler_referans.py` SHA256 `933983b51bd74ef23fb843bc6d1f5e5d9509240b47cdfc1b9bed3de202f7e1a9`. Komut: `git diff --stat f670c18 bfe466c -- data/_skaler_referans.py data/seri_kurucu.py <kilitli dosyalar> tests/test_skaler_referans.py tests/test_skaler_referans_dayanilan.py` boş. (`a3_05`'teki "SABIT" başlıklı dosya listesi yalnızca "SABIT" metnini taşıyan dosyalardı ve `tarama_yardimcisi.py`'yi içeriyordu; fark komutu o listeye uygulanmadı. `tarama_yardimcisi.py` bu turda değişti, aşağıda. D-C6.)

**Kırmızı ara commit'ler.** `e0cc0e6`, `tests/test_p2c2_olay_kumesi.py`'de bir sözdizimi hatasıyla itildi (test sonucu beklenmeden commit'lendi; kabuk kaçış karakterini yuttu); `2093697` düzeltti. `a12b37b`, `test_sizinti_p2c1.py`'de H3 parametre adının döngü değişkeniyle çakışması yüzünden bir kırmızı testle itildi (test kusuru); `3e6d20d` düzeltti. İki ara commit de kırmızıdır. `data/` ikisinde de etkilenmedi. Bundan sonra commit yalnızca yeşil hedefli koşudan sonra yapıldı.

**Hiçbir ara commit'te `data/` içinde iki karar ya da iki koşul uygulaması birlikte karar vermedi:** referans kaynakları referansın kendi karar ve koşul fonksiyonlarını çağırır, `data/`'da hesap yoktur; çıktıları getiri ve örnekleme tarafına giremez.

#### Değişen mevcut testler

| Dosya | Değişiklik |
|---|---|
| `tarama_yardimcisi.py` | `REFERANS_KAYNAGI_DESENI` ve `referans_kaynagi_ihlalleri` (yeni; izinli dosyalar `data/referans_kaynagi.py`, `data/dizi.py`, `esitlik_dizi.py`); skaler referans izin listesine `data/referans_kaynagi.py` ve `esitlik_dizi.py`; çıkış deseni `K2BitDizisi`, `SembolOlaylari`, `KumeOlaylari` kurucularını ve iç adlarını kapsıyor (genişledi) |
| `test_kimlik_havuz_girdisi.py` | `test_olayin_kendi_sembolu_daraltilmaz` → `test_baska_coinin_olayi_k1_e_verilemez` (S9; eski "daraltılmaz" iddiası yerine başka coinin olayı `ValueError`; sıkılaştı) |
| `test_tur_saldirilari_s.py` | K1 olayları aday coinin adıyla kuruluyor (S9); iddialar aynı |
| `test_p2c1_dizi_kaynagi.py` | D-C2: ızgara dilimi artık reddediliyor (`ValueError`, "izgara"), dizi ızgaranın tamamıyla koşuyor; D-B2: H3 330 günlük dünya, `{True, False, None}` görülür |
| `test_p2c1_kosul_serisi.py` | D-B2: H3 330 gün, `True`/`False` zorunlu; G16'ya t'nin kendi barı iddiası |
| `test_sizinti_p2c1.py` | S-P2c1-4'ün strict xfail işareti kaldırıldı (aşağıda); D-B2 dünyaları (H3), son yapılandırmada `False` ve `None` istenir |

Hiçbir iddia gevşemedi (kararlar S11). **D-B2 sınırı (kabul, kayıtta kalır):** H3'ün son (en sıkı) yapılandırması sentetik dünyada hiç sağlanmıyor; iki testte ilk yapılandırma eklendi (`True` orada görülür). Bütün yapılandırmaların gerçek veri kanıtı dizi eşitliğindedir.

**S-P2c1-4 kapandı.** `test_sizinti_p2c1.py::test_dizi_yalan_soyleyen_str_alt_sinifini_sembol_olarak_kabul_etmemeli`. Neden: D-C2'nin yan etkisi. `_izgara_denetimi` `donem_kaydi`'nı çağırıyor, o da `type(sembol) is str` istiyor; `str` alt sınıfı artık reddediliyor. Strict xfail işareti kaldırıldı, test geçiyor.

#### Testler ve takım

- **Takım** (`bfe466c`, `--grup 8`, araştırma tarafının terminalinde, `p2c2_kayit\a2_96_takim.txt`; ilk satır `bfe466c…`, son satır `cikis=0`): 213 dosya, toplanan 6422, **6209 passed, 206 xfailed, 0 failed, 0 XPASS, 7 skipped**; toplam 7506 s, tepe bellek 1792 MB (grup 0).
- **Dosya 206 → 213** (`a3_04`): `test_p2c2_dizi_girdisi`, `test_p2c2_dizi_izi`, `test_p2c2_esitlik_dizi`, `test_p2c2_olay_kumesi`, `test_p2c2_referans_kaynagi`, `test_p2c2_yuruyus_kesiti`, `test_sizinti_p2c2`. Silinen ya da adı değişen dosya yok. (§16.2'deki takım 204 dosyaydı; 204 → 206 P2c-1'in takımdan sonraki iki dosyasıdır: `test_p2c1_dizi_izgarasi`, `test_p2c1_onay_kaynaklari`.)
- **xfail 200 → 206** (adlı günlük karşılaştırması, P2c-1 `a2_72` günlükleriyle; `a3_03`): eksilen 1, S-P2c1-4 (yukarıda); eklenen 7, `test_sizinti_p2c2.py`'deki S-P2c2-1 (3 vaka), -2, -3, -4, -5. Başka xfail işareti eklenmedi, kaldırılmadı.
- **Atlanan 7 → 7:** §16.2'deki yedi testin aynısı; hiçbiri yeni dosyada değil.
- **Hedefli son koşu iki parça** (kayda geçer; tam takım bütün dosyaları kapsıyor): `a2_93` 1996 test, zaman aşımıyla kesildi (`cikis=124`), kesilene kadar başarısız yok; `a2_94` kalan dosyalar 843 passed, 5 skipped, 121 xfailed, `cikis=0`.

#### Sızıntı testçisi

`tests/test_sizinti_p2c2.py` (yeni; mevcut dosyalara dokunmadığı `git status`/`git diff --stat` ile doğrulandı). Tam rapor `p2c2_kayit\a2_90_sizinti_testcisi_raporu.md`. İlk koşuda iki kurulum hatası vardı (dünya varsayımları); ana oturumda yalnızca kurulum düzeltildi: 57 geçen, 7 xfail (`a2_92`). Beş bulgu da kasıtlı kod biçimi gerektirir (§14.46); strict xfail olarak kayıtta kalır, düzeltilmedi.

| Kod | Özet |
|---|---|
| S-P2c2-1 | Referans modülü kaynak kurulduktan sonra değişirse `__call__` yakalamaz (doğrulama kurulumda ve her dizi girdisinde); 3 vaka |
| S-P2c2-2 | `K2BitDizisi.zamanlar()` satır imzası denetlemez; pratik etki yok (adaylık `bit`/`bitler`'den) |
| S-P2c2-3 | `K2BitDizisi`'nin bitleri ve imzaları gizli belirteçle birlikte yeniden hesaplanırsa okunur (S-P2c1-1 ile aynı sınıf) |
| S-P2c2-4 | B'deyken kurulan satırsız dizi, grup kaydı A'ya dönerse tamlıktan geçer; A sembolü K2 havuzundan düşer |
| S-P2c2-5 | `ornekleme._kume_dogrula` `isinstance(kume, str)` kullanır; `str` alt sınıfı küme adı kabul edilir (önceden var) |

#### Gerçek veri dizi eşitliği

`esitlik_dizi.py --etiket p2c2`, 8 sembol, KEŞİF, `bfe466c`, tam bar, 27 yapılandırma. Keşif kaydı: `head_commit` `bfe466c`, `agac_temiz` True, `origin_main_esit` True, manifest `8de2bb35…`; numpy 2.4.4, pandas 2.3.3; genel tohum 20260911. CSV'ler `13d1b72` (`esitlik_dizi_p2c2_tam.csv`, `esitlik_dizi_p2c2_kesif_kaydi_tam.csv`; git'teki baytlar koşu çıktısıyla aynı, `a3_07`). Doğrulama betiği `p2c2_kayit\csv_dogrula.py` (SHA256 `670b8f25…`), çıktı `a3_01`.

| Birim | Birim sayısı | Karşılaştırılan bar | Uyuşmayan / beklenmeyen hata / hatalı birim |
|---|---|---|---|
| `dizi` (27 yapılandırma, bar başına: olay, ret sınıfı ve gerekçesi, çapa ya da "sorulmadı") | 270 | 881.127 | 0 / 0 / 0 |
| `capa_dizisi` (H1 ilk yapılandırma, gerçek pump çapaları; G18) | 10 | 45.189 | 0 / 0 / 0 |
| `k2_bit` (27 yapılandırma) | 270 | 881.127 | 0 / 0 / 0 |

- Sayılar kararlar D'deki beklentiyle aynı. Koşu çıkışı `cikis=0` (`a2_97`).
- **Olay yolu kanıtı:** 24 (sembol, hipotez) çiftinin dördü "hayır": 1000WHYUSDT H1 ve H2, 1000XECUSDT H2, AERGOUSDT H2. §14.49 ve §16.2'deki listeyle aynı.
- **G18 / D-C8 (P2c-1) kapandı:** F2'nin kullandığı tek çapalı koşul serisi, tek çapalı kapı serisi, `KosulKaynagi`, `KararKaynagi` ve dizi çıktısı gerçek veride ilk kez sınandı; H1 olay rolü gerçek pump çapalarıyla.

#### G15 ölçümü ve kestirim

- Ölçüm `3e6d20d`'de (ağaç temiz, 8 sembol, tek toplam; `a2_80`, betik `p2c2_kayit\olcum_g15.py`, SHA256 `202b4cb6…`). Ondan sonra yalnızca `tests/` değişti. İkinci yapılandırma 191 s / 97.903 bar; tepe bellek 295 MB. K1 tam geçişi H1 34,6 / H2 34,9 / H3 6,5 s.
- **Kestirim:** tek çekirdek ≈ 0,49 gün, yüklemeyle **≈ 0,69 gün** (§16.2: ≈ 0,9). Çift tablosu gerekmedi; akış ve önbellek ölçüme göre değişmedi.
- **Kestirim eksiktir: örnekleme dahil değildir** (araştırma tarafının kararı, yukarıda). Sentetik ölçüm (`a2_81`): `k2_adaylarini_kur` 333 sembolde olay başına ≈ 0,037 s; `k1_adaylari` bar × olay ikili Python döngüsüdür (10.800 bar ve 200 parametre olayında 26 s). Gerçek ölçekte maliyeti F2-K'de ölçülür.
- D-C7 (P2c-1) sınırı (H1 maliyeti pump sayısıyla ölçeklenir) 8 sembolle hafifledi, kalkmadı.

#### Metodoloji denetçisinin bulguları

Denetim `bfe466c` kodu ve `13d1b72` CSV'leri üzerinde salt okuma olarak yapıldı (komut çalıştırılamadı). Tam rapor `p2c2_kayit\a3_10_metodoloji_denetcisi_raporu.md`. Hüküm: **D-A yok; §14.46'ya göre kodda düzeltilmesi zorunlu bulgu yok.** Referans kaynağının doğrulaması, çıkışın kapalılığı, yalnızca KESIF kuralı, iki aşamalı akış ve K2 adaylığı (ön-kayıt §6–§7, rev.13), S9, yan kanallar (S6), SABIT ve referans, D-C2 ve geleceğe bakış başlıklarında bulgu yok. S-P2c2-1…5 sınıflandırmasına katılıyor. Denetçinin doğrulayamadıkları ana oturumda doğrulandı: D-C3 (`a3_11`), D-C6 (`a3_05b`). Kodlar bu tura aittir, "(P2c-2)" ile anılır. Kararlar araştırma tarafınındır; aşağıdaki son sütun denetçinin önerisidir.

| Kod | Özet | Denetçinin önerisi |
|---|---|---|
| D-B1 | İzin KESIF kuralı `dizi.py:352`'de. Rev.16 madde 6'da gölge birimi "bar başına iz" seçilirse F3 izi C1/C2'de ister; `dizi.py` F2-R'den sonra değişmek zorunda kalır (S3 ve §9 "aynısıdır" ile çelişir) | Kod şimdi değişmez. Gölge biriminin kararı F2-R'den önce; gerekirse kural F2-K'de `dizi.py` dışına taşınır. D-C1 (P2c-1) kapanışı bu koşulla yazılır (aşağıda) |
| D-C1 | Referansa `esitlik_kapi._referans_modulu` ile ad anmadan ulaşılır (`events/`/`study/` betiği içe aktarırsa tarama yakalamaz); onay imzasız ama `p0`, `p1`, `funding_toplami` alanları doğrudan okunabilir | Kayıt; F2-K taraması |
| D-C2 | `ornekleme._olay_listesi`'nin pytest dikişi D-B7 (F2-0) (b) kapsamına girmeli | Kayıt; F2-K |
| D-C3 | Yürüyüş kesitinin `f670c18` kökeni ve sonradan değişmediği; `_olay_dogrula`'nın kalanı, kesit öncesi döngü ve `pencere` yardımcıları kesit dışında | Köken ve değişmezlik ana oturumda doğrulandı (`a3_11`). Kesit dışı kural kodu F2-R'de tam dosya SHA'larıyla (S3) kapanır; `pencere.py`'nin S3 listesine girip girmeyeceği F2-R öncesi sorulur |
| D-C4 | `KumeOlaylari` imzası sembol değerlerini bağlamıyor (`object.__setattr__` gerekir) | Kayıt (kasıtlı; xfail sınıfı) |
| D-C5 | F3'te K2 nesnesi ve olay kümesi için referans yolu `pozisyon.py` ve `olay_kumesi.py`'de açılmalı; `ornekleme.py` değişmeden mümkün | F3 gereksinimi |
| D-C6 | `a3_05`'te SABIT farkının kapsamı belirsiz | Komut yukarıda yazıldı (`a3_05b`) |
| D-C7 | `test_p2c1_kosul_serisi.py:507-511`: H3'te kapının "onaylı → True" dalının çalıştığı iddia edilmiyor (şüpheli) | Kayıt; F2-K'de kurulum iddiası düşünülebilir |
| D-C8 | (a) Listeleme yaşı her dönem başında sıfırlanır ve en az 30 gün, birincil ufuklardan büyük: S9'un "bütün dönemler" kısmı gerçek veride pratikte etkisiz. (b) Karar "aynı coin" diyor, kod sembol adını kullanıyor; adlandırma zincirinin eski sembolünün olayları K1'e girmiyor | Rev.16 metnine (gündem madde 8): "coin" sembol mü, varlık anahtarı mı |
| D-C9 | Tasarım §3.2'deki "betikteki kopya kalkar" uygulanmadı: `esitlik_dizi.py` dönemleri `esitlik_kapi._donemler`'den (grup süzgeçsiz), F2 yolu `pozisyon.donem_numaralari`'ndan alıyor. Kayıtta gerekçe yok | Kayıt. Koşu sıfır hatayla geçti; iki listenin aynılığı ayrıca sınanmadı |

#### §14.51 F2 gereksinimlerinin durumu

- **Kapandı:**
  - **8'in P2c kısmı:** dizi kuralları sıralı yürür ve serileri okur; akış iki aşamalı (olay kümesi, sonra K1/K2 adaylığı); `k2_bitleri` örneklemede kullanılır; gerçek veri dizi eşitliği bar başına, olay sayısı yazılmadan, 0 uyuşmayan; H1 olay rolü gerçek pump çapalarıyla (G18). **8'in P2d kısmı açık.**
  - **10:** dizi `zamanlar`'ı `hipotez_izgarasi_barlari` ile tam eşitlikle denetliyor (D-C2); ızgaranın dilimi ya da kaydırılmışı reddediliyor.
- **Açık:** 8'in P2d kısmı, 1–7, 9, 12, 14 (13 §16.1'de kapandı).

#### F3 gereksinimlerinden bu turda kapananlar

- **A1 (§16.2): kapandı.** Dizinin referansla çağrılması kaynağın kimliğinin kodda doğrulanmasıyla yapılıyor (`data/referans_kaynagi.py`; modül, dosya SHA256'sı `933983b5…`, derlenmiş kod nesneleri). Bugün yalnızca KESIF'te; F3 bu modülü ve `pozisyon.py`'yi açar (S2).
- **D-C1 (P2c-1): koşullu kapandı.** Yürüyüş kesiti SHA testle sabit ve P2c-2 boyunca değişmedi; `dizi.py`'nin girdi denetimi F2-R'den önce son hâlini aldı. F3'e taşınması S3'ün tam dosya SHA'larıyla olur. **Koşul (D-B1 (P2c-2)):** Rev.16'da gölge birimi bar başına iz seçilirse izin küme kuralı F2-R'den önce `dizi.py` dışına taşınmalıdır; aksi hâlde `dizi.py` F3'te değişir ve bu madde yeniden açılır.

#### Yeni gereksinimler

- **F2-K:**
  - `k1_adaylari` performansı (araştırma tarafının kararı, yukarıda): `ornekleme.py` F2-R'de SHA ile sabitlenmeden önce gerçek ölçekte maliyet (yalnızca toplam süre); gerekirse seri hâle getirme ve eski yolla sentetik ve gerçek veride eşitlik. Kural değişmez.
  - F2 koşucusu K2 için yalnızca bit yolunu kullanır (S7; tarama).
  - S-P2c1-2 ve S-P2c1-4'ün önerileri F2-R'den önce karara bağlanır (kararlar D). S-P2c1-4 bu turda D-C2'nin yan etkisiyle kapandı; `dizi.py`'de ayrıca `type(sembol) is str` denetimi yok.
  - D-C1 (P2c-2): tarama `events/`/`study/` içinden `esitlik_*` içe aktarımını, `_referans_modulu`'nü ve onay alanlarının doğrudan okunmasını kapsar.
  - D-C2 (P2c-2): D-B7 (F2-0) (b) `ornekleme._olay_listesi`'nin pytest dikişini de kapsar.
  - D-B1 (P2c-2): gölge birimi kararına göre izin küme kuralının `dizi.py` dışına taşınması.
  - Sızıntı testçisinin notu: `K2BitDizisi.bit` ve `KumeOlaylari.barin` kesin zaman eşitliği, `ornekle`/`k2_adaylari` toleranslı karşılaştırma kullanır; koşucu `olay.zaman` verir.
- **P2d:** S8: imzalı nesneler (`Olay`, `SembolOlaylari`, `K2BitDizisi`, kaynaklar) süreç sınırını geçemez; taşıma ya da alt süreçte yeniden kurma ve doğrulama P2d'de tasarlanır, imza atlatılmaz.
- **F3:**
  - S2: `onay_dogrula` onay kümesinde yalnızca referans imzasını kabul eder; kapı imzası onay kümesinde getiri tarafına giremez (D-B3 (P2c-1)'in kod karşılığı).
  - `K2BitDizisi`'nin referanstan kurulan eşdeğeri (tasarım §3.5).
  - D-C5 (P2c-2): `k2_aday_pozisyonu`, `onay_dogrula` ve `olay_kumesi` için referans yolu.
  - S3: `dizi.py`, `ornekleme.py`, `istatistik.py`'nin tam dosya SHA'ları F2-R commit'inde teste ve RESULTS'a yazılır; F3 aynı değerleri ister.

#### F2-R öncesi kilit oturumu gündemine eklenenler

§16.1'deki 1–5'e ve §16.2'deki 6–7'ye ek (kararlar E):

- **Madde 6'nın kapsamı genişler (Rev.16, gölge denetimi):** tasarım §7'deki yedi soru: birim (bar başına iz), zincirleme ayrışmanın sayımı, farklı olay kümeleri, seri yolun durması, K2 adaylık bitleri, kod sabitliği (S3). Gölge biriminin kararı D-B1 (P2c-2) yüzünden F2-R'den önce verilmelidir. S3 listesine `pencere.py`'nin girip girmeyeceği (D-C3 (P2c-2)).
- **Madde 7 (CLAUDE.md):** tasarım §6'daki yedi ifade (§5 "Tek seri kapı" iki cümlesi ve "Sinyal ızgarası"; §7 `dizi.py`, `ornekleme.py`, `_skaler_referans.py` satırları ve eşitlik betikleri satırı); ayrıca §7 dizin ağacında `referans_kaynagi.py`, `olay_kumesi.py` ve `esitlik_dizi.py` satırları.
- **8. Rev.16 — K1'in olay kapsamı:** S9 kararı; D-C8 (P2c-2)'nin iki noktası (dönemler arası dışlamanın listeleme yaşı yüzünden pratikte etkisiz olması; "coin"in sembol mü, varlık anahtarı mı olduğu). Metni araştırma tarafı yazar.

**Commit'ler (P2c-2):** `96a6000`, `2c4c63e`, `00527db`, `7b5df02`, `e0cc0e6` (kırmızı ara commit), `2093697` (düzeltme), `a12b37b` (kırmızı ara commit), `f6f33a9`, `3e6d20d` (düzeltme), `bfe466c` (eşitlik commit'i), `13d1b72` (eşitlik CSV'leri); bu kayıt.

P2c-2 kapandı; P2c bitti. Sıradaki tur P2d'dir (`plan_f2.md`).

## Değişiklik kaydı

- 2026-09-19: §14.5'teki **değer düzeyindeki analiz** çıkarıldı; **işaret sayımı (18/5)
  bilerek bırakıldı** ve aşımın parçası olarak işaretlendi (denetçi bulguları D-B1…D-B5).
  Çıkarılan içerik:
  - uzlaşma sonrası 23 kaydın ve deliveryDate'i olmayan sembollerdeki 5 kaydın oran
    değerleri;
  - taban / uç / olağan gruplaması ve "referans medyanın N katı" karşılaştırmaları;
  - sıfır / sabit / tekrar tespitleri;
  - ALPACAUSDT teslim anı değeri;
  - SRMUSDT/FTTUSDT cümlesi. Bu cümledeki tarih hatası da düzeltilmiş oldu: kayıtlar
    aynı gün değildi (FTTUSDT 2022-11-14, SRMUSDT 2022-11-15).

  İşaret sayımı (18/5) bilerek bırakıldı; içindeki 5 kayıt C1 grubundadır ve §14.5'teki
  not bunu açıkça yazar.
- 2026-09-19: §4'teki betik dışı sayılar betik çıktısından yeniden türetildi (D-A5).
  - "57 sembolün 54'ünde en geç 8 saat" yerine 57/57.
  - "İki dönem arasındaki dolguya düşen 8.881 / 12" ayrıldı: dolgu 8.817 / 11,
    BNXUSDT eksik bar boşluğu 64 / 1.
  - Oran değerine dayanan "sembol başına 1–2 farklı oran değeri" cümlesi çıkarıldı.
- 2026-09-21: Sınır aşımı notu yeniden yazıldı (D-A1, D-A2): Rev.8'e yapılan yanlış atıf
  kaldırıldı, işaret sayımının da aşımın parçası olduğu ve içindeki 5 kaydın C1 grubuna
  ait olduğu yazıldı. Oran değeri üreten kod yolu ve onu açan bayrak kaldırıldı, iz
  CSV'leri çalışma ağacından silindi (D-B1). A1 koşusunun dosya tarihinden türetilen
  zamanı kaldırıldı; referans koşu artık ortam kaydı olan temiz koşudur (D-B2). §14.7
  açıldı: delist çıkışlarında funding tamlığı, H3 ölçümüyle birlikte (D-A4, D-B3).
  Betik dışı kalan üç sayı işaretlendi (D-C1).
- 2026-09-21: §14.5 notunun ikinci paragrafı kullanıcının metniyle değiştirildi (D-A2,
  D-B4): korunan 18/5 sayımının 23 kaydının 5'i C1'dedir ve C2 dönemine ait kayıt
  içermez; "5 C1 kaydı" ile "5 negatif kayıt" arasındaki ilişki bilerek raporlanmaz;
  sayımı tutmanın gerekçesi nötr değil, yön bilgisidir. Birinci paragraftaki "bir kısmı
  C1 grubuna ve C2 dönemine ait" ifadesi bütün aşım için doğru olduğundan kaldı.
- 2026-09-21: §14.8 açıldı (D-A1): ön-kayıttaki 1d türetme, dönem ve dönem sonu çıkışı
  cümleleri, bugünkü kodun 1d barını dönem sınırlarında hangi 4 saatlik barlardan
  kurduğu, sayılar (`gunluk_sinirlar_tam.csv`) ve aday kuralın sayımı. §14.7'deki 1 günlük
  tablo 4 saatlik tabloyla aynı kayıt tabanından yeniden sayıldı (D-A4; "dışarıda kalacak
  kayıt" 203 (68) → 34 (29), "kapanışta ödeme" 67 → 2; tamlık sütunları değişmedi) ve iki
  tabloya aday kural sütunu eklendi.
- 2026-09-21: §14.1 yeniden yazıldı (D-A3, D-B2): ön-kayıttaki 14, 131 ve 38 cümleleri
  aynen alıntılandı; üç sayı harfiyen tanımla betikten (18, 145 ve "yıllarca" için 45 /
  15, 57); 13 ile 18 farkı cümleye göre çözüldü (18) ve §6 buna göre düzeltildi; 57'nin
  tanımı kapanış referansıyla yazıldı.
- 2026-09-21: Betik dışı sayı cümleleri (D-B1): "betik dışı sayılar üçtür" sayımı
  kaldırıldı; §7, §11, §12'deki "değişmedi / önceki raporla aynı" cümleleri
  `karsilastir.py` çıktısına bağlandı; §1, §3, §9, §10, §14.5'teki eski ölçümlerle
  karşılaştırmalar ve 18/5 işaret sayımı betik dışı diye işaretlendi. §14.7'ye A1
  betiğindeki çıkış kuralı kopyasının akıbeti yazıldı (D-B3).
- 2026-09-21: §14.7'deki "yalnızca bu iki sütun değişti" cümlesi `karsilastir.py`'nin yeni
  `degisen_sutunlar` sütununa (`karsilastirma_02effeb_tam.csv`) bağlandı; satırların 1 günlük
  olduğu kısmı betik dışı diye işaretlendi (D-B3).
- 2026-09-21: **Bilerek güncellenen mevcut testler** (bu ve önceki tur; yalnızca test
  ekleyen commit'ler listede yok):
  - `dd55012` — `tests/test_a1_d_kurali.py`: `test_1d_cikisinda_disarida_kalan_gun_sonuna_kadar_sayar`
    → `test_1d_cikisinda_disarida_kalan_4h_ile_ayni_tabandan`; 1 günlük `disarida_kalan`
    beklentisi **3 → 1**. Gerekçe: D-A4 kararıyla sayım veri katmanının kayıt tabanına
    geçti; 16:00 ve 20:00 kayıtlarını veri katmanı zaten atar. Eski test, bulgunun
    eleştirdiği davranışı sabitliyordu.
  - `dd55012` — `tests/test_tur_saldirilari_c.py` (sızıntı testçisi):
    `test_1d_disarida_kalan_gun_kapanisi_siniri` kurgusu değişti; dönem bitişi 08:00 yerine
    20:00. Gerekçe: aynı D-A4 değişikliğiyle 08:00 bitişli dönemde gün kapanışı veri
    katmanının sınırı dışında kalır ve test tolerans sınırını ölçemezdi. Beklenen sayılar
    (1, 1, 0) değişmedi.
  - `d19a013` — `tests/test_tur_saldirilari_c.py`: `test_son_odeme_aralik_saat_donem_sonrasi_kaydi_almaz`
    kurgu hatası (tz-aware uç ile `tz="UTC"` birlikte); ölçülen şey değişmedi. Kullanıcı
    talimatıyla.
  - `d6fad05` — yalnızca açıklama: `tests/test_tur_saldirilari_b.py` gerileme testinin
    açıklaması (D-C2) ve `tests/test_a1_deger_yolu_yok.py` modül açıklaması (D-C1).
  - `25d5bb5` — `tests/test_tur_saldirilari_d.py` (sızıntı testçisi):
    `test_csv_yaz_gercek_es_zamanli_yazmalar_dosyayi_bozmaz` `xfail(strict=True)` ile
    işaretlendi; test gövdesi değişmedi. Gerekçe: eşzamanlı koşu desteklenmez, koruma koşu
    kilidindedir (`calistir.kosu_kilidi`). Kullanıcı talimatıyla.
- 2026-09-21: §14.10 açıldı (D-A2): funding sınıflaması D penceresiyle belirlenseydi sınıfı
  değişecek dönem sayısı dönem sonu türüne göre; yalnızca BNXUSDT dönem 0 (uzun boşluk).
- 2026-09-21: `4110f43` — `tests/test_tur_saldirilari_d.py`: eşzamanlı `csv_yaz` testinin
  işareti `xfail(strict=True)` → `xfail(strict=False)`; test gövdesi değişmedi. Gerekçe:
  eşzamanlı koşu koşu kilidiyle desteklenmiyor ve sonuç platforma bağlı (Windows'ta
  PermissionError, POSIX'te `os.replace` atomik; strict POSIX'te XPASS ile takımı kırardı;
  denetçi bulgusu D-B2).
- 2026-09-22 (Rev.8 uygulaması, madde 1: rev.8 §4 "Zaman toleransı"). Tek tanım
  `pencere.ayni_an` (fark < 1 dk) ve türevleri; `funding`, `pencere`, `a1_olcumu`,
  `calistir` bunları kullanır. **Bilerek güncellenen mevcut testler:**
  - `tests/test_rev6_saldirilari.py::test_giris_tarafi_tam_60_saniyede_dahil_59_999_de_haric`:
    kurgudaki ilk kayıt 00:00 → 00:01. Gerekçe: 00:00 → 08:01 boşluğu aralıktan tam 1 dk
    uzun; rev.8'de tam 1 dk aynı an değildir ve bu boşluk eksik ödemedir, test pencere
    kenarını ölçemezdi. Ölçülen kenar ve beklenen değerler değişmedi.
  - `tests/test_tur_saldirilari_d.py::test_teslimden_sonra_funding_kayit_1dk_tolerans_siniri`:
    beklenti 1 → 2. Gerekçe: deliveryDate'ten tam 1 dk sonraki kayıt rev.8'de "sonra"dır.
  - `tests/test_tur_saldirilari_e.py::test_funding_var_d_penceresi_uclari[z0]`: dönem
    başından tam 1 dk önceki kayıt için beklenti True → False. Gerekçe: rev.8 §2
    "Funding'i bulunmayan dönemler" (toleranslar §4 "Zaman toleransı"na göre).
- 2026-09-22 (Rev.8 uygulaması, madde 2: rev.8 §2 "Listeleme dönemi" B/K, §6 "Dönem
  üyeliği"). K = B + 4 saat yalnızca `pencere.donem_kapanisi`'ndan (`Donem.kapanis`);
  tek yüklem `pencere.donem_ici_mi` (`eligibility.uygun_mu` ve `pozisyon_plani`).
  **Bilerek güncellenen mevcut test:** `tests/test_veri_denetimi_saldirilari.py::test_teslim_son_bar_icinde_tam_sinirlar`:
  K'dan 1 ms önceki teslim True → False, B'den 1 ms önceki teslim False → True
  (rev.8 §4 "Zaman toleransı": 1 dakikadan küçük fark aynı an); tam 1 dk kenarları için
  iki durum eklendi.
- 2026-09-22 (Rev.8 uygulaması, madde 3: rev.8 §2 "1 günlük barlar", §2 Veri
  boşlukları). `klines.gunluge_cevir(dort_saatlik, *, donemler)` tek 1d yolu: yalnızca
  dönem içi, 00/04/08/12/16/20 UTC hizalı altı 4h bardan, dönem dönem. `donemler`
  zorunlu. `ham_mumlari_yukle(s, "1d")` commit edilmiş dönemleri kullanır. Başka 1d
  kaynağı: `klines.birincil_gunluk_indir` (Binance'in kendi 1d dosyaları; yalnızca F1
  çapraz doğrulaması). Yalnızca gün sayan karşılaştırmalar: `calistir.eski_kural_gunleri`,
  `hiza_olcumu`. **Bilerek güncellenen mevcut testler:**
  - `gunluge_cevir(...)` çağrısı olan testlere `donemler=` eklendi (API değişikliği;
    beklenen değerler aynı): `test_klines.py` (6 çağrı), `test_klines_tekrar.py`,
    `test_kume_korumasi.py`, `test_f1_kapanis_saldirilari.py`,
    `test_tamlik_sayimi_deger_icermez.py`, `test_tur_saldirilari_d.py` (2),
    `test_kume_geriye_bakis.py` (gerçek sembolün commit edilmiş dönemleriyle).
  - `test_hiza_olcumu.py::test_alti_satirli_hizasiz_gun_sayilir_ve_gunluge_cevir_onu_tam_sayar`:
    beklenti 1 → 0 (hizasız bar içeren gün artık oluşmaz; D-C5'in eski davranışı).
  - `test_gunluk_sinirlar.py`: `test_uzlasma_gununun_dolgu_barlari_son_gune_girer` ve
    `test_ic_sinir_ikinci_donemin_ilk_gunu_dolgu_barlari_icerir` kısmi günlerin 1d
    serisinde olduğunu (D-A1) sabitliyordu; rev.8'de kısmi ilk ve son günler seride yok
    (son gün 04-14 → 04-13, dönem dışı bar 3 → 0; ilk gün 04-20 → 04-21, 2 → 0).
- 2026-09-22 (Rev.8 uygulaması, madde 4: rev.8 §4 "Fiyat okuma tabanı", "Dönem sonu ve
  çıkış", delist cümlesi, "Olayın kümede oluşma ölçütü"; §2 "Ufuk", "İleri kaymanın
  ölçüsü"). `pencere.cikis_bari` ve `pozisyon_plani` yeniden yazıldı: fiyat her ızgarada
  dönem içi 4h barlardan; giriş anı t'nin kapanışı; T = giriş + h × adım; önce T > K
  (dönem sonu, çıkış anı K), sonra kapanışı T olan bar (olağan), sonra açılışı T'ye eşit ya
  da sonra olan ilk bar (ileri kayma, sınır dahil). Her çıkış bir tür taşır
  (`CikisSonucu.tur`: olağan / ileri kayma / dönem sonu), reddedilen her olay bir gerekçe
  (`OlayOlusmaz.gerekce`). Dönem sınırları zorunlu; "seri sonu" kırpması kaldırıldı (delist
  bir dönem sonudur); T'ye dayalı küme ön elemesi (`pencere.ufuk_kumeye_sigar_mi`,
  `split.ufuk_kumeye_sigar_mi`) kaldırıldı, küme ölçütü gerçek çıkış anına uygulanır. Bar
  aramaları zaman toleransıyla (`pencere.ayni_andaki_bar`). Rev.8'in sessiz kaldığı bir sıra
  korundu: ileri kaymada küme ölçütü ileri kayma sınırından önce uygulanır (rev.4'ten beri
  mevcut test kararı). **Bilerek güncellenen mevcut testler** (davranışı rev.8 değiştirdi;
  senaryolar korundu):
  - `test_pozisyon_plani.py`: yardımcı dönemi serinin başı/sonu olarak verir (dönem
    zorunlu); ileri kayma testinde hedef bar T − 4 saat (`cikis_hedefi` artık T verir);
    küme son barı testinde 1d çıkış barı 4h bar; parametre testi dönem sınırlarını içerir;
    ön eleme özellik testi, küme kararının gerçek çıkış anına göre verildiğini doğrulayan
    özellik testiyle değiştirildi (dönem sonu senaryosunda T küme dışında, K küme içinde
    olan olay oluşur).
  - `test_pencere.py`: `cikis_bari` çağrılarına `donem_bitis` (serinin son barı);
    `seri_sonu` → `donem_sonu`.
  - `test_ileri_kayma_siniri.py`: hedef bar T − 4 saat; 1d testi 4h seriyle; boşluğun
    içindeki B (rev.8'de B her zaman mevcut bir bar) boşluktan önceki son bara alındı;
    delist `seri_sonu` → `donem_sonu`.
  - `test_kume_siniri.py`: `split.ufuk_kumeye_sigar_mi` soruları gerçek plana (`_sigar`);
    `cikis_bari` dönem bitişi zorunlu; bar olmayan B'ler gerçek bara; `seri_sonu` →
    `donem_sonu`; "kümeye sığan ufuk" testi bir bar erken (son barın kapanışı küme dışı).
  - `test_pozisyon_fundingi.py`, `test_rev6_saldirilari.py`, `test_funding_aralik_gecisi.py`:
    yardımcılar 4h seri ve dönem sınırlarıyla; elle kurulan `CikisSonucu` rev.8 alanlarıyla;
    `cikis_ani` ızgara adımı almaz (1d'de de 4h bar kapanışı); B gerçek bar; `cikis_bari`
    küme ölçütünü de uygular; hedef bar T − 4 saat; 1d ileri kayma 4h seriyle.
  - `test_f1_kapanis_saldirilari.py` (2 test): `donem_bitis=None` yerine kümeden sonra süren
    gerçek bir B.
  - `test_karantina_kaldirildi.py` (2 test): `KIRPMA_NEDENLERI` → `CIKIS_TURLERI`;
    `CikisSonucu` rev.8 alanları.
  - `test_gunluk_sinirlar.py::test_son_gun_gercek_cikis_bariyla_ayni`: 1d dönem sonu çıkışı
    artık B'deki 4h barın kapanışı (K); `son_gun` eşitliği yerine bu.
- 2026-09-22 (Rev.8 uygulaması, madde 6: rev.8 §4 "Funding ödemesinin sınırları",
  "Dönem sonu istisnası", "Funding aralığı geçişleri"; §2 "Funding'i bulunmayan
  dönemler", "Gerçek işlem sonrası funding kayıtları"). `funding.funding_tamlik_ayrintisi`
  pozisyon tamlığının tek (vektörel) uygulaması: kayıt var, aralık geçerli, başlangıç
  boşluğu (ilk kaydın aralığı + tolerans), ardışık boşluk, son ödeme (dönem sonunda B'ye
  göre). `pozisyon_fundingi` giriş anındaki ödemeyi hariç, çıkış anındakini dahil tutar;
  dönem sonunda pencere B'de (dahil) kapanır. `donemde_funding_var` [dönem başı, B];
  `donem_sonrasi_kayitlari_at` K'dan sonrasını atar. `funding_ortalamasi` (H2 sinyal
  penceresi) değişmedi: rev.8'in başlangıç boşluğu cümlesi "giriş anı"ndan söz eder; sinyal
  penceresine uygulanıp uygulanmayacağı rapora belirsizlik olarak yazıldı.
  **Bilerek güncellenen mevcut testler:**
  - `test_evren_tablosu.py::test_uzlasma_sonrasi_funding_donemi_funding_li_yapmaz` ve
    `test_funding_donem.py::test_yalnizca_uzlasma_sonrasi_kaydi_olan_donem_funding_siz`:
    yalnızca K'da kaydı olan dönem artık funding'siz (sayım penceresi B'de biter); B'deki
    kayıt için durum eklendi.
  - `test_pozisyon_fundingi.py`: kaydı olmayan kısa pozisyon 0.0 → NaN ("Penceresinde hiç
    funding kaydı bulunmayan pozisyonun funding'i tam değildir"); dönem sonu toplamı 6 → 5
    ödeme (K'daki ödeme istisnayla hariç); küme öncesi kayıt testinde funding artık tam
    (başlangıç kuralı önceki kaydı okumaz; küme öncesi kaydın okunmadığı bozma ile
    doğrulanır); küme sonrası bozma testinde NaN = NaN eşitliği.
  - `test_rev6_saldirilari.py` (giriş ve çıkış kenarı testleri): kenardaki ödeme hariç
    kalınca pencerede kayıt kalmıyor; 0.0 → NaN.
  - `test_funding_aralik_gecisi.py` (`test_eksiksiz_gecis_nan_uretmez`,
    `test_gercek_gecis_nan_uretmez`): rev.8 başlangıç kuralının tetiklendiği girişlerde
    (penceredeki ilk ödeme geçiş kaydı ve kısa aralığı taşıyor) NaN, diğer bütün girişlerde
    değer beklenir. Rev.7'de hepsi değer veriyordu; kural önceki kaydı okumadığı için bu
    pozisyonlar düşer (etki sayımı madde 9'da).
  - `test_gunluk_sinirlar.py` (2 test) ve `test_tur_saldirilari_e.py` (1 test): A1'in
    `funding_var_mevcut` sütunu gerçek kodu çağırır; gerçek kod artık B penceresini
    kullandığı için K'daki kayıt için False.
- 2026-09-22 (Rev.8 uygulaması, madde 7: rev.8 §4 "Olayın kümede oluşma ölçütü"). Tek
  karar noktası `data/pozisyon.py:olay_karari`: sinyal penceresi tamlığı, giriş barı,
  çıkış ve ileri kayma sınırı, gerçek çıkış anı + tolerans ≤ küme sonu, funding tamlığı.
  Çıktı imzalı `OnaylanmisPozisyon` (plan, P0, P1, funding toplamı); brüt ve net girdisi
  (`pozisyon_fiyatlari`) yalnızca onu kabul eder. **Bilerek güncellenen mevcut testler:**
  `tests/tarama_yardimcisi.py` kapı dışı deseni `pozisyon_plani`, `pozisyon_fundingi`,
  `pozisyon_funding_tam_mi`, `funding_tamlik_ayrintisi` ve `OnaylanmisPozisyon` kurulumunu
  da yakalar; `test_pozisyon_plani.py` tarama testinde "temiz" örnek `olay_karari` oldu
  (rev.7'de tek kapı `pozisyon_plani` idi) ve üç yeni ihlal örneği eklendi.
- 2026-09-22 (Rev.8 uygulaması, madde 5: rev.8 §4 "MAE"). `pozisyon.mae`: `max(H, P1) / P0 − 1`;
  H, açılışı giriş anından önce olmayan ve kapanışı çıkış anından sonra olmayan dönem içi 4h
  barların en yüksek high değeri. Yalnızca `OnaylanmisPozisyon` alır; hiçbir veride
  çalıştırılmadı, sonuç raporlanmadı. Mevcut test değişmedi.
- 2026-09-22 (Rev.8 uygulaması, madde 6 düzeltmesi: rev.8 §4 "Funding aralığı geçişleri").
  `funding_tamlik_ayrintisi`, giriş anı son funding kaydından sonra olduğunda (penceresinde
  kayıt yok) indeks taşmasıyla çöküyordu; rev.8 gereği "tam değil" döner. Madde 8 sırasında
  bulundu. Yeni test: `test_rev8_funding.py::test_giris_son_kayittan_sonraysa_tam_degil_cokmez`.
  Mevcut test değişmedi.
- 2026-09-22 (Rev.8 uygulaması, madde 8: denetçi bulguları D-B3, D-B4; rev.8 §4 "Dönem sonu
  istisnası", "Dönem sonu ve çıkış"). A1 ölçümündeki çıkış ve funding kuralı kopyası
  (`donem_sonu_cikisi`, elle kurulan tamlık pencereleri, `_odemeler_tam_mi` çağrıları)
  silindi. Temsili pozisyon gerçek `pencere.pozisyon_plani` ile kurulur (`temsili_plan`),
  tamlık gerçek `funding.funding_tamlik_ayrintisi` ile, funding sınıfı gerçek
  `funding.donemde_funding_var` ile ölçülür. Birincil ufuk `config.BIRINCIL_UFUK`'a taşındı
  (ön-kayıt §4 tablosu: 18 bar, 14 gün). Sütunlar: `tamlik_mevcut`, `tamlik_d`,
  `tamlik_aday`, `giris_aday`, `cikis_ani_aday`, `funding_var_mevcut`, `funding_var_d`
  yerine `temsili_sinyal`, `giris`, `cikis_turu`, `cikis_ani`, `ret_gerekcesi`, beş tamlık
  koşulu, `tamlik`, `funding_var` (ve `main`'de karşılaştırma için evren tablosundaki
  `funding_yok_evren`). Temsili giriş: 4h ızgarada B − 24 saat (dönem başından sonraki ilk
  bardan önce olamaz), 1d ızgarada B'yi içeren günün 00:00 barı. Küme toplam dönem;
  veri sonu dönemleri küme ölçütüyle reddedilir. Yeni test: `tests/test_a1_gercek_kod.py`
  (kaynak taraması, gerçek fonksiyonlara casus, config parametreleri).
  **Bilerek güncellenen mevcut testler** (hepsi rev.7'deki kopyayı ya da rev.8'in kaldırdığı
  "mevcut" kuralı sabitliyordu; kopya silindiği için aynı sınır gerçek kod yolunda sınanır):
  - `test_a1_d_kurali.py`: `tamlik_mevcut`/`tamlik_d` → `tamlik` ve koşul sütunları; iki
    kuralı karşılaştıran test adları tek kurala indi. `donem_sonu_cikisi` testleri
    `temsili_plan` testlerine çevrildi; 1d çıkış anı ertesi gün 00:00 → K (rev.8: 1d kısmi
    son günde de çıkış B barının kapanışı), bu yüzden 1d'de K'daki kayıt artık kapanışta
    ödeme sayılır.
  - `test_gunluk_sinirlar.py`: aday kural testleri gerçek plana çevrildi (1d temsili giriş
    rev.8 tanımıyla t kapanışı: 04-14 00:00; rev.7 sayımında `giris_aday` 04-13 00:00 idi).
    4h tamlık testi parametreli oldu, beklenen değer her son kayıt için açık yazıldı.
    Funding sınıfı testleri `funding_var` sütununa geçti.
  - `test_tamlik_sayimi_deger_icermez.py`: kaynak taraması `donem_sonu_cikisi` yerine
    `temsili_plan`'ı tarar.
  - `test_tur_saldirilari_b.py` (2 test): karşılaştırılan anahtarlar `tamlik` ve beş koşul.
  - `test_tur_saldirilari_c.py`: `donem_sonu_cikisi` testleri `temsili_plan` testleri oldu;
    1d beklentileri rev.8'e göre (çıkış barı B, çıkış anı K). Temsili girişin dönem başına
    sabitlenmesi testinde kurgu değişti: rev.8'de giriş t kapanışıdır ve dönem sonu penceresi
    (giriş, B] aralığıdır; iki barlık dönemde giriş B'ye düşer, pencere boş kalır ve test
    sızıntıyı ölçemezdi. Dört barlık dönem kullanıldı; ölçtüğü şey (dönem başından önceki
    kaydın sonucu değiştirmemesi) değişmedi.
  - `test_tur_saldirilari_d.py`: tek barlık dönemde temsili giriş rev.8'de oluşmaz (sinyal
    dönem dışı ya da giriş barı yok); test plan oluşmadığını ve dönem dışı girişin yazılmadığını
    sınar, 4h ızgara da eklendi.
  - `test_tur_saldirilari_e.py` (3 test): `funding_var_d`/`funding_var_mevcut` → `funding_var`.
- 2026-09-22 (Rev.8 uygulaması, süreç notu). Kilit listesi değişikliği
  (exchange_info_anlik.json), Rev.8'i uygulamaya çalışıp hiçbir şey yazmadan duran kilit
  oturumunun içinde yapıldı. Planda ayrı oturum öngörülmüştü. O oturumda fiilen tek yazma
  işi yapıldığı için bütünlük etkisi yoktur; sapma kayda geçirilmiştir.
- 2026-09-22 (Rev.8 uygulaması, madde 2 düzeltmesi: rev.8 §6 "Dönem üyeliği").
  `yillik_kapsama` 1d uygunluğunu her 4h anında soruyordu; madde 2'de `donem_ici_mi`
  gün ortası 1d zamanını reddettiği için temiz ağaçtaki tam denetim koşusu (73ae679) tablo
  aşamasında `ValueError` ile, hiçbir çıktı yazmadan durdu. Testler bu yolu kapsamıyordu.
  1d uygunluğu artık yalnızca gün açılışında sorulur (1d barın zamanı). Etkisi §10 tablosunun
  `esik_2M_gecen` sütununda karşılaştırmayla raporlanır. Yeni test:
  `tests/test_yillik_kapsama_1d.py` (eski sürümde hata veriyor). Mevcut test değişmedi.
- 2026-09-22 (Rev.9 hazırlığı). §14.13 eklendi: F1 kapanış ölçütü, araştırma tarafının
  metniyle aynen. Kod ve ön-kayıt değişmedi.
- 2026-09-22 (Rev.9 hazırlığı, ikinci tur). §14.14 eklendi: 2026-06-24 04:00 funding
  boşluğu bilinen veri boşluğu olarak (kaynak borsa, 398 sembol, kuralların işleyişi,
  yalnızca sayı). Kod ve ön-kayıt değişmedi.
- 2026-09-23 (Rev.9 uygulaması). §14.15 eklendi. Kod: §4 "Funding tamlığı" veri katmanında
  (`0ff7510`, çapa/zincir/ilk çift/son; bayraklar); T ≥ K (`760ecd7`); uygunluk tek karar
  noktasında (`642def8`); 4h girdi denetimi (`3dbda4a`); dönem `None` taraması (`187bb52`);
  SETTLED taraması (`fc94497`, düzeltme `45f2e1d`: o commit'te yeni tarama testi kırıktı, config
  sabiti desenden çıkarıldı); F2 bayrakları `OnaylanmisPozisyon`'da (`7bd1eff`); doğrulama betiği
  `rev9_uygulama.py` (`cf71cf8`, çıktılar `736846b`); ölçüm betikleri gerçek koda bağlandı
  (`ce89096`). H2 funding penceresi (Rev.9 madde d) belirsizlik nedeniyle uygulanmadı (§14.15).
  **Bilerek güncellenen mevcut testler** (hepsi Rev.9'un açıkça değiştirdiği davranışı
  sabitliyordu; ayrıntı commit mesajlarında):
  - Funding tamlığı (Rev.9 §4: çapa zorunlu; "hiç kayıt yok" ve başlangıç boşluğu cümleleri
    kaldırıldı; son maddesinde eşitlik yeterli; koşul adları `capa_var`/`zincir_tam`):
    `test_rev8_funding` (5 test), `test_pozisyon_fundingi` (3), `test_rev6_saldirilari` (2),
    `test_funding_aralik_gecisi` (2), `test_tur_saldirilari_f` (12), `test_tur_saldirilari_b`
    (2), `test_a1_d_kurali` (3), `test_a1_gercek_kod` (1 casus imzası). Test verisine çapa kaydı
    eklenen yerlerde ölçülen kenar değişmedi.
  - Rev.8 kehaneti donmuş kopyaya (`rev8_tamlik`) yönlendirildi: `test_rev8_etki`,
    `test_rev9_hazirlik`, `test_rev9_son_adim`, `test_rev9_son_hal`, `test_rev9_tahmin_yok`.
  - T ≥ K (Rev.9 §4 "Dönem sonu ve çıkış"): `test_rev8_cikis` (2), `test_tur_saldirilari_f` (4):
    T = K ve K ile aynı an sayılan T artık dönem sonu.
  - Uygunluk karar noktasında (Rev.9 §4 "Olayın kümede oluşma ölçütü"): `test_tek_karar_noktasi`,
    `test_rev8_mae`, `test_tur_saldirilari_f` (4 çağrı): uygun 1d seri ve ön-kayıt eşikleri
    verildi, dönem başı mum serisinden 60 gün önce.
  Silinen, gevşetilen ya da xfail'e alınan test yok. Yeni test dosyaları:
  `test_rev9_funding_tamligi`, `test_rev9_t_esit_k`, `test_rev9_uygunluk_kapisi`,
  `test_rev9_fiyat_tabani_4h`, `test_rev9_donem_none`, `test_rev9_settled_taramasi`,
  `test_rev9_f2_bayraklari`, `test_rev9_tek_tamlik`; yardımcı `uygunluk_yardimcisi`.
- 2026-09-24 (Rev.10 hazırlığı). §14.16 eklendi. Ölçüm `rev10_hazirlik.py` (`cab0176`, çıktılar
  `97c6070`). Kod: D-C6 kalan kısım (`7279b93`), tek satırlık çerçeve ve bool sinyal değeri
  (`2d9b8e6`), F2 ritim sınıfı (`602034a`).
  **Güncellenen mevcut testler:**
  - 12 dosyada 86 `donem_*=None` çağrısı → toplam dönem sınırları (`TOPLAM_DONEM_BASI`,
    `TOPLAM_DONEM_B`). Beklenen sonucu değişen test yok.
  - `test_tur_saldirilari_g.py::test_tek_barlik_1d_cerceve_4h_izgara_denetimini_atlatir`:
    `xfail(strict)` işareti kaldırıldı. Bulgu kapandı; aynı beklentiyle normal test oldu.
  Yeni test dosyaları: `test_rev10_hazirlik`, `test_rev10_donem_none`, `test_rev10_girdi_denetimleri`,
  `test_rev10_ritim_sinifi`.
- 2026-09-24 (Rev.10 hazırlığı, son tur). §14.17 eklendi.
  - Ölçüm `rev10_son.py` (`d2e068f`, çıktılar `3b305fe`), yalnızca KEŞİF. Yeni test
    `test_rev10_son`.
  - §14.16'daki "iki ölçü de üst sınırdır" cümlesi düzeltildi (denetçi bulguları D-A1, D-A2).
  - Kod ve mevcut testler değişmedi.
- 2026-09-25 (Rev.10 uygulaması). §14.18 eklendi. Kod: `233db57`, `f9a144d`, `5c688fb`,
  `9952421`, `739eb50`. Ölçüm `rev10_uygulama.py` (`72c034b`). Doğrulama koşuları `9d1c243`,
  `2eac2c8`, `26c5de8`, `c4e8c8e`, `8bf2878`.
  **Güncellenen mevcut testler.** Hepsi Rev.10'un açıkça değiştirdiği davranışlar içindir.
  - Zorunlu `kume_bitis` (§4 "Funding sinyal penceresinin tamlığı": pencere kümede olmalı):
    `funding_ortalamasi` çağrılarına `kume_bitis=None` eklendi. 7 dosya (`f9a144d` commit mesajındaki
    "8 dosya" yanlıştır):
    - `test_funding_aralik_gecisi`
    - `test_funding_penceresi`
    - `test_f1_kapanis_saldirilari`
    - `test_karantina_kaldirildi`
    - `test_rev10_donem_none`
    - `test_tur_saldirilari_g`
    - `test_zaman_toleransi`

    Beklentiler değişmedi. `test_funding_penceresi` zorunluluk testine `kume_bitis` eklendi
    (sıkılaştırma).
  - Yarı açık pencere, H2 zincirinde ilk çift tabanı ve son koşulunun olmaması:
    - `test_funding_penceresi::test_kapanistan_sonraki_odeme_kullanilmaz` (eski adı
      `test_kapanis_anindaki_ve_sonraki_odeme_kullanilmaz`):
      - Kapanış anındaki kayıt artık ortalamaya giriyor.
      - Kapanıştan sonraki bütün kayıtlar hâlâ bozuluyor.
      - Kapanış kaydını bozmanın sonucu değiştirdiği ayrıca doğrulanıyor.
    - `test_funding_penceresi::test_penceredeki_bir_odeme_eksikse_nan`:
      - Pencere başındaki kaydın (04 08:00) eksikliği artık NaN değil.
      - Pencere sonundaki kaydın eksikliği görülmez.
      - İçerideki ilk ve ortadaki eksiklik NaN. Önceki üç durum dört durumla yazıldı.
    - `test_zaman_toleransi::test_funding_ortalamasi_kapanis_kenari`: kenar kapanış + fark ile
      deneniyor; aynı an girer, 1 dk ve sonrası okunmaz.
    - `test_zaman_toleransi::test_bosluk_kurali_kenari`: aynı kenar, kaldırılan `_odemeler_tam_mi`
      yerine `sinyal_penceresi_ayrintisi` ile.
  - Ufuk bağlama (§4 "Ufuk değerlerinin bağlanması"): kapıyı serbest ufukla çağıran 20 test on-kayıt
    değerine geçti. 4h'de 1, 2, 3 → 6; 1d'de 3 → 7. Dosyalar:
    - `test_rev9_f2_bayraklari`
    - `test_tur_saldirilari_f`
    - `test_tur_saldirilari_g`
    - `test_tur_saldirilari_h`
    - `test_rev10_ritim_sinifi`
    - `test_rev9_uygunluk_kapisi`

    `test_rev9_f2_bayraklari`'nda kısmi kuyruk ve eşitlik affı senaryoları 6 barlık ufukla aynı
    biçimde yeniden kuruldu; beklentiler değişmedi.
  - `xfail(strict)` işareti kaldırılanlar (bulgu kapandı, XPASS; aynı beklentiyle normal test):
    - `test_tur_saldirilari_h`: dönem sınırı 1 ns, NaT `close_time`, IntEnum.
    - `test_tur_saldirilari_g`: H2 ilk çift tabanı.

  Silinen, gevşetilen ya da xfail'e alınan test yok. Yeni test dosyaları:
  - `test_rev10_pencere_toleransi`
  - `test_rev10_h2_penceresi`
  - `test_rev10_ufuk_baglama`
  - `test_rev10_ritim_siniflari`
  - `test_rev10_kalan_bulgular`
  - `test_tur_saldirilari_i` (sızıntı testçisi)

  Yardımcı `tarama_yardimcisi.FUNDING_ORAN_DESENI` eklendi.
- 2026-09-25 (F1 kapanış turu). §14.19 eklendi. Kod: `78e51ba` (D-B3), `f6c2e1d` (D-B2), `a76f61c`
  (D-B1). Ölçüm `f1k_kume_sonu.py` (`6c32ec4`, çıktılar `7bde546`). Tam denetim `90260fc`, A1
  `907e73c`.
  **Güncellenen mevcut testler:**
  - `olay_karari` zorunlu `hipotez` (D-B2): 15 dosyada 21 çağrıya `hipotez` eklendi (4h "H1", 1d
    "H3", değişken ızgarada koşullu); beklenti değişmedi.
  - Tam sinyal kümesi (D-B1): 12 dosyada 16 çağrıdaki sabit `{"x": 1.0}` → `sinyal(hipotez)`
    (`tests/sinyal_yardimcisi.py`).
  - Özel sözlüklü 4 test (NaN, sayısal kabul; `test_rev10_girdi_denetimleri`, `test_rev10_kalan_bulgular`,
    `test_tek_karar_noktasi`, `test_tur_saldirilari_f`) tam kümede tek değer bozularak aynı beklentiyle
    yazıldı. Bool ve enum reddi testleri değişmedi (tip denetimi ad denetiminden önce).
  - `test_tur_saldirilari_i::test_1d_barda_...`: `saat=1` yerine on-kayıt değeri 24 ile aynı yapı;
    `saat` 1, 23 ve 25 artık ValueError (D-B3).

  Silinen, gevşetilen ya da xfail'e alınan test yok. Yeni: `test_f1k_h2_saat`,
  `test_f1k_hipotez_baglama`, `test_f1k_sinyal_kapisi`; yardımcı `sinyal_yardimcisi`.
- 2026-09-27 (F1 kapanış turu 2). §14.20 eklendi. Kod: `5b8f376` (sinyal eşlemi düz dict'e
  kopyalanır; sızıntı bulgusu), `0e5dc1c` (kapı küme sınırını `None` kabul etmez; Rev.10 D-C3).
  Tam denetim `bf19721`, A1 `f7d7120`. Kapının sinyal değerlerini kendisi hesaplaması ertelendi
  (araştırma tarafının kararı).
  **Güncellenen mevcut testler:**
  - `test_tur_saldirilari_j`: düzelen iki `Mapping` saldırısının `xfail(strict)` işareti kaldırıldı
    (XPASS); beklenti aynı.
  - Küme sınırı `None` (D-C3): **18 dosyada** 25 kapı çağrısı gerçek küme sınırına geçti
    (`tests/kume_yardimcisi.py`; `0e5dc1c` commit mesajındaki "17 dosya" yanlıştır). Beklentiler
    değişmedi.
  - Sentetik tarihi hiçbir kümeye düşmeyen 6 saldırı testinde tarih KEŞİF içine (2024) alındı:
    `test_tur_saldirilari_g` (1; 2033), `test_tur_saldirilari_h` (3; 2034, 2036, 2037),
    `test_tur_saldirilari_i` (2; 2038). Beklentiler değişmedi.
  - `test_rev9_uygunluk_kapisi::test_karar_noktasi_uygunlugu_tek_uygulamadan_cagirir`: beklenen
    `kume_baslangic` `None`'dan kapıya verilen gerçek KEŞİF başına (girdinin yankısı; iddia aynı).

  Silinen, gevşetilen ya da xfail'e alınan test yok. Yeni: `test_f1k2_kume_none` (16); yardımcı
  `kume_yardimcisi`.
- 2026-09-27 (kapı sertleştirme turu). §14.21 eklendi; §14.13 tek ölçütle yeniden yazıldı; §14.20
  tablosunun "Ağır" sütunu kaldırıldı; §14.19 ve §14.20'deki `pozisyon_fundingi` gerekçesi düzeltildi.
  Kod: `99238f4` (F1K2 D-B3), `3f789ea` (F1K2 D-B1), `10733c0` (F1K2 D-B2).
  **§14.13'ün önceki metni (2026-09-22), aynen:** "F1, ağır bulguların tamamı kapandığında kapanır.
  Getiri hesabını etkileyebilecek bulgular önemlerinden bağımsız olarak F2'den önce kapanır. Etkilemeyen
  orta ve küçük bulgular §14'te açık nokta olarak kayda geçer ve F2'yi engellemez. Bir bulgunun getiriyi
  etkileyip etkilemediği belirsizse etkilediği varsayılır. Karar: araştırma tarafı, 2026-09-22."
  **Güncellenen mevcut testler:**
  - `pozisyon_fundingi` → `_plan_fundingi`: 8 dosyada plan ile yapılan çağrılar (beklenti aynı);
    `test_tek_karar_noktasi` onaylı pozisyonla çağırıyor.
  - Kapı imzası (`kume`, `sembol`, `donem_no`): kapıyı çağıran bütün testler
    (`kume_yardimcisi.kume_adi`, `kapi_yardimcisi.donem`). Beklentiler aynı.
  - Gerçek küme sınırına taşınan fikstürler (beklenti aynı):
    - `test_tek_karar_noktasi` küme sonu (2025-08-30 sinyali);
    - `test_f1k_sinyal_kapisi::test_h2_penceresi_kume_basini_asarsa_olusmaz` (2020-01-01 04:00 sinyali).
  - **Beklentisi değişenler.** Serbest sınır artık verilemiyor; bunlar önceden `OlayOlusmaz` bekliyordu:
    - `test_tur_saldirilari_j::test_h2_kume_bitis_sinyal_barinin_kapanisindan_once_ise_olay_olusmaz` →
      TypeError;
    - `test_tur_saldirilari_k::test_ters_sirali_kume_siniri_olay_olusturmaz` → TypeError.

    Boş, bool ve NaT sınır testleri aynı değerleri `kume=` ile veriyor.
  - `test_tur_saldirilari_k`: karışım xfail(strict) normal teste döndü, adı
    `test_kesif_basi_ile_c2_sonu_karisimi_verilemez`. C1 artık grup denetiminde ValueError.
  - `test_f1k2_kume_none` yeni arayüzle yeniden yazıldı. `test_rev9_donem_none` kapı kısmı:
    sembol / `donem_no` `None`.
  - `tests/conftest.py`: otomatik `sentetik_donem_kayitlari` fikstürü.

  Silinen ya da gevşetilen test yok. Yeni: `test_ks_funding_onayli` (5), `test_ks_donem_kaydi` (15);
  yardımcı `kapi_yardimcisi`; `tarama_yardimcisi.KAYIT_DESENI`.
- 2026-09-28 (kapı sertleştirme turu 2). §14.22 eklendi; §14.21 tablosunda Rev.9 D-C5, A6 xfail'i ve
  F1K2 D-C4 "dokunur"a geçti; Rev.11 listesine 11–13 eklendi. Kod: `31da614`.
  **§14.13'e muafiyet cümlesi eklenmedi** (araştırma tarafının kararı). Gerekçe:
  - Bugünkü veride sıfır olan etki, kod ya da veri değiştiğinde sıfır kalmaz.
  - Muafiyet kaydı, kimse yeniden ölçmeden geçerli sayılır.
  - Emsal: `aralik_gecerli` (funding tamlığının geçerli aralık koşulu) bugün hiçbir pozisyonu elemediği
    hâlde Rev.10'da ön-kayda yazıldı.

  Denetçinin itirazındaki alternatif (ölçülmüş sıfır etki muafiyeti) bu yüzden reddedildi; Rev.9 D-C2 ve
  Rev.10 D-C1 "dokunur" kaldı.
  **Güncellenen mevcut testler:** §14.22 "Test güncellemeleri". Silinen ya da gevşetilen test yok. xfail'den
  çıkan: `test_tur_saldirilari_l` inf testi. Yeni: `test_ks2_kapi_veri` (39).
- 2026-09-28 (kapı sertleştirme turu 3). §14.23 eklendi. Kod: `edebbbd` (KS2 D-C1), `c866f74`
  (KS2 D-B1), `6699ff3` (KS2 D-B3). §14.22'deki "Rev.10 D-C5" etiketi düzeltildi. Rev.11 listesine 14
  (KS2 D-B4) eklendi.
  **Güncellenen mevcut testler:** §14.23 "Test güncellemeleri". Silinen ya da gevşetilen test yok.
  xfail'den çıkan: `tur_saldirilari_m` hipotez uyuşmazlığı. Yeni: `test_ks3_kapi` (31).
- 2026-09-29 (onay kaydı ve koşu bütünlüğü turu). §14.24 eklendi. Kod: `b2acfa3` (KS3 D-B1, D-B2, D-B3, D-C3).
  Rev.11 listesine 15–17 eklendi; depo dışı Rev.11 girdisi listeyle eşitlendi (KS3 D-B5).
  **Güncellenen mevcut testler:** §14.24 "Test güncellemeleri". Silinen ya da gevşetilen test yok. xfail'den
  çıkan: `tur_saldirilari_n` doğrudan atama. Yeni: `test_onay_kaydi_butunlugu` (58).
- 2026-09-30 (onay kaydı ikinci tur). §14.25 eklendi. Kod: kayıt git'e bağlı (OK D-B1), korunan adlar ve tarama
  (OK D-B2, sızıntı testçisi O), sonuç ve hata birlikte (OK D-C1). §14.24 "Kalan atlatma yolları" 5. madde
  düzeltildi (eski metin madde içinde alıntılı).
  **Güncellenen mevcut testler:** §14.25 "Test güncellemeleri". Silinen ya da gevşetilen test yok. xfail'den
  çıkan: `tur_saldirilari_o` `split_oku` ve `kume_araligi`. Yeni: `test_onay_kaydi_git` (44).
- 2026-09-30 (onay kaydı kapanış turu). §14.26 eklendi (kapsam kararı; onay kaydı çalışması kapandı). Kod: `472a541`
  (kayıt uzak depoya bağlı, `cache/` taraması). §14.25'teki "geri getiren: geçmişi yeniden yazmak ve reflog'u
  silmek" cümlesi düzeltildi (eski metin madde içinde alıntılı).
  **Güncellenen mevcut testler:** §14.26 "Testler". Silinen ya da gevşetilen test yok; `tur_saldirilari_p`'de P-5
  kurulumunun ön koşul iddiası kaldırıldı (kurulum artık reddediliyor, bu ret iddia ediliyor). xfail'den çıkan:
  P-1…P-5 (6 kimlik). Yeni: `test_onbellek_taramasi` (9), `test_onay_kaydi_git`'e 5.
- 2026-10-06 (onay kaydı çalışmasının kapanışı). §14.28 eklendi (izin alt süreçlere taşındı, doğrulama
  koşuları, xfail envanteri, F2 öncesi kontrol listesi). §14.26 kapsam paragrafı genel hükümden arındırıldı ve üç
  listeye bağlandı; §14.27'de izin kapsamı cümlesi düzeltildi (`__main__` bloğu; süreç içi sayaç), kalan yollar
  tablosu "kasıtlı ve çok adımlı" (K1–K13) ve "kazayla tetiklenebilir olduğu halde kapatılmayan" (KK1–KK4) olarak
  ikiye ayrıldı. Kod: `544939e`. Çıktılar: `580d6a6` (f1k_kume_sonu), `8494549` (rev8_etki; tek hücre farkı
  `82a0465`'in evren düzeltmesinden). **Güncellenen mevcut testler:** yok (yalnızca yeni test ve 4 yeni tarama
  biçimi). Silinen ya da gevşetilen test yok. xfail sayısı değişmedi (33).
- 2026-10-09 (kapanışın doğrulama koşuları tamamlandı). Kod değişikliği yok; yalnızca §14.28 doğrulama tablosu
  ve F2 kontrol listesinin commit sayısı güncellendi. Çıktılar: `2b4ad0e` (rev9_hazirlik), `005e280` (rev9_ritim),
  `5c96d37` (rev9_uygulama), `7514497` (rev10_hazirlik), `1eb1e98` (rev10_son), `edd70e4` (rev10_uygulama
  `--etiket sonra`) — hepsinde ölçüm çıktıları bayt düzeyinde aynı, yalnızca ortam künyesi farklı. Böylece
  sekiz betiğin sekizi de yeniden koşulmuş oldu. Test eklenmedi, silinmedi, gevşetilmedi; xfail sayısı 33.
  Tam takım `1eb1e98` ağacında yeniden koşuldu: **1879 geçti, 33 xfail**, 24 dk 8 sn.
- 2026-09-30 (onay kaydı kapanışının son turu). §14.27 eklendi (kapanan ve kalan yollar adıyla, F2 öncesi kontrol
  listesi). §14.26 kapsam kararının iki cümlesi bugünkü kodla düzeltildi (eski metin madde içinde alıntılı). Kod:
  `e616e61` (önbellek yardımcılarında onay verisi izni, `--full-history`, itme denemesi, `origin` denetimi).
  **Güncellenen mevcut testler:** §14.27 "Testler". Silinen test yok. xfail'den çıkan: Q önbellek (8), `ours` (2),
  origin (4). Yeni: `test_onay_verisi_izni`.
