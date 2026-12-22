# Testing Report — Handwritten Digit Recognizer

## Objective

To verify the browser interface, drawing interactions, backend availability, and end-to-end handwritten digit prediction.

## Test results

The following results reflect manual checks reported by the project owner during local integration. They are not results from an automated test suite.

| ID | Test | Expected result | Result |
|---|---|---|---|
| TC-01 | Open the frontend | Application interface loads | PASS — confirmed locally |
| TC-02 | Draw on the canvas | White strokes appear on the black canvas | PASS — confirmed locally |
| TC-03 | Clear the canvas | Drawing is removed | PASS — confirmed locally |
| TC-04 | Recognize an empty canvas | User is prompted to draw a digit | PASS — confirmed locally |
| TC-05 | Check backend health | API reports status OK and model loaded | PASS — confirmed locally |
| TC-06 | Predict digits 0–9 | Model returns predictions for the drawn digits | PASS — confirmed locally |

## Checks requiring separate verification

The following cases are not claimed as passed in this report. They should be executed and their actual responses recorded if time permits.

| ID | Test | Expected result | Result |
|---|---|---|---|
| TC-07 | Send a request without an `image` field | HTTP 400 response | NOT VERIFIED |
| TC-08 | Send malformed base64 or invalid image data | HTTP 400 response | NOT VERIFIED |
| TC-09 | Send a blank image directly to the API | HTTP 400 response | NOT VERIFIED |
| TC-10 | Stop the backend and attempt a prediction | Frontend displays a useful connection error | NOT VERIFIED |
| TC-11 | Inspect prediction response | Includes a digit, confidence, and ten class probabilities | NOT VERIFIED |

## Preprocessing pipeline

Code inspection of `backend/app.py` shows that the API:

1. Decodes the submitted base64 image.
2. Composites transparent pixels onto a black background.
3. Converts the image to grayscale.
4. Inverts images when they appear to have a light background.
5. Thresholds faint background noise and crops the digit.
6. Resizes the digit to fit within 20 × 20 pixels.
7. Centers it on a 28 × 28 black canvas.
8. Normalizes pixel values to the range [0, 1] and reshapes the input for the CNN.

This section describes the implemented code; it is not a claim that every preprocessing edge case has been independently tested.

## Model evaluation

The CNN achieved 99.04% test accuracy and 0.0252 test loss on the MNIST test dataset after five training epochs. These are model evaluation results from the training workflow, not measurements from the manual UI test cases above.

## Conclusion

The project owner confirmed that the local frontend and Flask backend work together and that handwritten examples of all ten digits were successfully predicted during manual testing. Additional direct API error-case tests remain to be verified.