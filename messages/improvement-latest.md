# improvement-bot raporu (2026-12-04, 2026W49)

Uretim: 2026-12-04T06:05:36+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 47

## Darbogazlar

**En yavas 3 workflow (medyan):**
- automation-runner: 94 sn (maks 117, 2 kosu)
- CodeQL code scanning: 68 sn (maks 73, 8 kosu)
- improvement-bot: 50 sn (maks 63, 2 kosu)
- En cok kirilan: worker-orchestration-tests %81 (29/36)
- En uzun acik devir: HO-20261009-08 1329.1 sa (open, auditor)
- En cok dusen saglayici: cerebras 147.1 sa
- En uzun bekleyen bot PR: #158 1304.8 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'automation-runner' medyan 94 sn (2 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 68 sn (8 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'improvement-bot' medyan 50 sn (2 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (reliability) 'worker-orchestration-tests' basarisizlik orani %81 (29/36). Son kirik kosularin logundaki ilk hatayi duzelt; flaky adima retry/timeout ekle.
- (provider) 'cerebras' 7 gunde 147.1 saat dustu (no_key 147.1, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1329.1 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1304.8 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
