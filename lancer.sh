#!/bin/bash
# 1. On se déplace dans le bon dossier (Crucial pour trouver les sons)
cd /home/camave/Documents/Perso/Python/IA/jarvis/

# 2. On active l'environnement virtuel proprement
source env/bin/activate

# 3. On lance le programme
echo "🚀 Démarrage de Jarvis..."
python3 jarvis.py

# 4. Si le programme plante ou s'arrête, on attend pour lire l'erreur
echo ""
echo "❌ Le programme s'est arrêté."
echo "Appuyez sur ENTRÉE pour fermer cette fenêtre..."
read
