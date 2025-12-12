import speech_recognition as sr

from audio import parler_coqui, parler_google
from audio_rapide import parler_coqui_vits, parler_coqui_vits_couper
from ecouter import ecouter_whisper, ecouter_google
from cerveau import cerveau
import pygame

pygame.mixer.init() 

r = sr.Recognizer()

MOT_REVEIL = "ok garmin"       # Dites ce mot pour l'activer
MOT_SOMMEIL = "dormir"       # Dites ce mot pour le remettre en veille
MODELE = 'llama3.2'

audio = parler_coqui_vits_couper

def main():
    print("🎤 Calibrage du micro en cours... SILENCE SVP (2 sec)")
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=2)
    print("👌 Calibrage terminé. Prêt !")

    historique = [
    {'role': 'system', 'content': ("Tu es Jarvis. Tu es un assistant vocal concis et efficace. "
            "Réponds toujours en une seule phrase courte. "
            "Ne fais jamais de longues explications.")}]
    est_actif = False

    audio("Système initialisé. Je suis en veille.")

    while True:
        temps_ecoute = 8 if est_actif else 3

        if est_actif:
            print("\n🟢 (ACTIF) Je vous écoute...")
        else:
            print("\n💤 (VEILLE) J'attends le mot magique...")

        text = ecouter_whisper(timeout=temps_ecoute)

        if text:
            texte_clean = text.replace(".", "").replace(",", "").strip()

            # --- INTERRUPTION ---
            # Si on détecte le mot de réveil ou "Stop", on COUPE LE SON
            if MOT_REVEIL in texte_clean or "stop" in texte_clean:
                if pygame.mixer.music.get_busy():
                    print("🛑 Interruption audio !")
                    pygame.mixer.music.stop() # <-- C'EST ICI QUE ÇA COUPE LA PAROLE

            if not est_actif:
                if MOT_REVEIL in texte_clean:
                    est_actif = True
                    print("⏰ REVEIL !")
                    audio("Oui ?")
                    # On continue la boucle pour écouter la commande tout de suite après
                    continue
            else:
                if MOT_SOMMEIL in texte_clean:
                    est_actif = False
                    audio("bonne nuit baby girl")
                    historique = [historique[0]]
                    continue

                historique.append({'role': 'user', 'content': text})

                try:
                    reponse = cerveau(historique, MODELE)
                    historique.append({'role': 'assistant', 'content': reponse['message']['content']})
                    print(reponse['message']['content'])
                    audio(reponse['message']['content'])
                except Exception as e:
                    print(e)
                    audio("J'ai eu un problème avec mon cerveau local.")

                if len(historique) > 20:
                    # On garde le système (index 0) + les 10 derniers
                    historique = [historique[0]] + historique[-10:]

# Lancer la fonction
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Arrêt du programme.")