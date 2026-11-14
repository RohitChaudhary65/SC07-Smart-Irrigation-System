# STEP 6 - TESTING AND VALIDATION REPORT

## 1. Project Information

- **Project Name:** SC07 - Smart Irrigation System
- **Testing Stage:** Step 6 - Testing and Validation
- **GitHub Branch:** `step-6-testing`

- **Base Commit (Step 5):** `b0f9689`

- **Python Version:** 3.14.3
- **Application:** Streamlit Dashboard

## 2. Objective

The objective of Step 6 is to test and validate the Smart Irrigation System. Testing checks whether the application accepts valid inputs, rejects invalid inputs, generates predictions correctly, and displays consistent results.

The application uses a saved Artificial Neural Network (ANN) model and a baseline rule-based method.

## 3. Application Run Command

```powershell
python -m streamlit run app.py
```

## 4. Automated Unit Testing

Command executed:

```powershell
python -m unittest -v test_product_predict
```

**Result:** PASS

- Total tests: 5
- Passed: 5
- Failed: 0

Tests covered:
1. Normal input.
2. Boundary values.
3. Out-of-range values.
4. Missing and non-numeric values.
5. NaN and infinity values.

## 5. Manual Testing Results

| Test ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Valid prediction | ANN and baseline both predicted class 1 | PASS |
| T02 | Boundary values | Accept valid boundary values without crashing | Prediction generated; ANN class 0 and baseline class 1 | PASS |
| T03 | Non-numeric temperature (`abc`) | Show validation error | Valid number error displayed | PASS |
| T04 | Missing soil pH | Show required-field error | Required-field error displayed | PASS |
| T05 | Soil moisture 101 | Reject out-of-range value | Range validation error displayed | PASS |
| T06 | NaN and infinity | Reject non-finite values | Validation errors displayed | PASS |
| T07 | Missing model files | Show safe error | Not tested | NOT RUN |
| T08 | Recovery after restoring model | Application works again | Not tested | NOT RUN |
| T09 | Saved prediction vs dashboard prediction | Same inputs and outputs should match | All five inputs and prediction outputs matched | PASS |

**Important observation:** In T02, both methods accepted the boundary input, but their predictions differed. This is a difference between model outputs, not an application crash or input-validation failure.

## 6. Input Validation

The application was tested with the following invalid inputs:

- Non-numeric temperature.
- Missing soil pH.
- Soil moisture above 100%.
- NaN temperature.
- Infinite temperature.

The application displayed appropriate validation messages and did not crash.

## 7. Same-Input Prediction Comparison

The saved prediction and dashboard were tested using the same input values:

| Input | Value |
|---|---:|
| Soil Moisture | 73.89 |
| Temperature | 2.46 |
| Humidity | 30.33 |
| Rainfall | 35.85 |
| Soil pH | 5.92 |

**Comparison Results:**

- ANN Prediction: 0
- ANN Label: Irrigation not required
- Baseline Prediction: 0
- Baseline Label: Irrigation not required
- Methods Agree: True

Command executed:

```powershell
python -m src.compare_step6_predictions
```

Output:

```text
PASS: All five inputs and prediction outputs match.
ANN class: 0
ANN label: Irrigation not required (model class 0)
Baseline class: 0
Methods agree: True
```

**Result:** PASS

## 8. Evidence and Supporting Files

### Screenshots

Location: `docs/evidence/step6/`

1. `01-normal-input-result.png`
2. `02-boundary-input-result.png`
3. `03-nonnumeric-input-error.png`
4. `04-missing-input-error.png`
5. `05-out-of-range-input-error.png`
6. `06-nan-input-error.png`
7. `07-infinity-input-error.png`

### Prediction Reports

- `data/reports/step5_reference_prediction.csv`
- `data/reports/step6_ui_prediction.csv`

### Testing Utility

- `src/compare_step6_predictions.py`

## 9. Issues and Observations

1. Invalid and missing inputs were rejected correctly.
2. NaN and infinity values were rejected.
3. The boundary test showed a disagreement between ANN and baseline predictions.
4. The same-input comparison between the saved reference prediction and dashboard output passed.
5. Missing-model and model-recovery tests were not performed.

No unsupported claim of model accuracy or real-world field performance is made.

## 10. Limitations

- Testing was performed using available project data and selected test cases.
- Real farm and live sensor testing has not been performed.
- The boundary test showed that ANN and baseline predictions can disagree.
- Missing-model and recovery scenarios remain untested.
- The system should be validated further before real-world deployment.
- A fuzzy logic controller is not part of the currently tested implementation.

## 11. Conclusion

The Smart Irrigation System successfully passed the five automated unit tests and the performed manual validation tests. Invalid inputs were handled safely, and the saved reference prediction matched the dashboard prediction for the same input values.

The boundary test also identified a disagreement between the ANN and baseline methods. Missing-model and recovery scenarios remain pending.

The testing evidence, screenshots, prediction reports, and comparison utility are maintained in the project repository for review.

---

**End of Step 6 Testing and Validation Report**

