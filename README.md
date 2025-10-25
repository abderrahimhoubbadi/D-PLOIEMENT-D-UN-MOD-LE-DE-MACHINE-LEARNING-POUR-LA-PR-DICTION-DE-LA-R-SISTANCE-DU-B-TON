# Prédiction de la Résistance du Béton : Un Projet de Déploiement de Bout en Bout 🚀

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)![Framework](https://img.shields.io/badge/Flask-black?style=for-the-badge&logo=flask)![ML Library](https://img.shields.io/badge/XGBoost-blueviolet?style=for-the-badge&logo=xgboost)![Container](https://img.shields.io/badge/Docker-blue?style=for-the-badge&logo=docker)![Cloud](https://img.shields.io/badge/Google_Cloud_Run-4285F4?style=for-the-badge&logo=google-cloud)

Ce projet couvre le cycle de vie complet d'un projet de Machine Learning : de l'analyse exploratoire des données à la mise en production d'une application web via une API REST conteneurisée et déployée sur le cloud.

## 🌍 Application en Ligne

L'application est déployée sur Google Cloud Run et est accessible publiquement.

**[👉 Accéder à l'application déployée 👈](https://resistancebetonatouhoubbadiserroukh-12942324067.us-central1.run.app/)**

### Aperçu de l'Interface Utilisateur


---

## 🎯 Contexte du Projet
La prédiction de la résistance à la compression du béton est cruciale pour garantir la sécurité et la durabilité des infrastructures. Ce projet vise à créer un outil fiable et accessible pour les ingénieurs, permettant d'estimer cette résistance à partir de la composition du béton, optimisant ainsi les coûts et les délais de conception.

## 📈 Démarche du Projet : de la Donnée au Déploiement
Ce projet suit une méthodologie structurée en 5 étapes clés :

1.  **Préparation des Données** :
    *   Nettoyage (gestion des doublons, valeurs manquantes et aberrantes via la méthode IQR).
    *   Analyse exploratoire et visualisation (`Pairplot`, matrice de corrélation) pour comprendre les relations entre les variables.
    *   *Feature engineering* pour créer des variables plus pertinentes (ex: `cement_to_water_ratio`).
    *   Normalisation des données avec `StandardScaler` pour préparer les données pour la modélisation.

2.  **Sélection du Modèle** :
    *   Comparaison de plusieurs modèles de régression (Régression Linéaire, Random Forest).
    *   Sélection de **XGBoost** comme modèle final en raison de ses performances supérieures (R² de 0.90) et de sa robustesse contre le surapprentissage.

3.  **Développement de l'API** :
    *   Création d'une API RESTful avec **Flask** pour exposer le modèle XGBoost entraîné.
    *   Implémentation d'un endpoint `/predict` qui reçoit les caractéristiques du béton en JSON et retourne la prédiction de résistance.

4.  **Conteneurisation avec Docker** :
    *   Création d'un `Dockerfile` pour encapsuler l'application Flask, ses dépendances et le modèle dans une image légère et portable.
    *   Assurer la reproductibilité et la simplification du déploiement sur n'importe quel environnement.

5.  **Déploiement sur le Cloud** :
    *   Publication de l'image Docker sur **Google Container Registry (GCR)**.
    *   Déploiement de l'image sur **Google Cloud Run** pour une mise à l'échelle automatique, une haute disponibilité et une exposition via une URL publique HTTPS.

---

## 🛠️ Stack Technique

-   **Analyse de Données** : `Pandas`, `NumPy`, `Matplotlib`, `Seaborn`
-   **Machine Learning** : `Scikit-learn`, `XGBoost`
-   **Backend & API** : `Python`, `Flask`
-   **Frontend** : `HTML`, `Tailwind CSS`, `JavaScript`
-   **Déploiement** : `Docker`, `Google Cloud Platform (GCP)`, `Google Cloud Run`

---

## 🚀 Démarrage en Local

Suivez ces étapes pour lancer l'application sur votre machine.

### Prérequis
-   Git
-   Python 3.10+ et pip
-   (Optionnel) Docker Desktop

### Installation et Lancement

1.  **Clonez le dépôt :**
    ```bash
    git clone https://github.com/VOTRE_NOM_UTILISATEUR/resistance-beton-ml.git
    cd resistance-beton-ml
    ```

2.  **Créez un environnement virtuel et activez-le :**
    ```bash
    python -m venv venv
    # Sur Windows:
    # venv\Scripts\activate
    # Sur macOS/Linux:
    # source venv/bin/activate
    ```

3.  **Installez les dépendances :**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Lancez l'application Flask :**
    ```bash
    python API/api.py
    ```
    L'application sera accessible à l'adresse `http://127.0.0.1:8080`.

---

## 🐳 Utilisation avec Docker

1.  **Construisez l'image Docker :**
    ```bash
    docker build -t resistance-beton-api .
    ```

2.  **Lancez le conteneur :**
    ```bash
    docker run -p 8080:8080 resistance-beton-api
    ```
    L'API est maintenant accessible sur `http://localhost:8080`.

---

## 📡 Endpoint de l'API

### `POST /predict`
Ce point d'accès prédit la résistance à la compression du béton.

-   **URL** : `/predict`
-   **Méthode** : `POST`
-   **Headers** : `Content-Type: application/json`

-   **Corps de la requête (JSON) :**
    ```json
    {
      "cement": 540.0,
      "slag": 0.0,
      "flyash": 0.0,
      "water": 162.0,
      "superplasticizer": 2.5,
      "coarseaggregate": 1040.0,
      "fineaggregate": 676.0,
      "age": 28
    }
    ```

-   **Réponse de succès (JSON) :**
    ```json
    {
      "predicted_strength": 82.6
    }
    ```

---

## 📂 Structure du Projet
```
.
├── API/
│   ├── api.py               # Code source de l'API Flask
│   └── requirements.txt     # Dépendances Python
│
├── model/
│   └── AL_model.pkl         # Fichier du modèle XGBoost entraîné
│
├── html/
│   └── index.html           # Fichier HTML du frontend
│
├── .gitignore
├── Dockerfile               # Fichier de configuration Docker
└── README.md
```

---

## ✍️ Auteurs
Ce projet a été réalisé par :
-   **HOUBBADI Abderrahim**
-   **ATOU El Yazid**
-   **SERROKH Haytam**

Sous la supervision de **Mr. Lamrani Youssef**.