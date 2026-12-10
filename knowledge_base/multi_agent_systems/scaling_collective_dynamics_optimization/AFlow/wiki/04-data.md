[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Data
**In one sentence:** The `data` component provisions AFlow's datasets and prior results by downloading versioned `tar.gz` archives from Google Drive and extracting them into `data/` directories.
## Key points
- `data/download_data.py:17` defines `download_file(url: str, filename: str)` which streams the HTTP response with `requests.get(url, stream=True)` and writes it in 1024-byte blocks with a `tqdm` progress bar.
- `data/download_data.py:31` defines `extract_tar_gz(filename: str, extract_path: str)` which opens the archive with `tarfile.open(filename, "r:gz")` and calls `tar.extractall(path=extract_path)`.
- `data/download_data.py:37` defines `process_dataset(url, filename, extract_path, force=False)` which skips all work when `extract_path` exists unless `force` is true, reuses an existing archive file when present, extracts it, then deletes the archive.
- `data/download_data.py:68` declares the `datasets_to_download` registry with exactly two entries: `datasets` (`aflow_data.tar.gz` → `data/datasets`) and `results` (`result.tar.gz` → `data/results`), each with a Google Drive `uc?export=download` URL.
- `data/download_data.py:82` defines `download(required_datasets, force_download: bool = False)` which iterates the requested names, looks each up in `datasets_to_download`, and calls `process_dataset(..., force=force_download)` only when `force_download` is set or the `extract_path` is missing.
- `data/download_data.py:98` defines `test_download()` which cleans both `extract_path` directories and archive files, exercises normal download, skip-existing, and force-download paths, and asserts each `extract_path` is created/recreated.
- `data/download_data.py:138` runs `test_download()` under `if __name__ == "__main__"`, making the module directly executable as its own download test.
---
## Download (`download_file`)
Streams a remote archive to disk with progress reporting (data/download_data.py:17):

```python
def download_file(url: str, filename: str) -> None:
    """Download a file from the given URL and show progress."""
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get("content-length", 0))
    block_size = 1024
    progress_bar = tqdm(total=total_size, unit="iB", unit_scale=True)

    with open(filename, "wb") as file:
        for data in response.iter_content(block_size):
            size = file.write(data)
            progress_bar.update(size)
    progress_bar.close()
```

Exact parameters (data/download_data.py:17):

| Parameter | Meaning |
|---|---|
| `url: str` | Source URL passed to `requests.get(url, stream=True)` |
| `filename: str` | Local binary (`"wb"`) output path |

## Extraction (`extract_tar_gz`)
Extracts a downloaded archive (data/download_data.py:31):

```python
def extract_tar_gz(filename: str, extract_path: str) -> None:
    """Extract a tar.gz file to the specified path."""
    with tarfile.open(filename, "r:gz") as tar:
        tar.extractall(path=extract_path)
```

## Single-dataset pipeline (`process_dataset`)
Downloads, extracts, and cleans up one dataset, with idempotent skip and force-removal behaviour (data/download_data.py:37):

```python
def process_dataset(url: str, filename: str, extract_path: str, force: bool = False) -> None:
    """Download, extract, and clean up a dataset if needed."""
    if os.path.exists(extract_path):
        if force:
            logger.info(f"Force mode: Removing existing {extract_path}...")
            shutil.rmtree(extract_path)
        else:
            logger.info(f"{extract_path} already exists. Skipping download and extraction.")
            return
```

After the existence check it reuses a cached archive or downloads it, extracts it, deletes the archive, and logs completion (data/download_data.py:47):

```python
    download_needed = not os.path.exists(filename)

    if download_needed:
        logger.info(f"Downloading {filename}...")
        download_file(url, filename)
    else:
        logger.info(f"Using existing {filename}...")

    logger.info(f"Extracting {filename} to {extract_path}...")
    extract_tar_gz(filename, extract_path)

    if os.path.exists(filename):
        os.remove(filename)
        logger.info(f"Removed {filename}")
    else:
        logger.warning(f"{filename} not found during cleanup.")
```

| Parameter | Default | Meaning |
|---|---|---|
| `url: str` | — | Archive URL forwarded to `download_file` |
| `filename: str` | — | Archive file path to download/reuse and then delete |
| `extract_path: str` | — | Destination directory; existing directory short-circuits unless `force` |
| `force: bool` | `False` | When true, `shutil.rmtree(extract_path)` before reprocessing |

## Dataset registry (`datasets_to_download`)
The only configured inputs, mapping a logical name to URL, archive name, and extraction target (data/download_data.py:68):

```python
datasets_to_download: Dict[str, Dict[str, str]] = {
    "datasets": {
        "url": "https://drive.google.com/uc?export=download&id=1DNoegtZiUhWtvkd2xoIuElmIi4ah7k8e",
        "filename": "aflow_data.tar.gz",
        "extract_path": "data/datasets",
    },
    "results": {
        "url": "https://drive.google.com/uc?export=download&id=1Sr5wjgKf3bN8OC7G6cO3ynzJqD4w6_Dv",
        "filename": "result.tar.gz",
        "extract_path": "data/results",
    },
}
```

| Key | `url` | `filename` | `extract_path` |
|---|---|---|---|
| `datasets` | `https://drive.google.com/uc?export=download&id=1DNoegtZiUhWtvkd2xoIuElmIi4ah7k8e` | `aflow_data.tar.gz` | `data/datasets` |
| `results` | `https://drive.google.com/uc?export=download&id=1Sr5wjgKf3bN8OC7G6cO3ynzJqD4w6_Dv` | `result.tar.gz` | `data/results` |

## Entry point (`download`)
Processes a caller-selected subset of the registry with skip-or-force logic per dataset (data/download_data.py:82):

```python
def download(required_datasets, force_download: bool = False):
    """Main function to process all selected datasets"""
    for dataset_name in required_datasets:
        dataset = datasets_to_download[dataset_name]
        url = dataset["url"]
        filename = dataset["filename"]
        extract_path = dataset["extract_path"]

        process_needed = force_download or not os.path.exists(extract_path)
        if process_needed:
            logger.info(f"Processing dataset: {dataset_name}")
            process_dataset(url, filename, extract_path, force=force_download)
        else:
            logger.info(f"Skipping {dataset_name} as {extract_path} already exists.")
```

| Parameter | Default | Meaning |
|---|---|---|
| `required_datasets` | — | Iterable of keys into `datasets_to_download` |
| `force_download: bool` | `False` | Forwarded as `force` to `process_dataset`; also forces `process_needed` |

## Self-test (`test_download`, `__main__`)
Verifies the three modes — fresh download, skip-existing, force download — with assertions and cleanup on both sides (data/download_data.py:98):

```python
def test_download():
    """Test function to verify download and extraction process"""
    test_datasets = ["datasets", "results"]
    for name in test_datasets:
        dataset = datasets_to_download[name]
        extract_path = dataset["extract_path"]
        filename = dataset["filename"]

        # Cleanup before test
        if os.path.exists(extract_path):
            shutil.rmtree(extract_path)
        if os.path.exists(filename):
            os.remove(filename)

    # Test normal download
    download(test_datasets, force_download=False)
    for name in test_datasets:
        dataset = datasets_to_download[name]
        assert os.path.exists(dataset["extract_path"]), f"{dataset['extract_path']} not created."

    # Test skipping existing
    download(test_datasets, force_download=False)

    # Test force download
    download(test_datasets, force_download=True)
    for name in test_datasets:
        dataset = datasets_to_download[name]
        assert os.path.exists(dataset["extract_path"]), f"{dataset['extract_path']} not recreated."
```

The module executes this test when run as a script (data/download_data.py:138):

```python
if __name__ == "__main__":
    test_download()
```

**Covers:** `data/download_data.py`
