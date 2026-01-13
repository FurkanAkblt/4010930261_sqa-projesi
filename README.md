# SQA Term Project - E-Commerce REST API

Bu proje, **Yazılım Kalite Güvencesi ve Testi** dersi dönem sonu projesi kapsamında geliştirilmiş bir REST API'dir.
Proje, kullanıcılar, ürünler, kategoriler, siparişler ve değerlendirmeler gibi kaynakları yöneten bir e-ticaret altyapısı sunar.

## Kullanılan Teknolojiler

- **Backend:** Python (FastAPI)
- **Veritabanı:** SQLite (SQLAlchemy ORM)
- **Test Framework:** Pytest
- **API Dokümantasyonu:** Swagger UI / OpenAPI 3.0

## Kurulum (Setup)

Projeyi yerel ortamınızda çalıştırmak için aşağıdaki adımları izleyin:

1.  **Gereksinimleri Yükleyin:**
    ```bash
    pip install -r requirements.txt
    ```

## Çalıştırma (Running)

API sunucusunu başlatmak için:

```bash
uvicorn app.main:app --reload
```

Sunucu varsayılan olarak `http://127.0.0.1:8000` adresinde çalışacaktır.

## API Dokümantasyonu

Sunucu çalışırken aşağıdaki adreslerden dokümantasyona erişebilirsiniz:

- **Swagger UI:** [http://127.0.0.1:8000/api-docs](http://127.0.0.1:8000/api-docs)
- **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

Burada tüm endpoint'leri deneyebilir ve şemaları inceleyebilirsiniz.

## Testleri Çalıştırma

Proje kapsamında **Birim (Unit)**, **Entegrasyon (Integration)** ve **Sistem (E2E)** testleri yazılmıştır.

Testleri çalıştırmak ve kod kapsama (coverage) raporunu görmek için:

```bash
pytest --cov=app tests/
```

### Test Kapsamı
- **Unit Tests (`tests/unit`):** Veri modelleri ve şemaların doğrulanması.
- **Integration Tests (`tests/integration`):** API endpoint'lerinin ve veritabanı işlemlerinin testi.
- **E2E Tests (`tests/e2e`):** Kullanıcı senaryolarının uçtan uca testi.

## CI/CD ve Badge'ler

*(GitHub Actions kurulumu yapıldığında buraya badge eklenebilir)*

---
**Öğrenci:** Ad Soyad
**No:** Öğrenci Numarası
