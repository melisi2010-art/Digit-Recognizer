# Backend API contract

The frontend communicates with the Flask API running at `http://127.0.0.1:5000`.

## Health check

`GET /health`

Successful response:

```json
{
  "status": "ok",
  "model_loaded": true
}
```

## Digit prediction

`POST /predict`

Content-Type: `application/json`

Request body:

```json
{
  "image": "data:image/png;base64,iVBORw0KGgo..."
}
```

The `image` value should be the data URL returned by `canvas.toDataURL("image/png")`. The API also accepts a raw base64-encoded PNG string.

Successful response:

```json
{
  "predicted_digit": 7,
  "confidence": 0.98,
  "probabilities": [0.001, 0.002, 0.003, 0.001, 0.001, 0.002, 0.001, 0.98, 0.005, 0.004]
}
```

- `predicted_digit`: integer from 0 to 9 with the highest probability.
- `confidence`: probability of the predicted digit, from 0 to 1.
- `probabilities`: ten probabilities in digit order (0 through 9).

The example values above are illustrative, not a guaranteed prediction.

## Errors

- `400 Bad Request`: missing image, invalid base64/image data, or a blank canvas.
- `500 Internal Server Error`: unexpected prediction failure. Check the Flask server logs.

## Image preprocessing

The backend composites transparent canvas images onto black, converts to grayscale, thresholds faint background noise, crops the digit, scales it to fit within 20 × 20 pixels, centers it on a 28 × 28 black image, and normalizes pixel values to [0, 1]. The resulting tensor has shape `(1, 28, 28, 1)`, matching the CNN input shape.
