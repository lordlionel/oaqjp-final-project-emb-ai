# oaqjp-final-project-emb-ai

Application de détection des émotions (anger, disgust, fear, joy, sadness) basée sur **Watson NLP**, avec une interface Web Flask.
Projet final Coursera : *Developing an Emotion Detection Application using Watson NLP*.

## Installation
```bash
git clone https://github.com/<votre-compte>/oaqjp-final-project-emb-ai.git
cd oaqjp-final-project-emb-ai
python3 -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Exécution
```bash
python3 server.py            # http://localhost:5000
```

## Utilisation du package
```python
from EmotionDetection.emotion_detection import emotion_detector
emotion_detector("I love this new technology")
# {'anger': ..., 'disgust': ..., 'fear': ..., 'joy': ..., 'sadness': ..., 'dominant_emotion': 'joy'}
```
Une entrée vide ou un statut 400 renvoie un dictionnaire dont toutes les valeurs sont `None` ;
le serveur répond alors `Invalid text! Please try again!`.

## Tests
```bash
python3 -m unittest tests.test_emotion_detection -v   # hors-ligne (service simulé)
python3 5a_unit_testing.py                            # appels réels (environnement Skills Network)
```

## Analyse statique
```bash
pylint server.py
```

## Correspondance avec les tâches Coursera
| Tâche | Fichiers |
|---|---|
| 1 – Dépôt GitHub | ce dépôt |
| 2 – Création de l'application | `2a_emotion_detection.py`, `2b_application_creation.txt` |
| 3 – Formatage de la sortie | `3a_output_formatting.py`, `3b_formatted_output_test.txt` |
| 4 – Packaging | `EmotionDetection/`, `4b_packaging_test.txt` |
| 5 – Tests unitaires | `5a_unit_testing.py`, `5b_unit_testing_result.txt` |
| 6 – Déploiement Flask | `6a_server.py`, `screenshots/6b_deployment_test.png` |
| 7 – Gestion des erreurs | `7a_…`, `7b_…`, `screenshots/7c_error_handling_interface.png` |
| 8 – Analyse statique | `8a_server_modified.py`, `8b_static_code_analysis.txt` |

## Configuration des identifiants IBM Watson
Le service utilisé (`sn-watson-emotion.labs.skills.network`) est fourni par le labo IBM Skills Network et **ne demande ni clé API ni identifiant** : rien de secret n'est présent dans le dépôt.
Si vous passez à un service Watson NLP privé, stockez la clé dans un fichier `.env` (déjà exclu par `.gitignore`) et lisez-la via `os.environ`, jamais en dur dans le code.

## Limitations et dépannage
- Hors du labo IBM, le service n'est pas joignable : `emotion_detector` retourne alors des `None` (erreur réseau gérée) et le serveur répond `Invalid text! Please try again!`.
- Les tests de `tests/` simulent Watson ; seul `5a_unit_testing.py` appelle le vrai service.
- `pylint EmotionDetection` signale `invalid-name` car le nom CamelCase du package est imposé par Coursera.
- Port 5000 occupé : changez `port=5000` dans `server.py`.

## Remarque
Le service Watson NLP du labo n'est accessible que depuis l'environnement IBM Skills Network. Les fichiers `*.txt` de sortie et les captures d'écran doivent être régénérés là-bas.

## Licence
MIT
