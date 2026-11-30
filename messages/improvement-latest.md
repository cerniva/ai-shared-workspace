# improvement-bot raporu (2026-11-30, 2026W49)

Uretim: 2026-11-30T17:06:50+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 42

## Darbogazlar

**En yavas 3 workflow (medyan):**
- auto-merge-gate: 143 sn (maks 257, 23 kosu)
- research-learner: 111 sn (maks 164, 4 kosu)
- CodeQL code scanning: 81 sn (maks 81, 1 kosu)
- En cok kirilan: yok
- En uzun acik devir: HO-20261009-08 1244.1 sa (open, auditor)
- En cok dusen saglayici: cerebras 154.9 sa
- En uzun bekleyen bot PR: #158 1219.8 sa
- YAPAMADIM notlu devir: 33
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'auto-merge-gate' medyan 143 sn (23 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'research-learner' medyan 111 sn (4 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 81 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (provider) 'cerebras' 7 gunde 154.9 saat dustu (no_key 154.9, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1244.1 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1219.8 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
