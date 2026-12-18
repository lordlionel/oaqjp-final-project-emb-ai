"""Tests unitaires hors-ligne (le service Watson est simulé)."""
import json
import unittest
from unittest.mock import MagicMock, patch

from EmotionDetection import emotion_detector

CASES = {
    "I am glad this happened": "joy",
    "I am really mad about this": "anger",
    "I feel disgusted just hearing about this": "disgust",
    "I am so sad about this": "sadness",
    "I am really afraid that this will happen": "fear",
}


def fake_response(dominant):
    """Construit une fausse réponse Watson avec une émotion dominante."""
    scores = {e: 0.01 for e in ("anger", "disgust", "fear", "joy", "sadness")}
    scores[dominant] = 0.95
    mock = MagicMock()
    mock.status_code = 200
    mock.text = json.dumps({"emotionPredictions": [{"emotion": scores}]})
    return mock


class TestEmotionDetector(unittest.TestCase):
    """Vérifie l'émotion dominante et la gestion des entrées invalides."""

    def test_dominant_emotions(self):
        """Chaque phrase doit produire l'émotion dominante attendue."""
        for text, expected in CASES.items():
            with patch("EmotionDetection.emotion_detection.requests.post",
                       return_value=fake_response(expected)):
                result = emotion_detector(text)
            self.assertEqual(result["dominant_emotion"], expected)

    def test_empty_text(self):
        """Un texte vide retourne None partout."""
        result = emotion_detector("")
        self.assertIsNone(result["dominant_emotion"])
        self.assertIsNone(result["joy"])

    def test_status_400(self):
        """Un statut 400 retourne None partout."""
        mock = MagicMock(status_code=400, text="")
        with patch("EmotionDetection.emotion_detection.requests.post",
                   return_value=mock):
            result = emotion_detector("   ")
        self.assertIsNone(result["dominant_emotion"])


if __name__ == "__main__":
    unittest.main()
