# Cep Defteri: App Store ve Google Play paketleri

Bu depo, [Cep Defteri](https://lumpyspace123.github.io/cep-defteri/) web uygulamasını telefon uygulaması olarak paketler. Uygulamanın kendisi [cep-defteri](https://github.com/lumpyspace123/cep-defteri) deposundadır. Burada yalnızca onu saran Android ve iPhone projeleri, simgeler ve mağaza metinleri durur.

## Neler var

| Klasör | İçinde ne var |
|---|---|
| `android/` | Android projesi (Google Play) |
| `ios/` | iPhone projesi (App Store) |
| `store/` | Mağaza metinleri, form cevapları, ekran görüntüleri, simge ve tanıtım görseli |
| `scripts/` | Uygulama dosyalarını kopyalayan, simgeleri ve ekran görüntülerini üreten yardımcılar |
| `.github/workflows/` | Paketleri GitHub'ın sunucularında otomatik derleyen tarif |

Telefon uygulamasında web sürümünden farklı olarak taksit ve akşam hatırlatmaları, dokunma titreşimi, yedeği paylaşma penceresi ve Android geri tuşu desteği vardır. Uygulama internete bağlanmaz; bütün dosyalar paketin içindedir.

## Otomatik derleme

`main` dalına her gönderimde GitHub Actions şunları yapar:

- **Android:** telefona kurulabilen deneme sürümü (`cep-defteri-android-deneme`, APK). Yükleme anahtarı eklendiyse Google Play paketi de üretilir (`cep-defteri-google-play`, AAB).
- **iPhone:** imzasız simülatör derlemesi. Projenin sorunsuz derlendiğini gösterir. Apple geliştirici hesabı açıldığında imzalı paketi TestFlight'a gönderecek şekilde genişletilecek.

Derlenen dosyalar, Actions sekmesinde ilgili çalışmanın altındaki "Artifacts" bölümündedir.

## Google Play yükleme anahtarı

Google Play'e gönderilen paket bir anahtarla imzalanır. Anahtar ve şifreleri yalnızca deponun **Settings → Secrets and variables → Actions** bölümünde durur, kodda hiçbir şifre yoktur:

| Gizli ayar | Ne |
|---|---|
| `ANDROID_UPLOAD_KEYSTORE_BASE64` | Anahtar dosyası (base64) |
| `ANDROID_UPLOAD_KEYSTORE_PASSWORD` | Anahtar dosyasının şifresi |
| `ANDROID_UPLOAD_KEY_ALIAS` | Anahtarın adı |
| `ANDROID_UPLOAD_KEY_PASSWORD` | Anahtarın şifresi |

Anahtar dosyasını ve şifreleri güvenli bir yerde de saklayın. Google Play'in "Play Uygulama İmzalama" özelliği açık olduğu için anahtar kaybolursa Play Console'dan yenisi istenebilir.

## Bilgisayarda çalıştırma (geliştiriciler için)

```
npm ci
npm run sync:android   # ../cep-defteri dosyalarını kopyalar ve Android projesini günceller
npm run assets         # simgeleri ve açılış ekranlarını yeniden üretir (Python + Pillow)
node scripts/make-screens.mjs   # mağaza ekran görüntüleri (yerelde http://localhost:8765 gerekir)
```
