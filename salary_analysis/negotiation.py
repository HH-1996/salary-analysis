"""Create a local worksheet and notebook for a salary negotiation."""

import argparse

from .files import LOCAL, ROOT

NOTEBOOK = "02_salary_negotiation.ipynb"
COMPARISON_FIELDS = (
    "kind", "role", "location", "seniority", "scope", "date", "source", "closest",
    "monthly_base_low_eur", "monthly_base_high_eur", "guaranteed_extra_annual_eur",
    "variable_pay", "on_call", "mobility", "vouchers", "pension",
)
SETTINGS = """\
role:
ask_monthly_eur:
# Add two or three concrete examples of your responsibilities or results.
impact: []

pay_scale:
  joint_committee:
  grade:
  gross_monthly_eur:
  effective_date:
  source:

wage_index_sections: [J, M]
wage_index_base_year: 2022
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()

    worksheet = LOCAL / "negotiation"
    notebook = LOCAL / "notebooks" / NOTEBOOK
    worksheet.mkdir(parents=True, exist_ok=True)
    notebook.parent.mkdir(parents=True, exist_ok=True)

    files = {
        worksheet / "comparables.csv": ",".join(COMPARISON_FIELDS) + "\n",
        worksheet / "settings.yaml": SETTINGS,
        notebook: (ROOT / "notebooks" / NOTEBOOK).read_text(encoding="utf-8"),
    }
    for path, content in files.items():
        try:
            with path.open("x", encoding="utf-8") as file:
                file.write(content)
        except FileExistsError:
            pass
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
