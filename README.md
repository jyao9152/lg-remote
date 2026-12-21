# LG Remote (Python, Kivy)

## Créer l'APK (Linux ou WSL sous Windows)
Installer les dépendances système de Buildozer (voir sa documentation), puis :

    pip install buildozer cython
    buildozer android debug

L'APK est créé dans le dossier bin/. Le premier lancement télécharge le SDK et le NDK.

## Utiliser
Installer l'APK, vérifier « Émetteur IR prêt », viser la TV, tester Vol + et Muet en premier.

## Limites
Émetteur IR physique obligatoire. Réception par la TV non vérifiable. Codes non testés sur un téléviseur.
Sur un ordinateur, l'interface s'ouvre (pip install kivy ; python main.py) avec les touches désactivées.
