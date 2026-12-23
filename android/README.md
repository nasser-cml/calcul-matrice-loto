# Application Android CML (Android Studio)

Application Android de **Calcul Matrice Loto et PMU** : elle ouvre https://calcul-matrice-loto.pages.dev en plein écran.
Toute mise à jour du site arrive donc dans l'application sans nouvelle version.

## Ouvrir dans Android Studio
1. File > Open, choisir ce dossier `android`.
2. Attendre la synchronisation Gradle.
3. Run ▶ sur un téléphone branché (débogage USB) ou un émulateur.

## Ce que fait l'application
- Le site CML reste dans l'application ; WhatsApp et les autres liens s'ouvrent dans leur application.
- Photo du ticket : appareil photo ou galerie.
- Téléchargements (programme PDF, images) dans Téléchargements ou Images/CML.
- Page « Pas de connexion » avec bouton Réessayer.
- Bouton retour : page précédente.

## APK automatique
À chaque modification de ce dossier, GitHub fabrique l'APK (`.github/workflows/android.yml`) et le publie sur
https://calcul-matrice-loto.pages.dev/telecharger/CML.apk

Clé de signature : `android/signature/cml.jks.enc`, chiffrée (AES-256) avec le secret GitHub `CML_KEY_PASS`. Sans ce mot de passe, la clé est illisible. Garde-le précieusement : il faut le même pour toutes les mises à jour.
