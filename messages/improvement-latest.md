# improvement-bot raporu (2026-12-16, 2026W51)

Uretim: 2026-12-16T16:06:09+00:00 | pencere: 7 gun | kosu: 811 | bot PR: 53

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 206 sn (maks 308, 11 kosu)
- CodeQL code scanning: 65 sn (maks 65, 1 kosu)
- research-learner: 54 sn (maks 126, 7 kosu)
- En cok kirilan: yok
- En uzun acik devir: HO-20261009-08 1627.1 sa (open, auditor)
- En cok dusen saglayici: cerebras 159.4 sa
- En uzun bekleyen bot PR: #158 1602.8 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 206 sn (11 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 65 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'research-learner' medyan 54 sn (7 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (provider) 'cerebras' 7 gunde 159.4 saat dustu (no_key 159.4, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1627.1 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1602.8 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
