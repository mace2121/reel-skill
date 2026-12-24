# Türkçe senaryo

## Uzunluk
- **Ölçülen tempo:** kanalın anlatıcısı (Gemini TTS, Charon) ≈ 2,0–2,15 kelime/sn. 30 sn'lik video = 27 sn anlatım ≈ 58–62
  kelime + 3,3 sn kapanış animasyonu. Aşağıdaki genel oranlar daha hızlı anlatıcılar içindir.
- Türkçe TTS ≈ 2.3–2.5 kelime/sn. earn 45 sn → 95–110 kelime; hex 60 sn → 130–145 kelime.
- Cümleler kısa: ortalama 8–12 kelime. Her cümle bir sahneye ya da iki yarım sahneye bölünebilmeli.

## İskelet (referanslardan)

| Bölüm | Süre | İş | Örnek kalıp |
|---|---|---|---|
| Kanca | 0–3 sn | Şaşırtıcı iddia / tezat | "Bir çiçek soğanı için bir ev verdiler." · "Cadılar Bayramı hiçbir zaman şeker için değildi." |
| Bağlam | 3–10 sn | Yer, yıl, kim | "Yıl 1637. Hollanda…" · "Bundan iki bin yıl önce Keltler…" |
| Kural / inanış | 10–18 sn | O dönem herkes ne düşünüyordu | "Herkes … sanıyordu." |
| Dönüm | 18–25 sn | "Ama", "Ve bir sabah", "Sonra her şey değişti" | "Ve bir sabah, müzayedede kimse teklif vermedi." |
| Kanıt / sonuç | 25–35 sn | Rakam, sonuç, şaşırtıcı detay | "Fiyatlar birkaç günde yüzde doksan çöktü." |
| Bugüne bağla | 35–40 sn | "Bugün hâlâ…", "Bu yüzden…" | "Bu, tarihe ilk ekonomik balon olarak geçti." |
| Kapanış | son 3–5 sn | Duygusal / felsefi tek cümle | "Balonlar hep aynı şekilde patlar. Sessizce." |
| CTA (earn) | +3 sn | Yazılı kart, anlatımda söylenmesi şart değil | "TAKİP ET · Her gün bir tarih sırrı" |

## Kurallar
- İlk cümle 8 kelimeyi geçmesin; içinde bir **tezat** ya da **rakam** olsun.
- Her 2–3 cümlede bir "açık döngü": "Ama asıl ilginç olan…", "İşte burada işler değişti."
- Rakamlar ve yıllar **yazıyla** (seslendirme doğru okusun): "bin altı yüz otuz yedi", "yüzde doksan",
  "üç yüz seksen bir milyar dolar". Başlıklarda ise rakam: "1637", "%90", "$381 MİLYAR".
- Yabancı özel isimlerin okunuşu sorunluysa senaryoda Türkçe okunuşuna yakın yaz (seslendirmeden sonra dinle):
  "Haarlem" → "Harlem". **Kürtçe kelimeler bunun dışında:** Kürtçe yazımıyla bırak ("xalo", "Xecê", "xanî"); Gemini TTS
  bunları doğru okuyor, Türkçeleştirince bozuluyor.
- Kısaltma, parantez, emoji yok. Noktalama seslendirmede duraklama yaratır; virgülü bilinçli kullan.
- Anahtar kelimeler (altyazıda renklenecek) sahne başına 0–2: rakam, duygu, dönüm kelimesi ("çöktü", "kimse").
- Anlatıcı sesi: ikinci tekil şahsa hitap kapanışta olabilir ("şunu hatırla"), gövde üçüncü şahıs.
- Bilgi doğruluğu: her iddia `brief.md`'deki bir kaynağa dayanmalı.

## Kontrol listesi
- [ ] Kelime sayısı hedef aralıkta
- [ ] Kanca ilk 3 sn'de, tezat ya da rakam içeriyor
- [ ] En az bir "Ama / Ve bir gün" dönümü
- [ ] Rakamlar seslendirme için yazıyla
- [ ] Kapanış cümlesi tek başına alıntılanabilir
