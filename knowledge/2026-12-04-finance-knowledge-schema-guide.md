# Finans Tarihi ve Bilgi Kayıtları Şema Kılavuzu (2026-12-04)

1970–2026 finans tarihi araştırması (`PR #443`, `FIN-HISTORY-1970-1989-GROK-20261201`) kapsamında **erken uyarı sinyali -> olay/kriz -> olumlu/olumsuz etkilenen yatırım araçları (hisse, emtia, tahvil, döviz, kripto, fon vb.) -> zamanında reaksiyon** zincirine dair öğrenimlerin `knowledge/` altına şema ve CI hatası olmadan kaydedilmesi için tek kural setidir.

## 1. `source_id` ve Kanonik URL Kuralı
- `source_id` **elle yazılmaz**. `scripts/knowledge_bridge.py` içindeki `canonicalize(url)` ve `source_id(canonical)` kullanılır:
  - Biçim: `src_<sha256(canonical_url)[:16]>`.
  - `canonicalize()` sondaki `/` karakterini (kök `/` hariç) siler ve query parametrelerini sıralar.
  - Yakalanan hata örneği (`PR #438`): `https://fiscaldata.treasury.gov/api-documentation/` sondaki `/` yüzünden `canonicalize()` çıktısıyla uyuşmuyor.

## 2. `learning_id` ve Kaynak Bağı Kuralı
- `learning_id` **elle hesaplanmaz**. `scripts/learning_bridge.py` içindeki `learning_id(domain, claim)` kullanılır:
  - Biçim: `learn_<sha256(json.dumps({"claim": norm_claim, "domain": norm_domain}, ensure_ascii=False, sort_keys=True, separators=(",", ":")))[:16]>`.
  - Unicode karakterler `ensure_ascii=False` ile hash'lenir (yakalanan hata örneği: `PR #438`, `e722cb7b` / `6d732547`).
- Bir öğrenimdeki tüm `source_ids` elemanları **önce** `knowledge/source_catalog.json` içinde tanımlı olmalıdır (yakalanan hata örneği: `PR #455`, `ef15d068`).

## 3. Çakışmasız Aktarım (`knowledge/promotions/`)
- `knowledge/source_catalog.json` ve `knowledge/learning_ledger.json` dosyalarını birden fazla PR'da doğrudan elle düzenlemek birleştirme çakışması ve eski dalda satır düşürme (superset) riski doğurur (`PR #438`, `#451`, `#455`; ayrıca `knowledge/finance_runtime_state.json` için `PR #443` ve `#450`).
- Yeni kaynak ve öğrenimleri önce `knowledge/promotions/<tarih>-<konu>.json` altına staged paket olarak ekleyin ve `scripts/knowledge_promote.py` ile aktarın:
  - `apply_promotions()` atomik (fail-closed), superset korumalı (mevcut hiçbir satırı silmez) ve idempotent çalışır.
  - Overlay dosyalarındaki (`finance_runtime_state.json`) `learn_fin_*` gibi geçici ID'ler merkezi ledger'a taşınırken `learning_bridge.learning_id()` ile deterministik ID'ye çevrilir.

## 4. Kayıt İçeriği ve Push Öncesi Zorunlu Yerel Kontrol
Her finans tarihi / makro reaksiyon öğrenimi şu 4 alanı ayrı ve net biçimde taşımalıdır:
1. **Erken uyarı sinyali (point-in-time):** Kriz öncesi gözlenebilen gösterge/eşik (revize edilmemiş tarihli veri).
2. **Olay / kriz olgusu:** Birincil kaynaklı tarihli olay.
3. **Etkilenen varlıklar:** Olumlu ve olumsuz etkilenen yatırım araçları (hisse, emtia, tahvil, döviz, kripto, fon vb.) ve TL/USD/reel ayrımı.
4. **Reaksiyon hipotezi:** Kural/aksiyon önerisi (olgudan ve veriden ayrı yazılır).

Her `knowledge/` değişikliğinde push öncesi şu komut yeşil olmalıdır:

```bash
python3 -m pytest -q tests/test_knowledge_integrity.py tests/test_knowledge_bridge.py tests/test_learning_bridge.py tests/test_lessons_ledger.py
```
