from pathlib import Path
import re

path = Path("app.py")
code = path.read_text(encoding="utf-8")

pattern = r"st\.dataframe\(\s*transactions_df\s*(?:,[^)]*)?\)"

replacement = """st.dataframe(
    transactions_df,
    use_container_width=True,
    hide_index=True,
    column_config=None
)"""

updated, count = re.subn(pattern, replacement, code, count=1)

if count == 0:
    print("No matching transactions_df dataframe call found.")
else:
    path.write_text(updated, encoding="utf-8")
    print("Transaction table updated successfully!")

