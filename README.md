# Baret — Multichain & Yatırımcı Hazırlığı

Bu repo, Baret'i tek bir multichain ürüne dönüştürme planının ve yatırımcı hazırlığının merkezi. Kod burada değil; her zincirin kodu kendi reposunda (aşağıda). Son güncelleme: 2026-10-23.

## Yatırımcı dosyaları (`Investor-PDFs/`)

Hepsi İngilizce.

| Dosya | Ne işe yarar | Ne zaman |
|---|---|---|
| [1-Baret-One-Pager.pdf](Investor-PDFs/1-Baret-One-Pager.pdf) | Tek sayfalık özet + yatırım talebi | İlk e-postaya ek |
| [2-Baret-Pitch-Deck.pdf](Investor-PDFs/2-Baret-Pitch-Deck.pdf) | 15 slaytlık sunum | Görüşmede ekranda |
| [3-Baret-Investment-Memo.pdf](Investor-PDFs/3-Baret-Investment-Memo.pdf) | 11 sayfa: pazar araştırması, rakipler, iş modeli, finansal plan, talep, kilometre taşları, riskler | "Detay gönderir misin?" denince |
| [4-Baret-Technical-Proof-Brief.pdf](Investor-PDFs/4-Baret-Technical-Proof-Brief.pdf) | Kontrat adresleri, işlem linkleri, ne canlı / ne değil | Teknik soru gelirse |
| [5-Baret-Financial-Model.xlsx](Investor-PDFs/5-Baret-Financial-Model.xlsx) | Düzenlenebilir model; mavi hücreleri değiştir, her şey yeniden hesaplanır | Model istenirse |

**Yatırımcı hazırlık dokümanı (Türkçe, Claude Docs):** [Baret — Yatırımcı Hazırlık Dosyası](https://claude.ai/code/artifact/08033125-db0f-4f89-bde5-32c7db09b0b4) — 51 olası soru + cevap durumları, kanıt tablosu, data room listesi, yapılacaklar.

## Ana rakamlar

- **Talep:** $750k pre-seed, post-money SAFE, $8M cap (yatırımcıya %9,4). Pazarlık aralığı $6–10M. Yalın seçenek ~$400k (sen + 1 mühendis, sadece EVM mainnet).
- **Harcama (ilk 18 ay):** $683k — ekip %58, güvenlik/audit %17, altyapı %9, büyüme %8, hukuk %6, araçlar %1. Sıfır gelirle ~20 ay runway.
- **Gelir modeli:** kontrol başına $0,005 (x402), API planları $99–1.500+/ay, kurumsal $25–100k/yıl. Kontrol başına maliyet ~$0,0008 → brüt marj ~%84.
- **Baz senaryo ARR:** M12 $60k · M18 $330k · M24 $655k; aylık başa baş M20. Temkinli senaryo: M18'de $68k.
- **Kilometre taşları:** Q1 2027 şirket + tek repo/tek çekirdek · Q2 2027 auditli EVM mainnet (Monad, Arc, Base) + Stellar çekirdekte + ücretli kontrol · H2 2027 10 entegrasyon + ilk kurumsal pilot · H1 2028 seed.

Varsayımlar (doğrulaman gereken): Türkiye merkezli maaşlar (sen $4k, kıdemli mühendis $6k), tur kapanışı Ocak 2027, fiyatlar ve büyüme oranları. Gelir rakamları hedeftir, tahmin değil.

## Zincir repoları

| Zincir | Repo | Durum |
|---|---|---|
| Monad (temel) | [HackerFetch/Baret-Metropolis](https://github.com/HackerFetch/Baret-Metropolis) | En olgun; testnet kontratları, npm paketleri, Venue entegrasyonu |
| Stellar | [Aeztrest/Baret-Stellar](https://github.com/Aeztrest/Baret-Stellar) | **Mainnet**'te MerchantSpendPolicy, 2 gerçek agent ödemesi |
| Casper | [Aeztrest/CasperBaret](https://github.com/Aeztrest/CasperBaret) | Testnet vault + x402 |
| GOAT (EVM) | [Aeztrest/Baret-GOAT](https://github.com/Aeztrest/Baret-GOAT) | Ayarlanabilir EVM sürümü; canlı API, vault deploy edilmedi |
| Midnight | [Aeztrest/Baret-Midnight](https://github.com/Aeztrest/Baret-Midnight) | Prototip, kontrat deploy edilmedi |
| Solana | [Aeztrest/BLACKTHORN](https://github.com/Aeztrest/BLACKTHORN) | İlk sürüm |
| Arc | — | Hedef (mainnet 2026-09-16, chain id 5042) |

Bu bilgisayarda zincir repoları bu klasörün içinde duruyor ama `.gitignore` ile bu repoya dahil edilmiyor.

## Açık işler

- [ ] Claude Doc'taki kanıt tablosunda GOAT satırı hâlâ "PaymentGuard (testnet 48816)" diyor; doğrusu: vault GOAT'ta deploy edilmedi.
- [ ] Meriç ve Hale ile yazılı katkı + IP devri sözleşmesi (sahiplik yok, sadece Metropolis ödül payı).
- [ ] Şirket kuruluşu (ülke kararı) ve cap table.
- [ ] Stellar mainnet agent yetkisi 2026-11-06'da doluyor; yenile.
- [ ] GOAT, Midnight, BLACKTHORN repolarının herkese açık olup olmayacağına karar ver.
- [ ] Görüşmelerden önce Render sunucularını ısıt (ilk istek 30–60 sn).
- [ ] Arc için trace destekli RPC sağlayıcısı seç.

## PDF'leri yeniden üretmek (`investor-source/`)

Python 3 + `openpyxl` ve Google Chrome gerekir.

```bash
cd investor-source
python model.py          # model.json (finansal model) üretir
python build_memo.py     # memo.html
python build_deck.py     # deck2.html
python xlsx_model.py     # Baret-Financial-Model.xlsx
# HTML → PDF:
chrome --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=memo.pdf memo.html
```

`onepager.html` ve `proof.html` doğrudan Chrome ile PDF'e basılır. Varsayımları değiştirmek için `model.py` (veya hızlı deneme için Excel'deki mavi hücreler).
