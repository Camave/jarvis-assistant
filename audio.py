import pygame
import io
import time
from TTS.api import TTS
import soundfile as sf
from gtts import gTTS


pygame.mixer.init()

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda")


def parler_coqui(texte):
    if not texte: return
    
    print(f"🔊 Génération XTTS (RAM)...")
    try:
        # 1. Générer l'audio brut (Liste de floats) au lieu d'un fichier
        # On utilise votre fichier 'propre.wav' converti tout à l'heure
        wav_data = tts.tts(text=texte, speaker_wav="titou.wav", language="fr")

        # 2. Créer un fichier virtuel en mémoire
        memoire_wav = io.BytesIO()

        # 3. Écrire les données brutes au format WAV dans la mémoire
        # 24000 est la fréquence standard de XTTS v2.
        sf.write(memoire_wav, wav_data, 24000, format='WAV')

        # 4. Rembobiner le fichier virtuel au début pour la lecture
        memoire_wav.seek(0)

        # 5. Lecture avec Pygame (comme avant)
        pygame.mixer.music.load(memoire_wav)
        pygame.mixer.music.play()

        # 6. Attendre la fin
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

    except Exception as e:
        print(f"❌ Erreur Audio RAM : {e}")

def parler_google(texte):
    if not texte: return
    try:
        fichier_en_memoire = io.BytesIO()
        tts = gTTS(text=texte, lang='fr')
        tts.write_to_fp(fichier_en_memoire)
        fichier_en_memoire.seek(0)
        pygame.mixer.music.load(fichier_en_memoire)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
    except Exception as e:
        print(f"Erreur Audio: {e}")


