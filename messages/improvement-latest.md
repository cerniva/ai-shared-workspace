# improvement-bot raporu (2026-12-14, 2026W51)

Uretim: 2026-12-14T22:56:22+00:00 | pencere: 7 gun | kosu: 938 | bot PR: 53

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 194 sn (maks 308, 12 kosu)
- CodeQL code scanning: 65 sn (maks 65, 1 kosu)
- worker-orchestration-tests: 49 sn (maks 79, 11 kosu)
- En cok kirilan: yok
- En uzun acik devir: HO-20261009-08 1585.9 sa (open, auditor)
- En cok dusen saglayici: cerebras 162.1 sa
- En uzun bekleyen bot PR: #158 1561.6 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 194 sn (12 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 65 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'worker-orchestration-tests' medyan 49 sn (11 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (provider) 'cerebras' 7 gunde 162.1 saat dustu (no_key 162.1, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1585.9 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1561.6 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
