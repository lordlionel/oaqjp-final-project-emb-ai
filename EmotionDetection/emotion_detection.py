"""Détection des émotions d'un texte avec le service Watson NLP Emotion Predict."""
import json

import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/"
    "watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def _empty_result():
    """Retourne un résultat vide (entrée invalide ou erreur du service)."""
    result = {emotion: None for emotion in EMOTIONS}
    result["dominant_emotion"] = None
    return result


def emotion_detector(text_to_analyze):
    """Analyse un texte et retourne les scores des 5 émotions et l'émotion dominante.

    Si le texte est vide ou si le service répond par une erreur (statut 400),
    toutes les valeurs du dictionnaire valent None.
    """
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return _empty_result()

    payload = {"raw_document": {"text": text_to_analyze}}
    try:
        response = requests.post(URL, json=payload, headers=HEADERS, timeout=15)
    except requests.exceptions.RequestException:
        return _empty_result()

    if response.status_code != 200:
        return _empty_result()

    formatted = json.loads(response.text)
    scores = formatted["emotionPredictions"][0]["emotion"]
    result = {emotion: scores[emotion] for emotion in EMOTIONS}
    result["dominant_emotion"] = max(EMOTIONS, key=lambda name: result[name])
    return result
