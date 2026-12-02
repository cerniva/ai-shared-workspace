# improvement-bot raporu (2026-12-01, 2026W49)

Uretim: 2026-12-01T23:59:44+00:00 | pencere: 7 gun | kosu: 1000 | bot PR: 45

## Darbogazlar

**En yavas 3 workflow (medyan):**
- tinyfish-youtube-analytics: 152 sn (maks 152, 1 kosu)
- CodeQL code scanning: 68 sn (maks 81, 5 kosu)
- research-learner: 67 sn (maks 139, 6 kosu)
- En cok kirilan: knowledge-lint %56 (9/16)
- En uzun acik devir: HO-20261009-08 1275.0 sa (open, auditor)
- En cok dusen saglayici: cerebras 162.2 sa
- En uzun bekleyen bot PR: #158 1250.7 sa
- YAPAMADIM notlu devir: 36
- Inaktiflikten kapanan schedule'li workflow: yok

## Oneriler

- (speedup) 'tinyfish-youtube-analytics' medyan 152 sn (1 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'CodeQL code scanning' medyan 68 sn (5 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (speedup) 'research-learner' medyan 67 sn (6 kosu). Pip/apt adimlarina actions/cache ekle, gereksiz adimlari paths filtresiyle atla, bagimsiz test adimlarini paralel job'a bol.
- (reliability) 'knowledge-lint' basarisizlik orani %56 (9/16). Son kirik kosularin logundaki ilk hatayi duzelt; flaky adima retry/timeout ekle.
- (provider) 'cerebras' 7 gunde 162.2 saat dustu (no_key 162.2, billing 0.0, quota 0.0). Fallback sirasinda geri al veya anahtar/kota duzelene kadar zincirden cikar.
- (handoff) HO-20261009-08 (auditor, open) 1275.0 saattir acik; sahibine hatirlat veya kapat.
- (review) bot PR #158 (bot/telegram-model-fallback-20261011) 1250.7 saattir bekliyor; incele/birlestir/kapat.

## Bu kosunun team-worker isi

- fail-knowledge-lint -> HO-IMP-20261201-fail-knowledge-lint (pending); model: gemini
