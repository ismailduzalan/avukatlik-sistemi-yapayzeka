# ⚖️ Yapay Zekâ Hakim – Anayasa Chatbot

## Proje Hakkında
Bu proje, Türk Anayasası ile ilgili soruları yanıtlayan bir yapay zekâ tabanlı chatbot uygulamasıdır. Kullanıcılar, anayasa maddeleri ve temel ilkeler hakkında merak ettikleri soruları arayüz üzerinden sorabilir ve botun verdiği yanıtları anında görebilirler. Uygulama, Streamlit ile geliştirilmiş olup, arka planda semantik arama teknolojisi kullanmaktadır.

## Özellikler
- Türk Anayasası ile ilgili sorulara hızlı ve doğru yanıtlar
- Modern ve kullanıcı dostu arayüz
- Arka plan görseli ile özelleştirilebilir tema
- Sorular ve yanıtlar için kart tasarımı
- Semantik benzerlik ile en uygun cevabın seçilmesi

## Nasıl Çalışır?
1. **Veri Yükleme:** `veri/train.json` dosyasındaki sorular ve yanıtlar yüklenir.
2. **Model Hazırlama:** Sentence Transformers kütüphanesinin "paraphrase-MiniLM-L6-v2" modeli ile soruların embedding'leri oluşturulur.
3. **Soru Sorma:** Kullanıcı, arayüzdeki metin kutusuna anayasa ile ilgili bir soru yazar.
4. **Cevap Bulma:** Girilen soru embedding'e dönüştürülür ve veri setindeki sorularla semantik benzerlik karşılaştırması yapılır. En yakın eşleşme bulunur ve ilgili yanıt ekrana getirilir.
5. **Arayüz:** Sorular ve yanıtlar, kart şeklinde ve görsel olarak zenginleştirilmiş bir şekilde gösterilir.

## Kurulum
1. **Gereksinimler:**
   - Python 3.8+
   - pip
2. **Bağımlılıkların Kurulumu:**
   ```bash
   pip install streamlit torch sentence-transformers
   ```
3. **Dosya Yapısı:**
   - `anayasa_chatbot.py`: Ana uygulama dosyası
   - `veri/train.json`: Soru-cevap veri seti
   - `arkaplan.jpg`: (Opsiyonel) Arka plan görseli

## Çalıştırma
Aşağıdaki komut ile uygulamayı başlatabilirsiniz:
```bash
streamlit run anayasa_chatbot.py
```
Uygulama tarayıcınızda otomatik olarak açılacaktır.

## Kullanım
- "Anayasaya dair bir soru sorun" alanına sorunuz yazılır.
- "Sor" butonuna tıklanır.
- Bot, en uygun cevabı ekranda gösterir.

## Veri Seti
`veri/train.json` dosyasında, Türk Anayasası'nın ilk maddeleriyle ilgili çeşitli sorular ve detaylı yanıtlar bulunmaktadır. Bot, bu veri setindeki yanıtları semantik olarak en uygun şekilde eşleştirerek sunar.

## Katkı Sağlama
Projeye katkı sağlamak için yeni soru-cevap ekleyebilir veya arayüzü geliştirebilirsiniz. Pull request gönderebilirsiniz.

## Lisans
Bu proje açık kaynaklıdır. Dilediğiniz gibi kullanabilir ve geliştirebilirsiniz.

## İletişim
Sorularınız veya önerileriniz için GitHub üzerinden iletişime geçebilirsiniz.
