import base64
from io import BytesIO
import unittest

from PIL import Image, ImageDraw

from backend.app import app


def image_data_url(blank=False):
    image = Image.new("RGBA", (280, 280), (0, 0, 0, 255))
    if not blank:
        ImageDraw.Draw(image).line((140, 35, 140, 245), fill=(255, 255, 255, 255), width=22)

    image_buffer = BytesIO()
    image.save(image_buffer, format="PNG")
    encoded = base64.b64encode(image_buffer.getvalue()).decode("ascii")
    return "data:image/png;base64," + encoded


class BackendTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_serves_frontend(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Handwritten Digit Recognizer", response.data)

    def test_health_reports_loaded_model(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok", "model_loaded": True})

    def test_predict_returns_digit_and_probabilities(self):
        response = self.client.post("/predict", json={"image": image_data_url()})
        result = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertIn(result["predicted_digit"], range(10))
        self.assertGreaterEqual(result["confidence"], 0)
        self.assertLessEqual(result["confidence"], 1)
        self.assertEqual(len(result["probabilities"]), 10)

    def test_predict_rejects_malformed_and_blank_requests(self):
        invalid_base64 = self.client.post("/predict", json={"image": "not-base64"})
        invalid_image = self.client.post(
            "/predict",
            json={"image": base64.b64encode(b"not an image").decode("ascii")},
        )
        blank = self.client.post("/predict", json={"image": image_data_url(blank=True)})
        non_object = self.client.post("/predict", json=[])

        self.assertEqual(invalid_base64.status_code, 400)
        self.assertEqual(invalid_image.status_code, 400)
        self.assertEqual(blank.status_code, 400)
        self.assertEqual(non_object.status_code, 400)


if __name__ == "__main__":
    unittest.main()
