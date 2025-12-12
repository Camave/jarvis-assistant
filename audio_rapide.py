from TTS.api import TTS
import pygame
import io
import time
import soundfile as sf

# --- CONFIGURATION ---
MOT_REVEIL = "jarvis"
MODELE_OLLAMA = 'llama3'

# --- INITIALISATION ---
pygame.mixer.init() 

print("⏳ Chargement du modèle VITS Français (Plus léger)...")
# CHANGEMENT ICI : On utilise un modèle dédié au français, pas le multilingue XTTS
# Ce modèle a une voix "intégrée" (celle d'un locuteur français du dataset CSS10)
tts = TTS("tts_models/fr/css10/vits").to("cuda") 
print("✅ Modèle chargé !")

def parler_coqui_vits(texte):
    if not texte: return
    
    # Sécurité mixer
    if not pygame.mixer.get_init():
        pygame.mixer.init()

    try:
        # CHANGEMENT ICI : Plus besoin de "speaker_wav" ni de "language"
        # Le modèle ne sait parler qu'une seule langue et avec une seule voix
        wav_data = tts.tts(text=texte)
        
        memoire_wav = io.BytesIO()
        # Attention : VITS CSS10 est souvent en 22050 Hz
        sf.write(memoire_wav, wav_data, 22050, format='WAV')
        memoire_wav.seek(0)

        pygame.mixer.music.load(memoire_wav)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

    except Exception as e:
        print(f"❌ Erreur Audio : {e}")

def parler_coqui_vits_couper(texte):
    if not texte: return
    
    # Sécurité mixer
    if not pygame.mixer.get_init():
        pygame.mixer.init()

    try:
        # CHANGEMENT ICI : Plus besoin de "speaker_wav" ni de "language"
        # Le modèle ne sait parler qu'une seule langue et avec une seule voix
        wav_data = tts.tts(text=texte)
        
        memoire_wav = io.BytesIO()
        # Attention : VITS CSS10 est souvent en 22050 Hz
        sf.write(memoire_wav, wav_data, 22050, format='WAV')
        memoire_wav.seek(0)

        pygame.mixer.music.load(memoire_wav)
        pygame.mixer.music.play()

    except Exception as e:
        print(f"❌ Erreur Audio : {e}")