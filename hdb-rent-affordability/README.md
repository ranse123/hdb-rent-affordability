# Rent Check SG: Can a young renter afford to live here?

Rents in Singapore have climbed a lot since 2021. HDB had **58,698 flats being rented out** as at 31 March 2026, and URA reports private rents rose **1.9% in 2025** and another **1.3% in Q3 2026**. We wanted to know what that actually means for someone aged **25-29** who is just starting out and needs a place to rent.

We built a **rent-to-income affordability** measure for every HDB town, compared HDB with private condos, checked how much living near an MRT adds to the rent, and put it all in a Streamlit dashboard where you can plug in your own job or salary.

---

## Key findings (short version)

| | |
|---|---|
| 💸 **Budget** | Median gross wage at age 25-29 (MOM 2025) is **$4,030**. After CPF that's **$3,224** take-home, so 30% = **$967/month** for rent. |
| 🏠 **A room** | The estimated median room rent is **$1,067-$1,600** depending on town. That's **33-50% of take-home**, so above the 30% line in **all 27 towns**. |
| 🏢 **A whole flat** | Renting a whole 3-room flat alone takes **78% to over 100%** of take-home pay. Even split between two people it's still **39-51%** each. |
| 👥 **Who can afford it** | Only **16% (Central) to 46% (Bukit Panjang / Choa Chu Kang)** of 25-29 year olds earn enough to rent a room within the 30% rule. |
| 📈 **Rent vs pay** | From 2010 to 2025 HDB 4-room rents rose **+79%**, while young workers' median income rose **+55%**. Nearly all of that gap opened up after 2021. |
| 🚇 **MRT** | In the same town, for the same flat type and quarter, blocks **< 400 m** from an MRT exit rent for **~6% more** than blocks over 1.2 km away. |
| 🏙️ **Private** | A room in a suburban (OCR) condo is around **$1,500** (47% of take-home), and a 1-bedroom unit is **$2,300+**. |

Full details are in `notebooks/03_analysis.ipynb` and in our write-up.

---

## Folder structure

```
hdb-rent-affordability/
├── app.py                         # Streamlit dashboard
├── requirements.txt
├── README.md
├── data/
│   ├── raw/                       # original downloaded files (not edited)
│   ├── external/
│   │   └── hdb_block_coords.csv   # block lat/lon extracted from NUS HDB3D (see notebook 02)
│   └── clean/                     # cleaned outputs from notebooks 01 + 02
│       └── dashboard/             # small summary tables the app reads (from notebook 03)
├── notebooks/
│   ├── 01_data_cleaning.ipynb     # load, inspect, clean and save every dataset
│   ├── 02_mrt_distance.ipynb      # block coordinates + distance to nearest MRT exit
│   └── 03_analysis.ipynb          # affordability analysis, charts, findings
└── figures/                       # charts saved by notebook 03 (used in the slides)
```

---

## How to run it

We used **Python 3.11+** and **VS Code** (with the Python and Jupyter extensions).

### 1. Set up the environment

```bash
# from the project folder
python -m venv .venv

# Windows
.venv\Scripts\activate
# Mac / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

In VS Code, open the folder, then pick the `.venv` interpreter as the notebook kernel (top-right of the notebook).

### 2. Run the notebooks (in order)

Open each notebook in `notebooks/` and click **Run All**:

1. `01_data_cleaning.ipynb` → writes cleaned CSVs to `data/clean/`
2. `02_mrt_distance.ipynb` → writes `data/clean/hdb_blocks_mrt.csv`
3. `03_analysis.ipynb` → writes charts to `figures/` and dashboard tables to `data/clean/dashboard/`

The cleaned data and outputs are already included, so you can skip straight to the dashboard if you just want to see it.

> **Note on notebook 02:** block coordinates come from the NUS Urban Analytics Lab HDB3D dataset. The small extracted file
> `data/external/hdb_block_coords.csv` is included, so nothing is downloaded. If you delete it, the notebook will download
> the original (~90 MB) once and rebuild it. There is also an optional OneMap API top-up (`USE_ONEMAP = True`) for blocks
> that are newer than HDB3D.

### 3. Launch the dashboard

```bash
streamlit run app.py
```

It opens at `http://localhost:8501`. In the sidebar you can:
- choose the income (median of all jobs, a specific job from the MOM table, or your own salary)
- change the take-home % and the "max share on rent" rule
- switch between renting a room, a whole flat alone, or sharing a flat with one other person

Tabs: **Towns** (ranking), **Map** (every rented block, coloured by rent or MRT distance), **Trends**, **Who can afford it**,
**MRT effect**, **Private condos**, **Method & data**.

The map tab works offline in its default **Simple** view; the optional **Street map** background needs internet.

### Troubleshooting

These are the problems we ran into (mostly on Windows) and how we fixed them.

**"Python was not found; run without arguments to install from the Microsoft Store"**
- Try the Python launcher instead: `py -m venv .venv`
- If that doesn't work either, install Python 3.12 from [python.org](https://www.python.org/downloads/) and tick **"Add python.exe to PATH"** on the first screen of the installer.
- Windows sometimes sends `python` to the Microsoft Store. Turn that off in **Settings → Apps → Advanced app settings → App execution aliases** by switching off `python.exe` and `python3.exe`.
- Close and reopen VS Code (or the terminal) after installing, then check with `python --version`.

**PowerShell: "running scripts is disabled on this system" when activating the venv**

Run this once in the VS Code terminal, then activate again:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.venv\Scripts\activate
```
Or switch the terminal to **Command Prompt** (the `+ ˅` dropdown in the terminal panel) and run `.venv\Scripts\activate.bat`.

**The notebook kernel doesn't show `.venv`**
- Make sure you opened the **project folder** in VS Code (File → Open Folder), not just the notebook file.
- `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the one in `.venv`. Then use **Select Kernel** (top right of the notebook) → Python Environments → `.venv`.
- If it still asks for `ipykernel`, activate the venv and run `pip install ipykernel`, then reload the window (`Ctrl+Shift+P` → **Developer: Reload Window**).

**"streamlit is not recognized" / "command not found: streamlit"**
- The venv isn't active. Activate it first (you should see `(.venv)` at the start of the terminal line), then run `streamlit run app.py`.
- Or skip activation and run `python -m streamlit run app.py`.

**`ModuleNotFoundError` (e.g. no module named `statsmodels` or `pyproj`)**
- The packages went into a different Python. Activate the venv and run `pip install -r requirements.txt` again, and check the notebook kernel is the `.venv` one.

**`FileNotFoundError` in a notebook**
- Run the notebooks in order (01 → 02 → 03), since each one uses the files the previous one saved. The notebooks check for this and tell you which file is missing.
- Make sure the raw files in `data/raw/` keep the same names as listed in notebook 01.

**The map tab is blank (grey box, no dots)**
- The map has two backgrounds. **Simple** (the default) draws the blocks and MRT stations without any map tiles, so it works offline and on any network.
- **Street map** loads OpenStreetMap tiles and needs WebGL. If it stays blank, the network (e.g. school or office Wi-Fi) is blocking the tiles, or the browser has hardware acceleration turned off. Switch back to Simple, or try Chrome with hardware acceleration on.

**The dashboard says "Dashboard data not found"**
- Run `03_analysis.ipynb` once. It creates the tables in `data/clean/dashboard/` that the app reads.

---

## Method in brief

| Step | What we did |
|---|---|
| Young renter | Age 25-29 |
| Income | MOM Occupational Wages 2025 **Table 3**: median gross wage for age 25-29, by occupation |
| Take-home | Gross × 0.8 (20% employee CPF) |
| Affordable | Rent ≤ 30% of take-home |
| Rent | Median of HDB rental approvals over the latest 12 months (Dec 2025 – Nov 2026) |
| Room rent | Whole-flat rent ÷ number of bedrooms (estimate, since there is no official room rent data) |
| Share who can afford | SingStat 2025 income bands for employed residents aged 25-29 |
| MRT effect | OLS: log(rent) ~ distance band + flat type + town + quarter |
| Private | URA median $psf (2025 Q4) × assumed unit size (500 sq ft 1-bed, 1,000 sq ft 3-bed shared by 3) |

## Limitations

- Room rent is **estimated** from whole-flat rent; real room rents (and master vs common room) may differ.
- HDB data only covers whole-flat rentals approved by HDB, not rooms rented out by owners living in the flat.
- MOM's occupation medians aren't weighted by how many people are in each job; SingStat is used as a cross-check.
- MRT distance is straight-line to the nearest exit, not walking distance or commute time.
- Block coordinates come from a 2019 dataset; newer blocks are placed at the nearest block on the same street (or the town centre for Tengah).
- Private rents use assumed unit sizes because URA only publishes $psf.

## Future work

- Real commute time to work hubs (CBD, one-north, Jurong) using OneMap routing
- Housing supply pipeline (new BTO completions, condo completions) to forecast rent pressure
- Real room rent data (e.g. listings) to replace the flat ÷ bedrooms estimate
- Live API refresh in the dashboard instead of the cached CSVs
- Full URA condo rent history (not just 2025 Q4) to track private affordability over time

## Data sources

HDB, LTA and SingStat data via data.gov.sg; URA; MOM Manpower Research & Statistics Department; NUS Urban Analytics Lab (HDB3D).
Our dataset declaration (submitted with the project) lists every dataset with its link, access date and licence.
