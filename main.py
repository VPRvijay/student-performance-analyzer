"""Run all analysis deliverables from the folder containing the source CSV files."""
from pathlib import Path
from loader import safe_load
from analysis import clean_data, make_summary, export_data
from charts import make_dashboard

def main():
    source = Path(__file__).resolve().parent
    raw, departments = safe_load(source)
    if raw is None: return
    clean, audit = clean_data(raw)
    # Required department merge, validated as a many-to-one lookup.
    merged = clean.merge(departments, on="Department", how="left", validate="many_to_one")
    summary = make_summary(clean, audit)
    export_data(merged, summary, source)
    make_dashboard(clean, source / "dashboard.png")
    print("Wrote cleaned_students.csv, summary.json, and dashboard.png")

if __name__ == "__main__": main()
