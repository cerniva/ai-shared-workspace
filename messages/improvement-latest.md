# improvement-bot raporu (2026-12-13, 2026W50)

Uretim: 2026-12-13T20:03:34+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 53

## Darbogazlar

**En yavas 3 workflow (medyan):**
- knowledge-promotion-pr-gate: 2722 sn (maks 5445, 2 kosu)
- auto-merge-gate: 205 sn (maks 5445, 16 kosu)
- CodeQL code scanning: 64 sn (maks 64, 1 kosu)
- En cok kirilan: takipci-denetci %60 (3/5)
- En uzun acik devir: HO-20261009-08 1559.1 sa (open, auditor)
- En cok dusen saglayici: cerebras 159.6 sa
- En uzun bekleyen bot PR: #158 1534.7 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'knowledge-promotion-pr-gate' medyan 2722 sn (2 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'auto-merge-gate' medyan 205 sn (16 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 64 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (reliability) 'takipci-denetci' basarisizlik orani %60 (3/5). Son kirik kosularin logundaki ilk hatayi duzelt; flaky adima retry/timeout ekle.
- (provider) 'cerebras' 7 gunde 159.6 saat dustu (no_key 159.6, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1559.1 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1534.7 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
