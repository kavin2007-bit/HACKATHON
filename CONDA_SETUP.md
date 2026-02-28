# Conda / Anaconda Navigator Setup

This project supports creating an isolated Conda environment optimized for development.

Two options are provided:

1) Command-line (recommended)

- From the project root run (Windows PowerShell):

```powershell
cd d:\AMD\adaptive-edu-ai
scripts\create_conda_env.bat
```

- On macOS / Linux:

```bash
cd /path/to/adaptive-edu-ai
bash scripts/create_conda_env.sh
```

These scripts will:
- create a Conda environment named `adaptive-edu-ai` using `environment.yml`;
- activate it and install the pinned pip packages from `requirements_fixed.txt`.

2) Anaconda Navigator (GUI)

- Open Anaconda Navigator.
- Go to the `Environments` tab on the left.
- Click `Create` to make a new environment or click the gear/Import icon (depending on your Navigator version) to import from `environment.yml`.
  - If importing is not available, create an environment with Python 3.11, then use the terminal to install with pip as shown below.
- After creating/importing, open a terminal (Anaconda Prompt / Navigator terminal) and run:

```bash
conda activate adaptive-edu-ai
pip install -r requirements_fixed.txt
```

Notes
- `0.0.0.0` is a listen address; when testing in a browser use `http://localhost:8000` or `http://127.0.0.1:8000`.
- If port `8000` is in use, set `PORT` environment variable or change the port in `backend/config.py`.

Troubleshooting
- If you see errors creating the environment, try updating with:

```bash
conda env update -f environment.yml
```

- For Mac/Linux, ensure you run `source $(conda info --base)/etc/profile.d/conda.sh` before `conda activate` in scripts.

If you want, I can also add an Anaconda Navigator export file, or wire `conda` actions into the `start` scripts. Which would you prefer?