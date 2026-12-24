#!/usr/bin/env python3
"""Gemini TTS ile seslendirme üretir (Kürtçe kelimeleri doğru okuduğu için kanalın anlatım sesi).

Kullanım:
  python3 gemini_tts.py script.md -o assets/vo_a.wav
  python3 gemini_tts.py --text "Xalo bugün köye geldi." -o deneme.mp3 --voice Charon

- Anahtar: ~/.config/gemini/api_key (ya da GEMINI_API_KEY). Anahtarı asla ekrana yazdırma.
- Metne üslup / telaffuz yönergesi EKLEME: model yönergeyi de sesli okur.
- Çıktı uzantısına göre wav ya da mp3 yazar; süreyi ve kelime/sn tempoyu basar.
"""
import argparse, base64, json, os, re, subprocess, sys, time, urllib.error, urllib.request

API = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"


def api_key():
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    if not k:
        p = os.path.expanduser("~/.config/gemini/api_key")
        if os.path.exists(p):
            k = open(p).read().strip()
    if not k:
        sys.exit("Gemini anahtarı yok: ~/.config/gemini/api_key dosyasına AI Studio anahtarını yaz.")
    return k


def clean(text):
    """Markdown başlıklarını, yorumları ve boş satırları at; yalnızca okunacak metin kalsın."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines = [l.strip() for l in text.splitlines()]
    lines = [l for l in lines if l and not l.startswith("#") and not l.startswith("---")]
    return re.sub(r"[*_`]", "", " ".join(lines)).strip()


def synth(text, model, voice, key, tries=4):
    body = {
        "contents": [{"parts": [{"text": text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
        },
    }
    req = urllib.request.Request(
        API.format(model), data=json.dumps(body).encode(),
        headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    for i in range(tries):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=300))
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            if e.code in (429, 500, 503) and i < tries - 1:
                wait = 20 * (i + 1)
                print(f"{e.code}: {wait} sn bekleniyor…", file=sys.stderr)
                time.sleep(wait)
                continue
            sys.exit(f"Gemini TTS hatası {e.code}: {msg}")
    try:
        part = d["candidates"][0]["content"]["parts"][0]["inlineData"]
    except (KeyError, IndexError):
        sys.exit("Beklenmeyen yanıt (ses yok): " + json.dumps(d)[:400])
    mime = part.get("mimeType", "")
    m = re.search(r"rate=(\d+)", mime)
    return base64.b64decode(part["data"]), int(m.group(1)) if m else 24000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script", nargs="?", help="okunacak metin dosyası (script.md)")
    ap.add_argument("--text", help="dosya yerine doğrudan metin")
    ap.add_argument("-o", "--out", required=True, help="çıktı (.wav ya da .mp3)")
    ap.add_argument("--voice", default="Charon")
    ap.add_argument("--model", default="gemini-3.8-flash-tts")
    a = ap.parse_args()

    if a.text:
        text = a.text.strip()
    elif a.script:
        text = clean(open(a.script, encoding="utf-8").read())
    else:
        ap.error("metin dosyası ya da --text gerekli")
    if not text:
        sys.exit("Okunacak metin boş.")

    pcm, rate = synth(text, a.model, a.voice, api_key())
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "-"]
    if a.out.lower().endswith(".mp3"):
        cmd += ["-b:a", "192k"]
    subprocess.run(cmd + [a.out], input=pcm, check=True)

    secs = len(pcm) / 2 / rate
    words = len(text.split())
    print(f"{a.out}: {secs:.1f} sn, {words} kelime, {words / secs:.2f} kelime/sn ({a.model}, {a.voice})")


if __name__ == "__main__":
    main()
