# Cold Chain Logistics — AI FDE Project

A hands-on learning implementation of an AI Forward Deployed Engineering workflow for logistics operations, starting with source data and evolving toward a secure database-backed AI assistant.

## Current milestone: data discovery

- Retrieve the tutorial's original public Kaggle dataset.
- Preserve the raw CSV without modifying it.
- Inspect its rows, columns, inferred types, missing values, numeric summaries and observation dates.
- Use the observed data to design a SQL Server schema in the next milestone.

## Dataset

Source: [Logistics and supply chain dataset](https://www.kaggle.com/datasets/datasetengineer/logistics-and-supply-chain-dataset).

Expected file: `dynamic_supply_chain_logistics_dataset.csv`.

The tutorial's dataset page identifies its license as CC0. Verify the current listing and dataset version when downloading. The raw CSV is deliberately not committed; the download script retrieves it from the original source.

## Getting started (Windows PowerShell)

From your development folder:

```powershell
git clone https://github.com/HaneenDahbour/cold-chain-logistics-fde.git
cd cold-chain-logistics-fde
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/download_data.py
.\.venv\Scripts\python.exe scripts/explore_data.py
```

If Kaggle requires authentication, follow its official sign-in instructions or download the CSV from the dataset page manually, then place it in `data/raw/`. Never commit a Kaggle API token.

Run the tests:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Project layout

```text
data/raw/       Original CSV (ignored by Git)
notebooks/      Exploratory notebooks
scripts/        Data download and inspection utilities
tests/          Automated tests
```

## Learning roadmap

- [x] Initialize project structure.
- [ ] Download and verify the original CSV.
- [ ] Profile and understand the dataset.
- [ ] Model and ingest data into Microsoft SQL Server 2022.
- [ ] Configure database permissions and agent tools.
- [ ] Implement SOP retrieval, LangGraph and the application.
- [ ] Add audit logs, CI/CD and cloud deployment.

Cloud services have not been provisioned. For local development, SQL Server Developer Edition is one option; evaluate AWS/Azure free-tier eligibility before deploying.

Learning reference: [Krish Naik — Complete End To End AI Forward Deployed Engineer Project Implementation](https://www.youtube.com/watch?v=FSZhPDzESPU).
