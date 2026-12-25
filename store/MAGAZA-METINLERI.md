# Cep Defteri: mağaza metinleri ve form cevapları

Bu dosyadaki metinleri mağaza panellerine olduğu gibi kopyalayabilirsiniz. Karakter sınırları kontrol edildi.

**Herkese açık bağlantılar** (iki mağaza da bunları istiyor):

| Ne | Adres |
|---|---|
| Gizlilik politikası | https://lumpyspace123.github.io/cep-defteri/gizlilik.html |
| Web sitesi | https://lumpyspace123.github.io/cep-defteri/ |
| Destek / iletişim | https://github.com/lumpyspace123/cep-defteri/issues |

**Görseller** bu klasörde:

| Dosya | Nerede kullanılır |
|---|---|
| `google-play-simge-512.png` | Google Play, uygulama simgesi |
| `google-play-tanitim-1024x500.png` | Google Play, tanıtım görseli |
| `ekran-goruntuleri/google-play-telefon/` | Google Play, telefon ekran görüntüleri (6 adet, 1080×1920) |
| `app-store-simge-1024.png` | App Store (simge zaten uygulamanın içinde; ayrıca istenirse) |
| `ekran-goruntuleri/app-store-6.9-inc/` | App Store, iPhone 6,9 inç ekran görüntüleri (6 adet, 1290×2796) |

---

## Ortak açıklama metni

Google Play'de "Tam açıklama", App Store'da "Açıklama" alanına:

```
Cep Defteri, paranın nereye gittiğini görmen için sade bir defter. Hesap açmazsın, giriş yapmazsın; yazdığın her şey yalnızca telefonunda kalır.

HARCAMALAR
• Harcamanı iki dokunuşla yaz: tutar, kategori, bitti.
• Bugün ve bu ay ne kadar harcadığını ilk ekranda gör.
• Aylık bütçe koy; kalan parayı ve günde ne kadar harcayabileceğini Cep Defteri hesaplasın.
• Harcamalarının kategorilere ve günlere göre dağılımını gör.

TAKSİTLER
• Kredi kartı taksitlerini bir kez gir: hangi ay ne kadar ödeyeceğini ve taksitlerin ne zaman biteceğini gör.
• Önümüzdeki aylarda en yoğun ayı önceden fark et.
• İstersen ödeme gününden bir gün önce hatırlatma al.

ENFLASYONUM
• Kendi aldığın şeylerin fiyatlarını yaz; senin sepetinin ne kadar pahalandığını resmi enflasyonla (TÜİK TÜFE) karşılaştır.

ERİDİ Mİ?
• Geçmişteki bir paranın ya da maaşın bugünkü karşılığını resmi TÜFE verisiyle hesapla, alım gücünün ne kadar eridiğini gör.

HATIRLATMALAR
• Taksit gününden bir gün önce ve istersen her akşam harcamalarını yazmak için hatırlatma.

GİZLİLİK
• Hesap yok, reklam yok, izleme yok.
• Bilgilerin hiçbir sunucuya gönderilmez; uygulama internete bağlanmaz.
• İstediğin zaman yedek dosyası alıp başka bir telefona taşıyabilirsin.

Cep Defteri bir hesap makinesi ve not defteridir. Yatırım, kredi ya da hukuki tavsiye vermez, bankana bağlanmaz. Sonuçlar yalnızca senin girdiğin rakamlara ve resmi TÜFE verisine dayanır.
```

---

## Google Play Console

### Mağaza girişi

| Alan | Yazılacak |
|---|---|
| Uygulama adı (30) | `Cep Defteri: Harcama ve Taksit` |
| Kısa açıklama (80) | `Günlük harcama, taksit ve kişisel enflasyon defteri. Hesap yok, veri telefonda.` |
| Tam açıklama | Yukarıdaki ortak metin |
| Uygulama türü / kategori | Uygulama, **Finans** |
| E-posta | Herkese açık görünür; bunun için ayrı bir e-posta adresi kullanmanız iyi olur |
| Web sitesi | https://lumpyspace123.github.io/cep-defteri/ |

### Uygulama içeriği formları

| Form | Cevap |
|---|---|
| Gizlilik politikası | https://lumpyspace123.github.io/cep-defteri/gizlilik.html |
| Uygulama erişimi | Tüm işlevler özel erişim olmadan kullanılabilir (giriş yok) |
| Reklamlar | Hayır, uygulamada reklam yok |
| İçerik derecelendirmesi | Kategori: "Diğer tüm uygulama türleri". Şiddet, cinsellik, küfür, uyuşturucu, kumar, kullanıcılar arası iletişim, konum paylaşımı, dijital satın alma sorularının hepsi **Hayır** |
| Hedef kitle | **18 yaş ve üzeri** (finans konulu, çocuklara yönelik değil) |
| Veri güvenliği | "Uygulamanız kullanıcı verisi topluyor veya paylaşıyor mu?" → **Hayır**. Bilgiler yalnızca telefonda işlenir, hiçbir yere gönderilmez |
| Finansal özellikler | Yalnızca kişisel bütçe / harcama takibine karşılık gelen seçeneği işaretleyin. Banka, kredi, ödeme, yatırım, kripto seçeneklerinin hiçbirini işaretlemeyin. Uygulama bunların hiçbirini yapmıyor |
| Sağlık uygulaması | Hayır |
| Devlet uygulaması | Hayır |
| Haber uygulaması | Hayır |

### Kapalı test (yeni kişisel hesaplarda zorunlu)

- En az **12 kişi**, **14 gün boyunca kesintisiz** teste katılmış olmalı. Biri ayrılırsa süre uzayabilir, bu yüzden 15-20 kişi davet edin.
- Test edecek kişilerin Android telefonu ve Gmail adresi olmalı.
- 14 gün dolunca Play Console'dan "Üretim erişimi" başvurusu yapılır. Başvuruda testten ne öğrendiğinizi soran kısa sorular çıkar.

---

## App Store Connect

| Alan | Yazılacak |
|---|---|
| Ad (30) | `Cep Defteri` |
| Alt başlık (30) | `Harcama, taksit ve enflasyon` |
| Tanıtım metni (170) | `Harcamanı iki dokunuşla yaz, taksitlerini bir bakışta gör, kendi enflasyonunu hesapla. Hesap yok, reklam yok; her şey telefonunda kalır.` |
| Açıklama | Yukarıdaki ortak metin |
| Anahtar kelimeler (100) | `bütçe,harcama,gider,masraf,taksit,kredi kartı,enflasyon,tüfe,birikim,cüzdan,para takibi` |
| Destek URL'si | https://github.com/lumpyspace123/cep-defteri/issues |
| Pazarlama URL'si | https://lumpyspace123.github.io/cep-defteri/ |
| Gizlilik politikası URL'si | https://lumpyspace123.github.io/cep-defteri/gizlilik.html |
| Birincil kategori | **Finans** |
| İkincil kategori | Verimlilik |
| Telif hakkı | `2026 Adınız Soyadınız` |
| Yaş derecelendirmesi | Bütün sorulara "Yok / Hayır" → **4+** |
| Uygulama gizliliği | **"Veri toplanmıyor"** (Data Not Collected) |
| Şifreleme (export compliance) | Uygulama içinde "standart dışı şifreleme yok" olarak işaretlendi; ayrıca bir şey sorulmaz |
| Üçüncü taraf içerik | Hayır |
| Fiyat | Ücretsiz |

### İnceleme ekibine not (App Review Information → Notes)

Apple incelemecileri genelde İngilizce okur; bu metni olduğu gibi yapıştırın:

```
Cep Defteri is a personal budgeting notebook for users in Turkey. No login or account is needed, and all data stays on the device; the app makes no network requests.

Native features:
- Local notifications: a reminder one day before an instalment payment and an optional daily evening reminder. To try them: open the menu (top right) > Hatırlatmalar, turn on a switch, then add an instalment on the "Taksitler" tab and fill in "Ayın kaçında ödüyorsun?" (payment day).
- Haptic feedback when adding or deleting entries.
- The iOS share sheet for saving or sending a backup file (menu > "Yedeği kaydet ya da paylaş").

Official consumer price index data (TÜİK, via the Central Bank of Turkey's EVDS) is bundled with the app and used only for local calculations. The app does not give financial, investment or legal advice.
```
