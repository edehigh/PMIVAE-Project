# Discover Excel datasets in numerical, categorical, and mixed folders
from pathlib import Path


def discover_datasets(data_dir):
    records = []

    for dataset_type in ["numerical", "categorical", "mixed"]:
        folder = Path(data_dir) / dataset_type

        if not folder.exists():
            continue

        for file_path in sorted(folder.rglob("*.xlsx")):
            if file_path.name.startswith("~$"):
                continue

            records.append({
                "filename": file_path.name,
                "dataset_type": dataset_type,
                "file_path": str(file_path)
            })

    return records


# Extract dataset dimensions and missingness statistics
# Extract dataset dimensions and missingness statistics
def inspect_datasets(datasets):
    import pandas as pd

    records = []

    for index, dataset in enumerate(datasets, start=1):
        print(
            f"Processing {index}/{len(datasets)}: {dataset['filename']}",
            flush=True
        )

        df = pd.read_excel(dataset["file_path"], header=None)

        missing_count = int(df.isna().sum().sum())

        records.append({
            "filename": dataset["filename"],
            "dataset_type": dataset["dataset_type"],
            "rows": df.shape[0],
            "columns": df.shape[1],
            "missing_values": missing_count,
            "missing_percentage": round(
                missing_count / df.size * 100, 2
            ) if df.size > 0 else 0,
            "columns_with_missing": int(
                (df.isna().sum() > 0).sum()
            ),
            "file_path": dataset["file_path"]
        })

    return pd.DataFrame(records)