# KINETIC — Human Activity Recognition Studio (Redesigned)

Day 16 of the 60-Day End-of-Year Project Marathon.

## What's changed
- Rebuilt sports-science interface with clear navigation, typography, telemetry cards, and a prominent activity prediction panel.
- Improved form, select, alert, and sidebar contrast.
- Preserved the original synthetic sensor generator, feature extraction, NumPy KNN classifier, model evaluation, FFT explorer, and CSV classification/export.
- Added non-finite-value checks to uploaded CSV processing.

## Run (Windows PowerShell)

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt --timeout 600 --retries 10
streamlit run app.py
```

If activation is blocked, first run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Keep `.streamlit/config.toml` in the project directory. It configures the dark theme.

## Sections
1. **Motion Lab** — generate signals, classify them, inspect accelerometer waveforms and features, export a window.
2. **Model Performance** — held-out synthetic accuracy, confusion matrix, and per-class precision/recall/F1.
3. **Signal Explorer** — browse activity examples and frequency spectra.
4. **Data & Export** — upload `ax`, `ay`, `az` CSV data, classify consecutive 100-sample windows, export predictions.

## Limitations
Synthetic data only; not validated on real wearable recordings. KNN neighbour agreement is not a calibrated probability. Input windows assume 25 Hz, and classification performance may degrade on real recordings.
