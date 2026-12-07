# Belgian salary analysis

Download public earnings statistics with Python and explore them in Jupyter. The starter notebook covers Belgian gross monthly earnings, occupation and industry benchmarks, and regional full-time wages.

## Run the benchmark

From the repository root, create a Python environment (Python 3.11 or newer).

```sh
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, use `py -m venv venv` and `.\venv\Scripts\Activate.ps1`. The remaining Python commands are the same.

Enable the repository's commit check on your clone.

```sh
git config --local core.hooksPath .githooks
```

Download the inputs and open a local copy of the notebook. Run the download commands again when you want to refresh the files. Once downloaded, the notebook can run offline.

```sh
python -m salary_analysis.eurostat monthly_earnings monthly_earnings_median monthly_earnings_first_decile monthly_earnings_ninth_decile occupational_earnings
python -m salary_analysis.statbel
mkdir -p local/notebooks
cp -n notebooks/01_belgian_salary_benchmark.ipynb local/notebooks/
python -m jupyterlab local/notebooks
```

On Windows, create `local/notebooks/` and copy the notebook there using File Explorer. Keep your existing local copy when refreshing the data.

Open `01_belgian_salary_benchmark.ipynb` and choose **Run → Run All Cells**.

## Prepare for a salary negotiation

From the repository root, initialize the local worksheet and download the annual Belgian wage index.

```sh
python -m salary_analysis.negotiation
python -m salary_analysis.eurostat annual_labour_cost_index
python -m jupyterlab local
```

The setup command creates missing files and preserves your edits when rerun.

1. Fill in `local/negotiation/comparables.csv` with your current package and any comparable offers, vacancies, or recruiter figures. Use `current`, `offer`, `vacancy`, or `recruiter` in the `kind` column. Record the date as `YYYY-MM-DD` and note responsibilities, weekly hours, and source. Mark your closest matches with `yes` in the `closest` column. For role-specific comparisons, start with dated offers or advertised pay and use salary guides as a second reference. [Example Network Engineer guide for Ghent](https://www.roberthalf.com/be/en/job-details/network-engineer/ghent)
2. Record gross monthly base as plain euro amounts. For a single salary, fill only `monthly_base_low_eur`. Fill `guaranteed_extra_annual_eur` with guaranteed cash beyond twelve months of base, such as a confirmed end-of-year premium or holiday pay. Use zero when there is no extra payment and leave the field blank when the amount is unknown. Use the other columns for bonus, on-call, mobility, vouchers, and pension terms.
3. Edit `local/negotiation/settings.yaml` with your proposed monthly base and two or three examples of scope or impact. If relevant, add the confirmed joint committee, grade, applicable gross monthly minimum, effective date, and source. The wage index defaults to Belgian NACE sections J and M with 2022 as the baseline. [Belgian minimum wage scales](https://emploi.belgique.be/fr/themes/remuneration/salaires-minimums-par-sous-commission-paritaire)
4. Open `local/notebooks/02_salary_negotiation.ipynb` and run all cells. The brief appears in the notebook and is saved as `local/exports/negotiation_brief.md`. The sector trend uses the most recent available year in the downloaded annual index. The requested salary comes from your settings.

## Data and Git

Downloads live in `local/data/<source>/raw/`. The prepared CSVs are one directory up and include the source URL and UTC retrieval timestamp. Eurostat uses the dataset code and query filters in the source URL and preserves observation flags in the CSV. Blank values with flags mean the source supplied a status without an earnings value. Each refresh replaces the previous files for that query.

Keep working notebooks, exports, and personal configs under `local/`, which Git ignores. Commit cleared notebook templates under `notebooks/`. The local commit check also rejects force-staged files in `local/` and staged notebooks containing outputs, execution counts, widget state, or attachments. Hooks must be enabled per clone and can be bypassed.

## Change the benchmark or add a source

- Use `python -m salary_analysis.eurostat --help` to see the aliases in `config/eurostat.yaml`. The starter notebook uses the five aliases in the quickstart. Check the dimensions, units, and population when trying another query.
- To try a different benchmark, copy `config/isco.yaml` and `config/nace.yaml` into `local/config/` and edit the copies. The notebook reads the occupation code and benchmark groups from ISCO and the preferred Eurostat industry codes from NACE. In the 2022 Belgian occupation table, the example four-digit ICT codes resolve to the one-digit Professionals group. The example industry divisions resolve to their published sections. Treat these as broad benchmarks.
- Statbel adds a regional breakdown for full-time employees. Compare figures across sources only after checking the population, period, and earnings definition. [Eurostat SES methodology](https://ec.europa.eu/eurostat/cache/metadata/en/earn_ses2022_esms.htm) · [Statbel regional wage table](https://bestat.statbel.fgov.be/bestat/api/views/a7a748a8-15aa-439e-8664-f024950728d7/result/PDF)
- For another source, add a small download module that keeps the original response and writes an analysis-ready table under `local/data/`. Record the dataset and its coverage when using it in a notebook.
