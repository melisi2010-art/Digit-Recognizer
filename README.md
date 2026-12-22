# Handwritten Digit Recognizer

A machine learning-powered web application that recognises handwritten digits (0–9) using a convolutional neural network (CNN) trained on the MNIST dataset.

![Handwritten Digit Recognizer example](example.png)

## Technologies

- **Machine learning:** Python, TensorFlow / Keras, NumPy, Pillow
- **Backend:** Flask
- **Frontend:** HTML, CSS, JavaScript
- **Hosting:** Vercel (Python runtime)

## Project structure

```text
handwritten-digit-recognizer/
├── app.py                         # Vercel Flask entry point
├── vercel.json                    # Vercel function configuration
├── requirements.txt               # Vercel deployment dependencies
├── .python-version                # Python runtime version
├── backend/
│   ├── __init__.py
│   ├── app.py                     # Flask app, preprocessing and prediction API
│   ├── preprocessing.py           # Image preprocessing for the prediction API
│   └── requirements.txt           # Local backend dependencies
├── docs/
│   ├── API_CONTRACT.md
│   └── TESTING.md
├── frontend/
│   ├── index.html                 # HTML, CSS and JavaScript
│   ├── script.js                  # Placeholder
│   └── style.css                  # Placeholder
├── model/
│   └── handwritten_digit_model.keras
├── tests/
│   └── TEST_REPORT.md
├── training/
│   └── train.py                   # Placeholder
├── example.png
└── README.md
```

**Implementation notes:**
- The frontend's HTML, CSS, and JavaScript are contained in `frontend/index.html`. The separate `script.js` and `style.css` files are placeholders.
- The drawing page sends PNG data to the Flask API; image preprocessing and model inference run in the backend.
- The model was trained in Google Colab and exported to `model/handwritten_digit_model.keras`. The `training/train.py` file is a placeholder.
- `tests/TEST_REPORT.md` contains the manual testing report; it is not an automated test suite.
- The root `app.py` exposes the existing Flask application to Vercel. The application serves the frontend and API from the same origin.

## Model training and performance

The CNN was trained using the MNIST handwritten digit dataset in Google Colab.

- Training samples: 60,000
- Test samples: 10,000
- Training epochs: 5
- Test accuracy: **99.04%**
- Test loss: **0.0252**

These results are measured on the MNIST test dataset. Accuracy on arbitrary user drawings may differ because handwriting and drawing styles vary.

## Run locally

The frontend and API are served by Flask from the same origin.

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   **Windows PowerShell:**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**
   ```bash
   source .venv/bin/activate
   ```

2. Install the local backend dependencies:

   ```bash
   pip install -r backend/requirements.txt
   ```

3. Start Flask from the repository root:

   ```bash
   python backend/app.py
   ```

4. Open **http://127.0.0.1:5000**. The drawing page and API are served by the same Flask application.

5. Check model status at **http://127.0.0.1:5000/health**. A successful response contains `"status": "ok"` and `"model_loaded": true`.

## Deploy to Vercel

The repository includes the Vercel entry point and configuration. To deploy:

1. Sign in at [Vercel](https://vercel.com/).
2. Select **Add New → Project** and import this GitHub repository.
3. Keep the project root directory set to the repository root.
4. Let Vercel detect the Flask/Python application. Do not add a custom build command or output directory.
5. Deploy.

The project pins Python 3.12 in `.python-version`, matching the version used during local TensorFlow testing.

The root `requirements.txt` uses `tensorflow-cpu==2.21.0` for the Linux hosting environment. This is intentional: the application performs CPU inference, so it does not need GPU-enabled TensorFlow. The local `backend/requirements.txt` continues to use `tensorflow==2.21.0`, the package used during development.

After deployment, verify:
- The deployment's root URL displays the drawing interface.
- `/health` returns a successful response with `model_loaded: true`.
- Drawing and submitting a digit returns a prediction from the model.

**Deployment note:** TensorFlow is a large dependency. Vercel's standard Python Function bundle limit is 500 MB; its Large Functions beta supports larger bundles up to 5 GB on eligible projects. If the build reports a bundle-size error, check the project's Large Functions eligibility/settings before changing the application architecture. A successful public deployment is not confirmed until the checks above pass.

## Prediction API

- `GET /` — serves the web interface.
- `GET /health` — checks API and model status.
- `POST /predict` — accepts a base64-encoded image and returns the predicted digit, confidence, and class probabilities.

See [docs/API_CONTRACT.md](docs/API_CONTRACT.md) for request and response examples.

## Limitations

- The model is evaluated on MNIST; performance may vary on handwriting that differs from the dataset.
- The application is intended as a demonstration and is not a production-grade handwriting recognition service.
