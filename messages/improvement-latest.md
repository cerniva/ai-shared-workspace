# improvement-bot raporu (2026-12-05, 2026W49)

Uretim: 2026-12-05T14:29:46+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 49

## Darbogazlar

**En yavas 3 workflow (medyan):**
- CodeQL code scanning: 70 sn (maks 71, 4 kosu)
- automation-runner: 59 sn (maks 117, 6 kosu)
- worker-orchestration-tests: 45 sn (maks 512, 30 kosu)
- En cok kirilan: worker-orchestration-tests %67 (20/30)
- En uzun acik devir: HO-20261009-08 1361.5 sa (open, auditor)
- En cok dusen saglayici: cerebras 156.8 sa
- En uzun bekleyen bot PR: #158 1337.2 sa
- YAPAMADIM notlu devir: 37
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'CodeQL code scanning' medyan 70 sn (4 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'automation-runner' medyan 59 sn (6 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'worker-orchestration-tests' medyan 45 sn (30 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (reliability) 'worker-orchestration-tests' basarisizlik orani %67 (20/30). Son kirik kosularin logundaki ilk hatayi duzelt; flaky adima retry/timeout ekle.
- (provider) 'cerebras' 7 gunde 156.8 saat dustu (no_key 156.8, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1361.5 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1337.2 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- yok (no_new_suggestion)
