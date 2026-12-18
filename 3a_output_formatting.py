"""Tâche 3 : formatage de la sortie et émotion dominante."""
import json

import requests


def emotion_detector(text_to_analyze):
    """Retourne les 5 scores et l'émotion dominante dans un dictionnaire."""
    url = ("https://sn-watson-emotion.labs.skills.network/v1/"
           "watson.runtime.nlp.v1/NlpService/EmotionPredict")
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, json=payload, headers=headers, timeout=15)

    formatted = json.loads(response.text)
    emotions = formatted["emotionPredictions"][0]["emotion"]
    result = {name: emotions[name]
              for name in ("anger", "disgust", "fear", "joy", "sadness")}
    result["dominant_emotion"] = max(result, key=result.get)
    return result
