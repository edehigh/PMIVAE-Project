# Running the Remaining PMIVAE Mixed-Data Experiments

## 1. Purpose

This guide explains how to execute the remaining **176 mixed-data PMIVAE experiments** on a Windows computer.

The experiments cover four datasets:

| Dataset | Experiments |
|---|---:|
| Adult | 44 |
| Aheart | 44 |
| CREDIT | 44 |
| KDD | 44 |
| **Total** | **176** |

The Abalone experiments have already been completed and are not included in this execution.

The standalone runner is `run_remaining_mixed.py`, located in the project root.

## 2. System Requirements

The recommended environment is:

- Windows 10 or 11, 64-bit
- Python 3.11, 64-bit
- Git
- Sufficient disk space for datasets and generated results
- Adequate RAM for processing large datasets

**Important:** KDD contains approximately 500,000 rows and is considerably larger than the other datasets. Training may require substantial memory and processing time. Successful execution on a particular computer is not guaranteed.

## 3. Download the Project

Clone the GitHub repository:

```powershell
git clone https://github.com/Edehigh/PMIVAE-Project.git
```

Navigate into the project:

```powershell
cd PMIVAE-Project
```

If the repository is private, the user must have permission to access it.

## 4. Configure the Python Environment

Verify Python:

```powershell
python --version
```

The expected version is Python 3.11.x.

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

Verify the principal libraries:

```powershell
python -c "import tensorflow, numpy, pandas, sklearn, openpyxl; print('Dependencies imported successfully')"
```

If installation fails, resolve the environment issue before starting the experiments. Do not change PMIVAE hyperparameters to address dependency problems.

## 5. Prepare the Required Datasets

The `data/` directory is excluded from GitHub. The project owner must supply the required datasets separately.

### Complete datasets

Place the four original, complete datasets in:

```text
data/original/mixed/
├── Adult.xlsx
├── Aheart.xlsx
├── CREDIT.xlsx
└── KDD.xlsx
```

These complete datasets provide the ground truth for calculating NRMS and AE.

### Incomplete datasets

Place the incomplete datasets in:

```text
data/mixed/
├── Adult/       (44 Excel files)
├── Aheart/      (44 Excel files)
├── CREDIT/      (44 Excel files)
└── KDD/         (44 Excel files)
```

The directory structure and filenames must remain unchanged.

All experimental Excel files are read without column headers.

The complete and incomplete datasets must have matching row counts, column counts, and attribute ordering.

## 6. Experimental Configuration

The existing PMIVAE implementation uses the following configuration:

| Parameter | Value |
|---|---|
| Beta (β) | 0.01 |
| Epochs | 200 |
| Batch size | 32 |
| Hidden neurons | [10] |
| Latent dimension | 2 |
| Latent samples | 200 |
| Optimizer | Adam |
| Loss | Mean squared error |
| Hidden activation | ReLU |
| Output activation | Sigmoid |
| Verbosity | 0 |
| Fixed random seed | None |

**Do not change these settings**, even if the experiments are slow or some results are worse than the mean or mode baselines.

## 7. Run the Experiments

From the project root, with the virtual environment activated, execute:

```powershell
python run_remaining_mixed.py
```

The runner processes the datasets in this order:

1. Adult
2. Aheart
3. CREDIT
4. KDD

For each incomplete file, it:

1. Loads the incomplete dataset.
2. Preprocesses numerical and categorical attributes.
3. Trains PMIVAE using the existing configuration.
4. Imputes the missing values.
5. Reconstructs the dataset in its original representation.
6. Calculates PMIVAE NRMS and/or AE using the complete dataset.
7. Calculates the corresponding mean and mode baseline metrics.
8. Saves the imputed Excel file.
9. Updates the experiment checkpoint.

The runner performs one PMIVAE run per incomplete dataset. Results may vary between executions because no fixed random seed is specified.

## 8. Output Files

Imputed datasets are saved under:

```text
results/single_run/imputed/mixed/
├── Adult/
├── Aheart/
├── CREDIT/
└── KDD/
```

Each imputed file retains the filename of its corresponding incomplete dataset.

Experiment metrics are recorded in:

```text
results/single_run/mixed_checkpoint.csv
```

The checkpoint includes the dataset name, filename, missing-value counts, PMIVAE NRMS, mean NRMS, categorical AE, mode AE, remaining missing values, and completion status.

A completed experiment should have zero remaining missing values, with all originally observed values preserved.

## 9. Resume Interrupted Experiments

The runner saves the checkpoint after each completed experiment.

If execution is interrupted, restart it using:

```powershell
python run_remaining_mixed.py
```

An experiment is skipped only when:

- Its checkpoint entry is marked `Completed`.
- Its corresponding imputed Excel output file exists.

If either condition is missing, the runner will process that experiment again.

Do not delete or rename the checkpoint or imputed files between runs.

**Note:** Checkpointing operates at the experiment-file level. It does not resume training partway through an individual file. If execution stops during training, that file must be processed again.

## 10. Evaluation Metrics

### Numerical NRMS

Numerical imputation is evaluated using the original complete dataset as ground truth.

NRMS is calculated only at originally missing numerical positions.

Lower values indicate better performance.

The numerical baseline is mean imputation.

### Categorical AE

Categorical imputation is evaluated by comparing predicted categories with the original categories at originally missing positions.

Higher values indicate better performance.

The categorical baseline is mode imputation.

If an experiment has no missing values of a particular attribute type, its corresponding metric remains undefined.

## 11. Returning the Results

After execution, transfer the following files and folders to the project owner:

```text
results/single_run/mixed_checkpoint.csv

results/single_run/imputed/mixed/Adult/
results/single_run/imputed/mixed/Aheart/
results/single_run/imputed/mixed/CREDIT/
results/single_run/imputed/mixed/KDD/
```

The checkpoint should contain 176 completed experiment records when the runner has finished all four datasets from a fresh checkpoint.

The project owner will combine these records with the 44 previously completed Abalone experiments, producing 220 mixed-data experiment records.

Do not overwrite the project owner's existing Abalone checkpoint when transferring results.

The datasets and generated results are excluded from GitHub and should be transferred separately.

## 12. Important Experimental Requirements

- Do not modify the PMIVAE implementation or its configuration.
- Do not change dataset filenames, row order, or column order.
- Do not discard results because PMIVAE performs worse than a baseline.
- Do not rerun completed experiments unnecessarily.
- Preserve the checkpoint and output files throughout execution.
- Report execution failures rather than silently omitting experiments.
- Do not interpret single-run comparisons as statistical significance.

## 13. Completion Verification

After execution, verify that:

- All 176 expected experiments have completed.
- The checkpoint contains 176 unique records.
- Every experiment has status `Completed`.
- Every expected imputed Excel file exists.
- Every imputed dataset has zero remaining missing values.
- All originally observed values have been preserved.

These checks should be completed before returning the results to the project owner.