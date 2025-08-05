#!/bin/bash

# Chemin du script Python
PYTHON_SCRIPT="main.py"

# Vérifier si Python est installé
if ! command -v python &> /dev/null
then
    echo "Python is not installed. Please install it to continue."
    exit 1
fi

# Exécute le script Python
echo "Exécution de $PYTHON_SCRIPT..."
python $PYTHON_SCRIPT

echo "Script completed."
echo "Check your txt files"