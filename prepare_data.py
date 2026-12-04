import pandas as pd
import glob
import os

# Change this to the exact path of your unzipped Kaggle folder if needed
base_path = "." 

# 1. Load the manifest (Audit Table)
manifest = pd.read_parquet(os.path.join(base_path, "filing_index_history_manifest.parquet"))
manifest.to_csv("manifest.csv", index=False)

# 2. Combine all quarterly filing_index files
filing_files = glob.glob(os.path.join(base_path, "filing_index_history", "**", "*.parquet"), recursive=True)
filing_index = pd.concat([pd.read_parquet(f) for f in filing_files], ignore_index=True)
filing_index.to_csv("filing_index.csv", index=False)

# 3. Combine all quarterly company_filing_edges files
edge_files = glob.glob(os.path.join(base_path, "edges_company_filing_history", "**", "*.parquet"), recursive=True)
company_edges = pd.concat([pd.read_parquet(f) for f in edge_files], ignore_index=True)
company_edges.to_csv("company_filing_edges.csv", index=False)

# Print summary to share back
for name, df in [("manifest", manifest), ("filing_index", filing_index), ("company_edges", company_edges)]:
    print(f"\n=== {name} ({len(df)} rows) ===")
    print("Columns:", list(df.columns))
    print(df.head(2))
    