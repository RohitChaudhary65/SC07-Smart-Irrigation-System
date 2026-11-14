"""Compare saved ANN reference prediction with the Streamlit UI CSV."""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

REFERENCE_FILE = ROOT / "data" / "reports" / "step5_reference_prediction.csv"
UI_FILE = ROOT / "data" / "reports" / "step6_ui_prediction.csv"

FEATURES = [
    "soil_moisture_pct",
    "temperature_c",
    "humidity_pct",
    "rainfall_mm",
    "soil_ph",
]

OUTPUT_FIELDS = [
    "ann_prediction",
    "ann_label",
    "baseline_prediction",
    "baseline_label",
    "methods_agree",
]


def main():
    for file_path in [REFERENCE_FILE, UI_FILE]:
        if not file_path.is_file():
            raise FileNotFoundError(f"Required CSV not found: {file_path}")

    reference = pd.read_csv(REFERENCE_FILE)
    ui_result = pd.read_csv(UI_FILE)

    if len(reference) != 1 or len(ui_result) != 1:
        raise ValueError("Each CSV must contain exactly one prediction row.")

    required_columns = FEATURES + OUTPUT_FIELDS

    for name, dataframe in [
        ("Reference", reference),
        ("UI", ui_result),
    ]:
        missing = [
            column for column in required_columns
            if column not in dataframe.columns
        ]
        if missing:
            raise ValueError(f"{name} CSV is missing columns: {missing}")

    differences = []

    for column in FEATURES:
        reference_value = float(reference.iloc[0][column])
        ui_value = float(ui_result.iloc[0][column])

        if abs(reference_value - ui_value) > 1e-9:
            differences.append(column)

    for column in OUTPUT_FIELDS:
        reference_value = str(reference.iloc[0][column]).strip()
        ui_value = str(ui_result.iloc[0][column]).strip()

        if reference_value != ui_value:
            differences.append(column)

    if differences:
        print("FAIL: Differences found in:", ", ".join(differences))
        raise SystemExit(1)

    print("PASS: All five inputs and prediction outputs match.")
    print("ANN class:", ui_result.iloc[0]["ann_prediction"])
    print("ANN label:", ui_result.iloc[0]["ann_label"])
    print("Baseline class:", ui_result.iloc[0]["baseline_prediction"])
    print("Methods agree:", ui_result.iloc[0]["methods_agree"])


if __name__ == "__main__":
    main()