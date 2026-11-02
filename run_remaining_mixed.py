
# Run the remaining mixed PMIVAE experiments using existing project functions
from pathlib import Path
import pandas as pd

from src.mixed_experiments import run_mixed_batch


PROJECT_ROOT = Path(__file__).resolve().parent

MIXED_COLUMN_CONFIG = {
    "Adult": {
        "categorical": [1, 3, 5, 6, 7, 8, 9, 13],
        "numerical": [0, 2, 4, 10, 11, 12],
    },
    "Aheart": {
        "categorical": [4],
        "numerical": [0, 1, 2, 3, 5, 6, 7, 8],
    },
    "CREDIT": {
        "categorical": [0, 3, 4, 5, 6, 8, 9, 11, 12],
        "numerical": [1, 2, 7, 10, 13, 14],
    },
    "KDD": {
        "categorical": [1, 2, 3],
        "numerical": [0] + list(range(4, 41)),
    },
}


def main():
    checkpoint_path = (
        PROJECT_ROOT / "results" / "single_run" / "mixed_checkpoint.csv"
    )

    for dataset_name, column_config in MIXED_COLUMN_CONFIG.items():
        original_path = (
            PROJECT_ROOT / "data" / "original" / "mixed"
            / f"{dataset_name}.xlsx"
        )

        input_dir = PROJECT_ROOT / "data" / "mixed" / dataset_name

        output_dir = (
            PROJECT_ROOT / "results" / "single_run"
            / "imputed" / "mixed" / dataset_name
        )

        original_data = pd.read_excel(original_path, header=None)

        print(f"\n{'=' * 60}")
        print(f"Dataset: {dataset_name}")
        print(f"{'=' * 60}")

        run_mixed_batch(
            dataset_name=dataset_name,
            original_data=original_data,
            column_config=column_config,
            input_dir=input_dir,
            output_dir=output_dir,
            checkpoint_path=checkpoint_path,
        )

    print("\nAll remaining mixed experiments completed.")


if __name__ == "__main__":
    main()
