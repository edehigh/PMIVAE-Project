# PMIVAE: Missing Data Imputation Using Variational Autoencoders

## 1. Project Overview

This project implements and evaluates **Partial Multiple Imputation with Variational Autoencoders (PMIVAE)** for handling missing values in numerical, categorical, and mixed datasets.

The implementation builds on the original PMIVAE approach and investigates its effectiveness across datasets with different characteristics, missingness patterns, and missingness rates.

The project also compares PMIVAE against traditional imputation methods to assess its relative performance.

## 2. Project Objectives

The main objectives are to:

1. Identify and analyze missing values in numerical, categorical, and mixed datasets.
2. Implement PMIVAE for missing-data imputation.
3. Evaluate imputation accuracy across different missingness patterns and rates.
4. Compare PMIVAE with traditional mean and mode imputation methods.
5. Analyze differences in imputation performance across datasets.

## 3. Dataset Context

The project uses 26 datasets organized into three categories.

| Dataset category | Number of datasets | Number of experiments |
|---|---:|---:|
| Numerical | 16 | 704 |
| Categorical | 5 | 220 |
| Mixed | 5 | 220 |
| **Total** | **26** | **1,144** |

Each dataset has a complete version used as ground truth and multiple incomplete versions containing missing values.

The incomplete datasets represent different missingness patterns and rates, allowing PMIVAE to be evaluated under varying conditions.

The datasets are stored locally and are not included in this GitHub repository.

## 4. Project Structure

```text
PMIVAE-Project/
├── authors_code/
│   ├── pmivae/
│   ├── tests/
│   ├── README.md
│   └── requirements.txt
├── data/
│   ├── original/
│   │   ├── numerical/
│   │   ├── categorical/
│   │   └── mixed/
│   ├── numerical/
│   ├── categorical/
│   └── mixed/
├── notebooks/
│   ├── 01_environment_setup.ipynb
│   ├── 02_data_preparation.ipynb
│   ├── 03_pmivae_experiments.ipynb
│   └── 04_mixed_experiments.ipynb
├── results/
│   └── single_run/
├── src/
│   ├── categorical_experiments.py
│   ├── categorical_preprocessing.py
│   ├── dataset_inspection.py
│   ├── imputation_utils.py
│   ├── mixed_experiments.py
│   ├── mixed_preprocessing.py
│   ├── numerical_experiments.py
│   └── vae_experimental.py
├── run_remaining_mixed.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The `data/` and `results/` directories are excluded from GitHub. They must be provided separately when reproducing experiments.

## 5. Environment Setup

### Prerequisites

- Python 3.11 (64-bit)
- Git
- A Python-compatible development environment, such as VS Code or PyCharm
- Jupyter Notebook support for interactive experiments

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Edehigh/PMIVAE-Project.git
```

Navigate to the project directory:

```powershell
cd PMIVAE-Project
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 3: Activate the Environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

The principal dependencies are:

| Library | Version | Purpose |
|---|---|---|
| TensorFlow | 2.15.1 | Variational autoencoder implementation |
| Keras | 2.15.0 | Neural network development |
| NumPy | 1.26.4 | Numerical computation |
| Pandas | 2.2.3 | Data manipulation |
| Scikit-learn | 1.5.2 | Data preprocessing and evaluation |
| OpenPyXL | 3.1.5 | Excel dataset handling |
| Matplotlib | 3.9.2 | Data visualization |
| Seaborn | 0.13.2 | Statistical visualization |

The project was developed using Python 3.11 on Windows. Dependency installation on other operating systems may require platform-specific adjustments.

## 6. Dataset Preparation

The project uses numerical, categorical, and mixed datasets. Each dataset has two forms:

- **Complete dataset:** The original dataset without missing values, used as ground truth for evaluating imputation accuracy.
- **Incomplete datasets:** Versions containing missing values introduced under different missingness patterns and rates. These are the inputs to PMIVAE.

### 6.1 Dataset Directory Structure

All datasets must be placed inside the `data/` directory at the project root.

```text
PMIVAE-Project/
└── data/
    ├── original/
    │   ├── numerical/
    │   │   ├── Iris.xlsx
    │   │   ├── Wine.xlsx
    │   │   └── ...
    │   ├── categorical/
    │   │   ├── MUSH.xlsx
    │   │   └── ...
    │   └── mixed/
    │       ├── Abalone.xlsx
    │       ├── Adult.xlsx
    │       ├── Aheart.xlsx
    │       ├── CREDIT.xlsx
    │       ├── KDD.xlsx
    │       └── ...
    ├── numerical/
    │   ├── Iris/
    │   │   ├── Iris_AE_1.xlsx
    │   │   └── ...
    │   ├── Wine/
    │   └── ...
    ├── categorical/
    │   ├── MUSH/
    │   └── ...
    └── mixed/
        ├── Abalone/
        │   ├── Abalone_AE_1.xlsx
        │   └── ...
        ├── Adult/
        ├── Aheart/
        ├── CREDIT/
        └── KDD/
```

### 6.2 Complete Datasets (Ground Truth)

The complete datasets are stored in:

| Dataset type | Directory |
|---|---|
| Numerical | `data/original/numerical/` |
| Categorical | `data/original/categorical/` |
| Mixed | `data/original/mixed/` |

Each complete dataset must retain its original filename, column order, and row order.

These datasets are required for calculating:

- **NRMS:** Compares imputed numerical values against their corresponding original values.
- **AE:** Compares imputed categorical values against their corresponding original categories.

Both metrics are calculated using only the positions that were missing in the corresponding incomplete dataset.

### 6.3 Incomplete Datasets (PMIVAE Inputs)

The incomplete datasets are stored in:

| Dataset type | Directory |
|---|---|
| Numerical | `data/numerical/<dataset_name>/` |
| Categorical | `data/categorical/<dataset_name>/` |
| Mixed | `data/mixed/<dataset_name>/` |

Each dataset has its own subdirectory containing the incomplete versions associated with different missingness patterns and rates.

### 6.4 Data Loading Requirements

The experimental datasets are stored as Excel files (`.xlsx`) without column headers or index columns.

Load each dataset using:

```python
import pandas as pd

original = pd.read_excel(
    "data/original/mixed/Abalone.xlsx",
    header=None
)

incomplete = pd.read_excel(
    "data/mixed/Abalone/Abalone_AE_1.xlsx",
    header=None
)
```

The complete and incomplete versions must have matching dimensions and attribute positions to ensure valid evaluation.

### 6.5 Numerical, Categorical, and Mixed Preprocessing

**Numerical datasets:** Numerical attributes are prepared for PMIVAE training and reconstructed after imputation.

**Categorical datasets:** Categorical attributes are encoded into a numerical representation suitable for the variational autoencoder. Imputed predictions are decoded back into their original categories.

**Mixed datasets:** Numerical and categorical attributes are processed separately, combined for PMIVAE training, and reconstructed into their original representation after imputation.

Previously observed values are preserved during reconstruction.

**Note:** The `data/` directory is excluded from GitHub through `.gitignore`. Users must obtain the complete and incomplete datasets separately and place them in the specified directories before reproducing the experiments.

## 7. PMIVAE Implementation

PMIVAE uses a variational autoencoder to learn a latent representation of the dataset and estimate missing values.

The implementation follows these general stages:

1. **Initial imputation:** Replace missing values temporarily to prepare the data for model training.
2. **VAE training:** Train the encoder and decoder to learn a latent representation.
3. **Latent sampling:** Generate multiple latent samples from the encoder's learned distribution.
4. **Latent aggregation:** Average the sampled latent representations.
5. **Reconstruction:** Decode the aggregated representation to estimate missing values.
6. **Postprocessing:** Restore the dataset's original numerical and categorical representations while preserving observed values.

The original author's implementation is included under `authors_code/`, while the project's experimental implementation and supporting utilities are maintained under `src/`.

## 8. Experimental Configuration

The project uses the following PMIVAE configuration for its experimental implementation:

| Parameter | Value |
|---|---|
| Beta (β) | 0.01 |
| Training epochs | 200 |
| Batch size | 32 |
| Hidden neurons | [10] |
| Latent dimension | 2 |
| Number of latent samples | 200 |
| Optimizer | Adam |
| Loss function | Mean squared error |
| Hidden-layer activation | ReLU |
| Output-layer activation | Sigmoid |
| Verbosity | 0 |

Experiments use a single run per incomplete dataset without specifying a fixed random seed.

The configuration is retained consistently rather than adjusted in response to individual experiment results.

## 9. Running Experiments

The project provides Jupyter notebooks for interactive development and experimentation.

| Notebook | Purpose |
|---|---|
| `01_environment_setup.ipynb` | Environment setup and verification |
| `02_data_preparation.ipynb` | Dataset loading, inspection, and preparation |
| `03_pmivae_experiments.ipynb` | Numerical and categorical PMIVAE experiments |
| `04_mixed_experiments.ipynb` | Mixed-data preprocessing, imputation, and evaluation |

Reusable functions are implemented in the `src/` directory.

To reproduce experiments, first provide the required datasets in the expected directory structure, configure the Python environment, and then execute the relevant notebook or experiment runner.

The repository also contains `run_remaining_mixed.py`, a standalone runner for a specific subset of mixed-data experiments. Its execution requirements will be documented separately.

## 10. Performance Evaluation

Imputation accuracy is evaluated using the original complete datasets as ground truth.

Only values at positions that were originally missing are included in the accuracy calculations.

### Numerical Evaluation: NRMS

Numerical imputation is evaluated using Normalized Root Mean Square (NRMS):

\[
\mathrm{NRMS} =
\frac{\left\|X_{\mathrm{imputed}}-X_{\mathrm{original}}\right\|_F}
{\left\|X_{\mathrm{original}}\right\|_F}
\]

The calculation is restricted to originally missing numerical positions.

**Lower NRMS indicates better imputation accuracy.**

### Categorical Evaluation: AE

Categorical imputation is evaluated using Accuracy of Estimation (AE):

\[
\mathrm{AE} =
\frac{\text{Correctly imputed missing categorical values}}
{\text{Total missing categorical values}}
\]

**Higher AE indicates better imputation accuracy.**

### Baseline Comparisons

PMIVAE performance is compared with:

- **Mean imputation:** Replaces missing numerical values with their respective attribute means.
- **Mode imputation:** Replaces missing categorical values with their respective attribute modes.

Mixed datasets are evaluated separately for numerical and categorical attributes.

## 11. Experiment Results

Experiment outputs are stored locally in the `results/` directory.

These may include:

- Imputed Excel datasets
- Numerical NRMS scores
- Categorical AE scores
- Mean and mode baseline scores
- Experiment completion records
- Checkpoint CSV files

The experiment runners support checkpoint-based execution, allowing completed experiments to be skipped when their checkpoint records and output files are present.

The results directory is excluded from version control.

## 12. Reproducibility and Limitations

The following considerations apply:

- The experiments use a single PMIVAE run per incomplete dataset.
- No fixed random seed is specified, so results may vary across executions.
- Dataset characteristics and missingness patterns may influence imputation performance.
- PMIVAE may outperform traditional methods on some datasets but perform worse on others.
- Baseline comparisons do not establish statistical significance.
- Experimental results are retained regardless of whether they favor PMIVAE.

## 13. Original PMIVAE Implementation

The original PMIVAE implementation and its accompanying documentation are included in `authors_code/`.

The original author's license is preserved in that directory.

The experimental implementation in `src/` is maintained separately to support dataset preprocessing, imputation, evaluation, and experiment automation.