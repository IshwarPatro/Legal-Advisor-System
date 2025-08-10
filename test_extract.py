# test_extract.py

from contracts.extract_text import (
    load_judgments_csv,
    extract_texts_from_linked_pdfs
)

pdf_folder = "contracts/pdfs"
csv_path = "contracts/judgments.csv"

# Step 1: Load metadata
judgments_df = load_judgments_csv(csv_path, nrows=500)
print("✅ Top Rows from CSV:\n", judgments_df.head(), "\n")

# Step 2: Extract PDF text linked to CSV
pdf_texts = extract_texts_from_linked_pdfs(pdf_folder, judgments_df)

# Step 3: Preview results
if pdf_texts:
    first_file = list(pdf_texts.keys())[0]
    print(f"\n--- Text extracted from: {first_file} ---")
    print(pdf_texts[first_file][:1000])
else:
    print("❌ No matching PDF texts extracted — check filenames and folder.")
