from TTS.api import TTS

# Zapneme hlasový model na tvé grafické kartě
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda")

# Necháme Gandalfa promluvit
tts.tts_to_file(
    text="Všechno, co musíme rozhodnout, je, co udělat s časem, který nám byl dán.",
    speaker_wav="gandalf.wav",
    language="cs",
    file_path="vysledek.wav"
)

print("HOTOVO! Pust si soubor vysledek.wav")