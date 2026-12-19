# improvement-bot raporu (2026-12-19, 2026W51)

Uretim: 2026-12-19T10:52:23+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 53

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 206 sn (maks 273, 18 kosu)
- research-learner: 87 sn (maks 150, 7 kosu)
- automation-runner: 73 sn (maks 125, 16 kosu)
- En cok kirilan: yok
- En uzun acik devir: HO-20261009-08 1693.9 sa (open, auditor)
- En cok dusen saglayici: cerebras 150.2 sa
- En uzun bekleyen bot PR: #158 1669.5 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 206 sn (18 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'research-learner' medyan 87 sn (7 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'automation-runner' medyan 73 sn (16 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (provider) 'cerebras' 7 gunde 150.2 saat dustu (no_key 150.2, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1693.9 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1669.5 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
