# improvement-bot raporu (2026-12-12, 2026W50)

Uretim: 2026-12-12T20:52:24+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 53

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 170 sn (maks 35690, 28 kosu)
- CodeQL code scanning: 64 sn (maks 64, 1 kosu)
- worker-orchestration-tests: 47 sn (maks 35690, 18 kosu)
- En cok kirilan: takipci-denetci %57 (8/14)
- En uzun acik devir: HO-20261009-08 1535.9 sa (open, auditor)
- En cok dusen saglayici: cerebras 152.5 sa
- En uzun bekleyen bot PR: #158 1511.5 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 170 sn (28 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 64 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'worker-orchestration-tests' medyan 47 sn (18 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (reliability) 'takipci-denetci' basarisizlik orani %57 (8/14). Son kirik kosularin logundaki ilk hatayi duzelt; flaky adima retry/timeout ekle.
- (provider) 'cerebras' 7 gunde 152.5 saat dustu (no_key 152.5, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1535.9 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1511.5 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
