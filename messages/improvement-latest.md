# improvement-bot raporu (2026-12-03, 2026W49)

Uretim: 2026-12-03T05:15:21+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 46

## Darbogazlar

**En yavas 3 workflow (medyan):**
- tinyfish-youtube-analytics: 152 sn (maks 152, 1 kosu)
- CodeQL code scanning: 68 sn (maks 81, 8 kosu)
- research-learner: 59 sn (maks 72, 5 kosu)
- En cok kirilan: worker-orchestration-tests %82 (31/38)
- En uzun acik devir: HO-20261009-08 1304.3 sa (open, auditor)
- En cok dusen saglayici: cerebras 137.8 sa
- En uzun bekleyen bot PR: #158 1279.9 sa
- YAPAMADIM notlu devir: 36
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'tinyfish-youtube-analytics' medyan 152 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 68 sn (8 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'research-learner' medyan 59 sn (5 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (reliability) 'worker-orchestration-tests' basarisizlik orani %82 (31/38). Son kirik kosularin logundaki ilk hatayi duzelt; flaky adima retry/timeout ekle.
- (provider) 'cerebras' 7 gunde 137.8 saat dustu (no_key 137.8, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1304.3 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1279.9 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- fail-worker-orchestration-tests -> HO-IMP-20261203-fail-worker-orchestration-tests (pending); model: yok (kural tabanli)
