#!/bin/bash

echo "========================================"
echo "Configuration de l'environnement Python"
echo "========================================"
echo ""

# Vérifier si Python est installé
if ! command -v python3 &> /dev/null; then
    echo "[ERREUR] Python3 n'est pas installé"
    exit 1
fi

echo "[OK] Python détecté"
echo ""

# Créer l'environnement virtuel
echo "Création de l'environnement virtuel..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "[ERREUR] Impossible de créer l'environnement virtuel"
    exit 1
fi

echo "[OK] Environnement virtuel créé"
echo ""

# Activer l'environnement virtuel
echo "Activation de l'environnement virtuel..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERREUR] Impossible d'activer l'environnement virtuel"
    exit 1
fi

echo "[OK] Environnement virtuel activé"
echo ""

# Mettre à jour pip
echo "Mise à jour de pip..."
python -m pip install --upgrade pip
echo ""

# Installer les dépendances
echo "Installation des dépendances..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERREUR] Impossible d'installer les dépendances"
    exit 1
fi

echo ""
echo "========================================"
echo "Configuration terminée avec succès!"
echo "========================================"
echo ""
echo "Pour activer l'environnement virtuel plus tard:"
echo "  source venv/bin/activate"
echo ""
echo "Pour exécuter le projet:"
echo "  python main.py"
echo ""

