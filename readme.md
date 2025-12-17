# 🎄 Sapin de Noël ASCII animé en Python

Un script Python qui affiche un sapin de Noël animé en ASCII art dans le terminal avec :

- Étoile clignotante en haut 🌟
- Boules et guirlandes colorées 🎨
- Tronc marron réaliste 🌳
- Message animé “Bonnes fêtes !!” ✨
- Animation fluide sans scintillement

Idéal pour ajouter un peu de magie de Noël directement dans le terminal !

## 🔧 Prérequis

Python

Terminal supportant les codes ANSI pour les couleurs (Windows 10+, macOS, Linux)

🚀 Installation

Clonez le dépôt :
```bash
git clone https://github.com/liollury/christmas-tree-python.git
cd sapin-ascii
```

Exécutez le script :
```bash
python tree.py
```

## 🎨 Fonctionnalités

- Étoile clignotante : la première ligne du sapin alterne pour créer un effet de scintillement.
- Décorations aléatoires : boules colorées et guirlandes changent à chaque frame.
- Tronc marron centré sous le sapin.
- Texte animé “Bonnes fêtes !!” qui change de couleur à chaque frame.
- Animation fluide : utilise des séquences ANSI pour réduire le scintillement du terminal.

## ⚙️ Personnalisation

Vous pouvez modifier :

- La taille du sapin : changez le paramètre levels dans animate_tree().
- La vitesse de l’animation : modifiez delay (en secondes).
- Le texte : changez le contenu du texte affiché.
- Les couleurs : ajoutez ou changez les couleurs dans le dictionnaire colors.