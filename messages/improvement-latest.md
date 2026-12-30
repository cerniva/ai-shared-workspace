# improvement-bot raporu (2026-12-30, 2026W53)

Uretim: 2026-12-30T12:57:23+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 53

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 192 sn (maks 248, 20 kosu)
- CodeQL code scanning: 68 sn (maks 68, 1 kosu)
- automation-runner: 59 sn (maks 134, 17 kosu)
- En cok kirilan: yok
- En uzun acik devir: HO-20261009-08 1960.0 sa (open, auditor)
- En cok dusen saglayici: cerebras 159.4 sa
- En uzun bekleyen bot PR: #158 1935.6 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 192 sn (20 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 68 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'automation-runner' medyan 59 sn (17 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (provider) 'cerebras' 7 gunde 159.4 saat dustu (no_key 159.4, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1960.0 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1935.6 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
