# SC07 - Smart Irrigation System

## Project Overview

SC07 Smart Irrigation System is a Soft Computing project developed by Team Fuzzy Pointers. It provides an irrigation decision-support system using an Artificial Neural Network (ANN) and a threshold-based baseline.

The application accepts soil and environmental inputs and displays irrigation predictions. It is designed for farmers, gardeners, and irrigation operators.

## Team Members

- Rohit Chaudhary (Team Leader)
- Prince Kumar
- Md. Kaif Khan
- Avika

All team members contributed equally.

## Input Features

| Feature | Meaning | Valid Range |
|---|---|---|
| soil_moisture_pct | Soil moisture | 0-100% |
| temperature_c | Temperature | -10 to 60 C |
| humidity_pct | Relative humidity | 0-100% |
| rainfall_mm | Rainfall | 0-500 mm |
| soil_ph | Soil pH | 0-14 |

Target: `irrigation_target`

- 0 = No irrigation
- 1 = Irrigation needed

## Implemented Methods

### Artificial Neural Network (ANN)

- MLPClassifier with hidden layers (16, 8)
- ReLU activation
- Adam optimizer
- StandardScaler for feature scaling

### Threshold Baseline

- Soil moisture below 30%: irrigation ON
- Soil moisture 30% or above: irrigation OFF

**Implementation status:** Product V1 executes the ANN and threshold baseline. The planned Fuzzy Logic controller is not yet implemented.

## Dataset and Results

- Starter dataset: 20 observations.
- ANN training uses an 80:20 train-test split (16 training and 4 testing observations).
- ANN test accuracy: 100% on the four test observations.
- Baseline test accuracy: 100% on the same four observations.
- Automated prediction tests: 5/5 passed.

The test set is very small, so these results do not establish real-world accuracy or generalization. Generated scenario data is maintained separately and is not the dataset used by the current ANN training script.

## Run the Project

Install dependencies:

```bash
python -m pip install -r requirements-product-v1.txt
```

Run the Streamlit application:

```bash
python -m streamlit run app.py
```

Run automated tests:

```bash
python -m unittest -v test_product_predict
```

## Repository Structure

```text
SC07-Smart-Irrigation-System/
|-- app.py
|-- requirements.txt
|-- requirements-product-v1.txt
|-- test_product_predict.py
|-- data/
|-- docs/
|   |-- STEP-1.md
|   |-- STEP-6.md
|   |-- evidence/
|-- models/
|-- notebooks/
|-- report/
|   |-- final_report.md
|   |-- final_report.pdf
|-- presentation/
|-- src/
```

## Final Report

The final project report is available at:

`report/final_report.pdf`

The editable report source is:

`report/final_report.md`

## Limitations and Future Scope

- The ANN uses a very small starter dataset.
- Real farm and live sensor validation has not been performed.
- The Fuzzy Logic controller is planned but not implemented.
- The application does not automatically control an irrigation pump.
- Future work includes a larger real-world dataset, fuzzy rule integration, sensor connectivity, and field testing.

## Project Status

The project includes a Streamlit Product V1, ANN prediction, threshold baseline comparison, input validation, automated tests, and final documentation.

## Final Presentation

The final project presentation is available in both editable PowerPoint and PDF formats.

- PowerPoint: `presentation/SC07_Final_Presentation.pptx`
- PDF: `presentation/SC07_Final_Presentation.pdf`

The presentation covers:
- Problem statement and project objectives
- Dataset and input features
- ANN model and threshold baseline methodology
- Testing results and observations
- Product demonstration and limitations
- Future scope and team contributions

**Note:** The current Product V1 executes an ANN model and a threshold-based baseline. A complete fuzzy logic controller and real-world irrigation hardware integration remain future work.