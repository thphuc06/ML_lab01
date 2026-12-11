# Predicting Electric Vehicle Range with Linear Regression

Lab 01 project (Linear Regression) for Introduction to Machine Learning (CSC14005), Faculty of Information Technology, University of Science, Vietnam National University, Ho Chi Minh City (VNU-HCM). Group 2.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-frontend-61DAFB?logo=react&logoColor=black)
![Dataset](https://img.shields.io/badge/dataset-CC%20BY%204.0-lightgrey)

**[Report PDF, English (21 pages)](report_en/Lab01_Group2_report_EN.pdf)** · **[Report PDF, Vietnamese (20 pages)](report/Lab01_Nhom2_report.pdf)** · **[App demo video](submission/demo.mp4)** · **[Assignment (Vietnamese)](docs/Lab01_de_bai.pdf)**

## Contents

- [Overview](#overview)
- [Key results](#key-results)
- [Application](#application)
- [Methodology](#methodology)
- [Installation and quick start](#installation-and-quick-start)
- [Reproducing all results](#reproducing-all-results)
- [Repository structure](#repository-structure)
- [Team](#team)
- [For team members](#for-team-members)
- [References](#references)

## Overview

The distance an electric vehicle can travel on a full charge is a key specification when comparing electric vehicles, but it depends simultaneously on battery capacity, body type, drivetrain and performance. This project builds and compares **five linear regression models** that predict `range_km` (the estimated real-world range, km) from technical specifications, on the **Electric Vehicle Specs 2025** dataset (477 variants of 162 car models after cleaning).

The focus is not only on the smallest error but on answering: how each specification relates to range, whether the assumptions of linear regression hold, and how far linear regression is usable. The deliverables are a report (in English and Vietnamese), reproducible notebooks and a web application that predicts range.

## Key results

All models are evaluated on the same 5 folds split by car model, so the metrics below are errors on **car models not seen during training** (km scale, mean over the 5 folds).

| Model | Input variables and functional form | Parameters | CV R² | CV RMSE (km) | CV MAE (km) |
|---|---|---:|---:|---:|---:|
| M1. Simple regression | Battery capacity | 2 | 0.755 | 48.4 | 37.3 |
| M2. Log-log | log(battery), log(energy consumption) | 3 | 0.909 | 29.7 | 23.1 |
| M3. Multiple regression (used in the app) | 8 specifications users can enter themselves | 15 | 0.893 | 32.1 | 24.8 |
| M4. With interactions | M3 + battery × body type + battery × drivetrain | 23 | 0.901 | 30.6 | 23.3 |
| M5. Ridge (Lasso) | All 7 numeric variables, vehicle type and brand, standardized | 50 | 0.924 (0.921) | 26.3 (27.0) | 19.2 (19.7) |

Takeaways from the model results:

- **Battery capacity is the strongest and most stable driver:** each kWh is associated with about 4.5 km in simple regression and 4.2–4.3 km in the multiple regression models, holding the other specifications constant.
- **Simple regression is not enough for prediction:** adding body type, drivetrain and five technical specifications (M3) reduces the RMSE from 48.4 to 32.1 km and removes the systematic bias by body type.
- **Each kWh of battery does not add the same number of km for every vehicle type:** the F-test of the interaction terms in M4 gives p ≈ 3·10⁻¹⁶, and the conclusion holds with standard errors clustered by car model.
- **M5 has the smallest error because it additionally uses energy consumption and brand;** without energy consumption, the RMSE of M5 rises to 29.1 km. Among the models that use only the app's 8 specifications, M3 and M4 differ by 1.5 km, less than the variation across folds.
- **Assumptions:** the residuals of the models are heteroscedastic and correlated between variants of the same car model, so every important test is recomputed with heteroskedasticity-robust (HC3) standard errors and standard errors clustered by car model.

The full analysis is in Chapters 4 and 5 of the [report](report_en/Lab01_Group2_report_EN.pdf).

## Application

**EV Range Lab** is a web application (FastAPI + React) that uses model M3 (its user interface is in Vietnamese):

- Enter 8 technical specifications and get the predicted range with a **95% prediction interval**, updated automatically when a specification changes.
- **Effect chart:** sweeps one specification across the data range while holding the others constant, to show how the prediction changes; compared against the observed data.
- **Extrapolation warning** when a specification lies outside the training data range; shows the cross-validated R², RMSE and MAE of the model.

![EV Range Lab interface](report/figures/app/overview.png)

See the [demo video](submission/demo.mp4) and the run instructions in [app/README.md](app/README.md).

## Methodology

- **Data:** each column cross-checked against the source pages on ev-database.org, cleaned (478 → 477 rows), rare categories merged, leakage through the energy consumption column and multicollinearity (VIF) checked. Details in [data/README.md](data/README.md).
- **Evaluation:** 5 folds split by car model (all variants of a car model are in the same fold), shared by all five models; errors are always computed on the km scale, including for the log model.
- **Assumption diagnostics:** residuals versus fitted values (LOWESS), Q-Q plot, Durbin–Watson, Breusch–Pagan, Jarque–Bera and VIF for every model; HC3 standard errors and standard errors clustered by the 162 car models for the hypothesis tests.
- **Appendix:** M1 trained with gradient descent, Adam and AdamW and compared with the closed-form OLS solution.

## Installation and quick start

### 1. Requirements

| Tool | Version | Needed for |
|---|---|---|
| Git | any recent version | cloning the repository |
| Python | 3.11 or later | notebooks, scripts, app backend |
| Node.js | 20.19+ (20.x line) or 22.12+ | app frontend |
| MiKTeX or TeX Live (XeLaTeX, BibTeX, latexmk) | any recent version | building the report (optional) |

### 2. Clone the repository

```bash
git clone https://github.com/thphuc06/ML_lab01.git
cd ML_lab01
```

All commands below are run from this repository root unless stated otherwise.

### 3. Create the Python environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> If activation fails with *"running scripts is disabled on this system"*, PowerShell is blocking scripts. Allow them for the current terminal only, then activate again:
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> .venv\Scripts\Activate.ps1
> ```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt` installs the `evrange` package (in `src/`) in editable mode, so notebooks and the app can `from evrange import ...` right away. Activate the environment again in every new terminal before running Python commands.

### 4. Open the notebooks

With the environment activated, either:

- run `jupyter lab` (installed by `requirements.txt`) and open the notebooks in `notebooks/`; or
- open the repository folder in VS Code (Python and Jupyter extensions), open a notebook and choose the `.venv` interpreter as the kernel (*Select Kernel* → *Python Environments* → `.venv`).

The results, tables and figures are already in the repository, so you do not need to run the notebooks to use the app or build the report; see [Reproducing all results](#reproducing-all-results) to regenerate everything.

### 5. Run the application

Open two terminals at the repository root.

**Terminal 1, backend** (activate `.venv` first, as in step 3):

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir app/backend
```

Keep the backend on port **8000**: the frontend forwards every `/api` request to `http://127.0.0.1:8000`.

**Terminal 2, frontend:**

```bash
cd app/frontend
npm ci
npm run build
npm run preview
```

Open <http://127.0.0.1:4173/>. While editing the frontend you can use `npm run dev` instead (<http://localhost:5173/>); the backend must keep running in both cases. More details in [app/README.md](app/README.md) (in Vietnamese).

### 6. Check that everything works

- <http://127.0.0.1:8000/api/health> returns `"model_loaded": true`. If it is `false`, run `notebooks/M3_multiple_app.ipynb` to export the model and its metadata to `results/models/`, then restart the backend.
- The app opens with the default specifications and predicts about **380 km**, with a 95% prediction interval of about **321–439 km**. Changing the battery to 90 kWh changes the prediction; 170 kWh (above the 118 kWh maximum in the data) also shows an extrapolation warning.

### 7. Build the report (optional)

**Windows (PowerShell):**

```powershell
.\scripts\build_report.ps1            # Vietnamese report -> report/build/main.pdf
.\scripts\build_report.ps1 -English   # English report    -> report_en/build/main.pdf
```

**macOS / Linux** (uses the `.latexmkrc` in each report folder: XeLaTeX + BibTeX, output in `build/`):

```bash
(cd report && latexmk main.tex)       # Vietnamese report -> report/build/main.pdf
(cd report_en && latexmk main.tex)    # English report    -> report_en/build/main.pdf
```

If the build fails because of stale intermediate files, clean and build again: `.\scripts\build_report.ps1 -Clean` (add `-English` for the English report) on Windows, or `latexmk -C main.tex` inside the report folder on macOS/Linux.

## Reproducing all results

The results, tables and figures are already in the repository. To regenerate them from scratch:

1. Run the notebooks in `notebooks/` in order (Restart & Run All): `01_data_cleaning` → `02_eda` → `M1_simple`, `M2_loglog`, `M3_multiple_app`, `M4_interaction`, `M5_ridge_lasso` → `91_appendix_adam` → `90_comparison`. Notebook 90 aggregates the results of M1–M5 and checks their consistency (section 2 must report "Không phát hiện vấn đề.", i.e. "No problems found.").
2. Generate the compact tables and diagnostic figure used by the report (about 1 minute):

   ```powershell
   python scripts/make_compact_tables.py
   ```

3. For the English report, redraw the figures with English labels (into `report_en/figures/`):

   ```powershell
   python scripts/make_figures_en.py
   ```

   The English tables in `report_en/tables/` are translated copies of the corresponding tables in `report/tables/` (decimal point instead of decimal comma); update them if those tables change.
4. Build the reports as above. Tables and figures are inserted with macros, so the reports always use the latest numbers.

## Repository structure

<details>
<summary>Show the directory tree</summary>

```
ML_lab01/
├── data/
│   ├── raw/           original CSV downloaded from Kaggle (unmodified)
│   └── processed/     ev_clean.csv, the clean data used by every model
├── src/evrange/       shared code: data cleaning, car-model-based folds, metrics, diagnostics, result export
├── notebooks/         cleaning, EDA, M1–M5, comparison (90), Adam appendix (91)
├── results/
│   ├── metrics/       Mx.json: results of each model in a common schema
│   ├── cv_predictions/Mx.csv: predictions on unseen data (km)
│   └── models/        M3.pkl and M3_meta.json for the application
├── app/
│   ├── backend/       FastAPI: loads M3, returns predictions, prediction intervals and chart data
│   └── frontend/      React (Vite): input form, results, charts
├── report/            Vietnamese LaTeX report; tables/, figures/ generated by notebooks and scripts; Lab01_Nhom2_report.pdf
├── report_en/         English LaTeX report; English tables/ and figures/; Lab01_Group2_report_EN.pdf
├── scripts/           build_report.ps1, make_compact_tables.py, make_figures_en.py
├── submission/        demo.mp4 (demo video)
└── docs/              assignment, task split, conventions, checklist, handoff notes (in Vietnamese)
```

</details>

## Team

| Member | Role | Model |
|---|---|---|
| Trần Hoàng Phúc | Data: cleaning, EDA, shared pipeline | M1: simple regression |
| Bùi Thị Bích Loan | Methods and hypothesis testing; GD, Adam, AdamW appendix | M2: log-log |
| Lê Nguyễn Quốc Học | Web application and demo video | M3: multiple regression for the application |
| Nguyễn Hữu Gia Minh | Overall comparison and discussion | M4: with interactions |
| Nguyễn Lê Hoàng Khải | Report editing and submission packaging | M5: Ridge and Lasso |

Lecturers: Dr. Bùi Tiến Lên, MSc. Võ Nhật Tân. Detailed contributions are in Appendix A of the report.

## For team members

These documents are in Vietnamese.

- [Task assignment](docs/phan_cong.md) · [Working conventions](docs/quy_uoc.md) · [Submission checklist](docs/checklist_nop_bai.md)
- Handoff notes: [Member 1](docs/handoff_TV1.md) · [Member 2](docs/handoff_TV2_Loan.md) · [Member 4](docs/handoff_TV4.md)
- **Submission:** a group representative creates the file `Group 2.zip` as described in Section 4 of the assignment, containing the PDF report (built from the latest `main`, also available as `report/Lab01_Nhom2_report.pdf`), the video `submission/demo.mp4`, `requirements.txt`, the `data/` folder and the GitHub link of this repository in place of the source code folder; then uploads it to Moodle.

## References

- U. Ahir, *Electric Vehicle Specs Dataset (2025)*, Kaggle, version 1, June 2025, CC BY 4.0 license: <https://www.kaggle.com/datasets/urvishahir/electric-vehicle-specifications-dataset-2025>
- EV Database, the original source of the data: <https://ev-database.org>
- Bùi Tiến Lên, *Phân tích dữ liệu* [Data Analysis], Faculty of Information Technology, University of Science, VNU-HCM, 2023 (in Vietnamese).

The full list (statistical tests, libraries) is in the References section of the report.
