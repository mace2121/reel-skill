# Ses: seslendirme (Gemini), kelime zamanları, müzik ve efektler (ElevenLabs)

## 1. Seslendirme (Gemini TTS)
Konuşma **her zaman Gemini TTS** ile üretilir: ElevenLabs Kürtçe kelimeleri ("xalo", "xecê", "xanî", "xwarin")
okuyamıyor; Gemini hem Türkçe cümle içindeki Kürtçe kelimeleri hem tam Kurmancî cümleleri doğru okuyor (kullanıcı
dinleyip onayladı, 2026-12-24). ElevenLabs / Magnific seslendirmesine yalnızca kullanıcı isterse dön.
```bash
python3 $S/gemini_tts.py script.md -o assets/vo_a.wav          # ikinci deneme: -o assets/vo_b.wav
```
- Model `gemini-3.8-flash-tts`, ses **Charon** (`--voice` ile değişir). Anahtar `~/.config/gemini/api_key`
  (AI Studio); içeriğini ekrana ya da sohbete yazdırma. Ücretsiz katmanda çalışır; 429 gelirse betik bekleyip yeniden dener.
- Metin = `script.md`'nin tamamı, tek parça; betik markdown başlıklarını atar. **Metne üslup ya da telaffuz yönergesi
  ekleme: model yönergeyi de sesli okur** (`systemInstruction` bu modelde 400 döner).
- Kürtçe kelimeleri **Kürtçe yazımıyla** bırak (x, ê, î, û, ş, ç); Türkçe okunuşa çevirme.
- Her üretim farklı çıkar; iki deneme al, süresi hedefe yakın olanı kullan (kullanıcı dinleyip seçebilir).
- Ölçülen tempo ≈ **2,0–2,15 kelime/sn** (58 kelime = 27–29 sn). Hedef süreye oturtmak için hızlandır (perde değişmez),
  en fazla ~%15:
  ```bash
  ffmpeg -i assets/vo_a.wav -af "atempo=1.06,loudnorm=I=-19:TP=-3:LRA=11" -ar 44100 -b:a 192k assets/vo.mp3
  ```
  Daha fazlası gerekiyorsa senaryoyu kısalt. Seslendirmeyi −19 LUFS'ta bırak; tepe payı efektlere kalsın.
- Sesi dinleyemezsin: dökümü metinle karşılaştır (aşağıda) ve telaffuz / ton kontrolünü kullanıcıya bırak.

## 2. Kelime zamanları
```bash
python3 $S/words.py assets/vo.mp3 -o assets/words.json --prompt "özel isimler, terimler, Kürtçe kelimeler"
```
Yerel ve ücretsiz. Whisper Kürtçe kelimeleri farklı yazabilir ("Xecê" → "Hece"); bu okuma hatası değildir. Çıktıdaki döküm senaryoyla aynı mı bak (yanlış okunan kelime burada görünür). Whisper rakamları
rakamla yazar ("28 Kasım 2015"): altyazıda da öyle görünsün istiyorsan shotlist'teki `narration`'ı rakama çevir.
`timeline.py` dökümü senaryoyla kendisi hizalar.

## 3. Müzik (ElevenLabs)
Müzik ve efektler ElevenLabs modelleriyle üretilir, seslendirme değil. Magnific `audio_music_generate` (`elevenlabs-music-generation-v2`, `instrumental: true`, video süresi + 5 sn; 35 sn ≈
700 kredi). earn: "dark cinematic documentary underscore, tense pulsing low synth and somber low strings, ~95 BPM,
restrained, no vocals". Düzey shotlist'te `music.db` (−19). Kapanış klibinin altında da bu müzik devam eder.

## 4. Efektler (ElevenLabs)
Magnific `audio_sfx_generate`, her biri 1 sn (5 kredi): `whoosh` (fast cinematic whoosh), `hit` (deep impact boom),
`pop` (short snappy pop), `type` (quick text ticks). mp3 gelir; `ffmpeg -i x.mp3 x.wav` ile çevir. Bir kez üretip
`projeler/_ortak/sfx/` altında sakla.

## 5. Düzeyler
- Geçiş (whoosh) sesi: `look.transition_db: -16` (kullanıcı varsayılan −10'u yüksek buldu).
- AE çıktısında toplam tepe 0 dB'ye vurur: `ae_build.sh --render` sonunda `loudnorm=I=-14:TP=-1.0` uygular.
