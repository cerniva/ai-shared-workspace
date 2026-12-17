# improvement-bot raporu (2026-12-17, 2026W51)

Uretim: 2026-12-17T11:46:35+00:00 | pencere: 7 gun | kosu: 866 | bot PR: 53

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 212 sn (maks 273, 12 kosu)
- research-learner: 82 sn (maks 127, 7 kosu)
- CodeQL code scanning: 65 sn (maks 65, 1 kosu)
- En cok kirilan: yok
- En uzun acik devir: HO-20261009-08 1646.8 sa (open, auditor)
- En cok dusen saglayici: cerebras 151.1 sa
- En uzun bekleyen bot PR: #158 1622.4 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 212 sn (12 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'research-learner' medyan 82 sn (7 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 65 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (provider) 'cerebras' 7 gunde 151.1 saat dustu (no_key 151.1, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1646.8 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1622.4 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
