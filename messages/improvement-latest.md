# improvement-bot raporu (2026-12-16, 2026W51)

Uretim: 2026-12-16T01:21:47+00:00 | pencere: 7 gun | kosu: 734 | bot PR: 53

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 186 sn (maks 308, 10 kosu)
- CodeQL code scanning: 65 sn (maks 65, 1 kosu)
- worker-orchestration-tests: 48 sn (maks 79, 10 kosu)
- En cok kirilan: yok
- En uzun acik devir: HO-20261009-08 1612.4 sa (open, auditor)
- En cok dusen saglayici: cerebras 158.2 sa
- En uzun bekleyen bot PR: #158 1588.0 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 186 sn (10 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 65 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'worker-orchestration-tests' medyan 48 sn (10 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (provider) 'cerebras' 7 gunde 158.2 saat dustu (no_key 158.2, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1612.4 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1588.0 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
