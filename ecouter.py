import speech_recognition as sr
import io
from faster_whisper import WhisperModel

r = sr.Recognizer()

MODELE_WHISPER_TAILLE = "small"

whisper = WhisperModel(MODELE_WHISPER_TAILLE, device="cpu", compute_type="int8")

def ecouter_whisper(timeout=5):
    """Ecoute le micro et transcrit via Whisper Local"""
    with sr.Microphone() as source:
        try:
            # Capture de l'audio via SpeechRecognition
            audio_data = r.listen(source, phrase_time_limit=timeout)
            
            # Transformation de l'audio en fichier virtuel pour Whisper
            # Whisper veut un fichier ou des bytes, pas l'objet AudioData
            wav_bytes = audio_data.get_wav_data()
            wav_stream = io.BytesIO(wav_bytes)
            
            # Transcription locale
            # beam_size=1 pour la vitesse (5 pour la précision max)
            segments, info = whisper.transcribe(wav_stream, beam_size=1, language="fr")
            
            # Whisper renvoie des segments, on les colle ensemble
            texte_complet = ""
            for segment in segments:
                texte_complet += segment.text
            
            if texte_complet.strip():
                print(f"👂 Whisper a entendu : {texte_complet}")
                return texte_complet.lower()
            else:
                return None
                
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            # Souvent si c'est juste du silence, Whisper ne renvoie rien, c'est normal
            # print(f"Info Whisper: {e}") 
            return None

def ecouter_google(timeout=5):
    # Utiliser le microphone par défaut
    with sr.Microphone() as source:
        try:
            audio = r.listen(source, phrase_time_limit=timeout)
            print("⏳ Analyse...")
            texte = r.recognize_google(audio, language="fr-FR")
            print(f"✅ Entendu : {texte}")
            return texte.lower() # On met tout en minuscule pour faciliter les comparaisons
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            print(f"❌ Erreur Google : {e}")
            return None
        except Exception as e:
            return None