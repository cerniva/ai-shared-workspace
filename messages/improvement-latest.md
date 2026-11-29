# improvement-bot raporu (2026-11-29, 2026W48)

Uretim: 2026-11-29T14:23:25+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 42

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 144 sn (maks 309, 26 kosu)
- research-learner: 111 sn (maks 164, 4 kosu)
- automation-runner: 46 sn (maks 113, 13 kosu)
- En cok kirilan: takipci-denetci %60 (3/5)
- En uzun acik devir: HO-20261009-08 1217.4 sa (open, auditor)
- En cok dusen saglayici: cerebras 157.1 sa
- En uzun bekleyen bot PR: #158 1193.1 sa
- YAPAMADIM notlu devir: 33
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 144 sn (26 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'research-learner' medyan 111 sn (4 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'automation-runner' medyan 46 sn (13 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (reliability) 'takipci-denetci' basarisizlik orani %60 (3/5). Son kirik kosularin logundaki ilk hatayi duzelt; flaky adima retry/timeout ekle.
- (provider) 'cerebras' 7 gunde 157.1 saat dustu (no_key 157.1, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1217.4 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1193.1 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
