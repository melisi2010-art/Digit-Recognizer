# Testing Notes

## Scope

Testing covers the browser interface, canvas input validation, communication with the Flask API, image preprocessing, and prediction output.

## Checks confirmed during local integration

The project owner confirmed the following checks using the locally running frontend and Flask backend:

- The application interface loads.
- Digits can be drawn on the canvas.
- The canvas can be cleared.
- An empty canvas is rejected with a prompt to draw a digit.
- The integrated application returns predictions for handwritten examples of digits 0–9.

The backend health endpoint was also checked and returned a successful status with the model loaded.

These are manual integration checks, not automated tests. Results can vary with handwriting and drawing input.

## Additional API checks

The following cases should be tested and recorded separately before claiming full API test coverage:

- A request with no `image` field.
- Invalid base64 or malformed image data.
- A blank image sent directly to `POST /predict`.
- A request made while the backend is unavailable.
- The structure and length of the returned probability array.

## API endpoints

- `GET /health` reports the Flask server status and whether the model is loaded.
- `POST /predict` accepts a base64 image and returns `predicted_digit`, `confidence`, and `probabilities`.

See [API_CONTRACT.md](API_CONTRACT.md) for the request and response contract.

## Automated backend tests

Run the backend tests from the repository root with:

```powershell
python -m unittest discover -s tests
```

The tests cover frontend serving, model health, prediction response shape, and invalid or blank image requests.

## Reporting

Record the input, expected result, actual result, and pass/fail status for each test. Include screenshots or request/response evidence where practical. Do not mark a test as passed unless it has been executed.
