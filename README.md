# KRISHI_DRISHTI

A Streamlit-based satellite intelligence dashboard for crop monitoring, water stress, drought risk, crop health, canal planning, and analytics over Karnataka, India.

## Project Overview

`KRISHI_DRISHTI` is a data-driven agriculture monitoring tool built with Streamlit. It combines:
- crop classification maps
- water stress and drought analytics
- crop health scoring
- canal management prioritization
- machine learning-based crop prediction

The app uses geospatial data, pre-trained models, and time-series observations to create an interactive intelligence dashboard.

## Run locally

1. Open a terminal in the project root:
   ```powershell
   cd "C:\Users\vishw\Desktop\COPY\ISRO_PROJECT"
   ```

2. Create and activate a virtual environment (recommended):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

4. Run the Streamlit app:
   ```powershell
   python -m streamlit run app.py
   ```

5. Open the URL shown in the terminal, typically:
   ```text
   http://localhost:8501
   ```

> If `python -m streamlit` works but `streamlit` does not, the PATH is not configured for the virtual environment or the global Python installation. Use `python -m streamlit run app.py`.

## GitHub push workflow

To initialize a new repository and push to GitHub:

```powershell
cd "C:\Users\vishw\Desktop\COPY\ISRO_PROJECT"
git init
git add .
git commit -m "Initial commit"
git branch -M main
# replace with your repository URL:
git remote add origin https://github.com/<username>/<repo>.git
git push -u origin main
```

If the repository already exists and you need to connect to it:

```powershell
git remote add origin https://github.com/<username>/<repo>.git
git push -u origin main
```

Use these commands to inspect status:

```powershell
git status
git diff
git log --oneline
```

## Important Git settings

This project should not commit the virtual environment folder `venv/` or Python cache files. The included `.gitignore` file handles this.

## Repository structure

```
app.py
requirements.txt
assets/
data/
models/
pages/
utils/
```

### Top-level files

- `app.py` — main Streamlit entrypoint and home page for the app.
- `requirements.txt` — Python package dependencies.

### `assets/`

Contains static design resources, images, or additional branding files used by the dashboard.

### `data/`

Contains CSV datasets used by the dashboard and ML logic:
- `predicted_crop_map.csv` — field-level crop classification and index values used for maps and KPIs.
- `time_series_merged.csv` — temporal observations used for time-series charts and analytics.
- `training_dataset_final.csv` — training dataset used for model utilities and prediction helpers.

> Note: These files may be large. If the repo size becomes too large, move them to GitHub Large File Storage (LFS) or external storage.

### `models/`

Contains serialized ML artifacts used by the upload and prediction module:
- `xgboost_crop_model.pkl`
- `random_forest_crop_model.pkl`
- `category_model.pkl`
- `crop_label_encoder.pkl`
- `category_encoder.pkl`
- `feature_columns.pkl`

These model files are required for `pages/8_Upload_and_Predict.py`.

### `pages/`

Streamlit multi-page modules for the dashboard:
- `1_Crop_Classification_Map.py` — interactive crop classification map view.
- `2_Water_Stress_Monitoring.py` — water stress analytics and field risk view.
- `3_Drought_Monitoring.py` — drought risk and severity monitoring.
- `4_Crop_Health_Monitoring.py` — crop health scoring and visualization.
- `5_Analytics_Dashboard.py` — overall analytics, charts, and summary KPIs.
- `6_Canal_Management_Prototype.py` — canal planning and water allocation module.
- `7_Model_Information.py` — model and metadata summary page.
- `8_Upload_and_Predict.py` — upload custom data and run crop prediction.

### `utils/`

Reusable helper modules used across the app:
- `calculations.py` — NDVI/NDWI calculations, stress classification, health scoring, and canal allocation logic.
- `charts.py` — Matplotlib/Seaborn chart rendering helpers.
- `data_loader.py` — cached data-loading utilities for CSV files.
- `map_generator.py` — PyDeck map layers, map styling, color ramps, and tooltip generation.
- `model_loader.py` — cached ML model loading from `models/`.
- `predictions.py` — upload validation and crop prediction helper functions.
- `styling.py` — Streamlit page setup, custom CSS, theme colors, and layout helpers.
- `ui_components.py` — dashboard UI components, legend renderers, map controls, and shared widgets.

## Notes for GitHub upload

- Do not commit `venv/`.
- Keep `requirements.txt` in the repo so others can install dependencies.
- If data or model files are large, add them only after verifying GitHub size limits.
- If you use GitHub Desktop or VS Code Source Control, the same commands still apply.

## Troubleshooting

- If `python -m pip install -r requirements.txt` hangs or fails, run it again and allow it to complete.
- If Streamlit is installed but not found in the shell, use:
  ```powershell
  python -m streamlit run app.py
  ```
- If `git push` fails because the remote already exists or is protected, confirm the remote URL and branch permissions.
