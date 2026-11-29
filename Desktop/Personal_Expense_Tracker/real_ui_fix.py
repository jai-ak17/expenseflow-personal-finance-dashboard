from pathlib import Path
import re

path = Path("app.py")
code = path.read_text(encoding="utf-8")

css = r"""
/* ===== EXPENSEFLOW REAL COMPONENT UPGRADE ===== */

:root {
    --premium-green: #07966A;
    --premium-dark: #10352D;
    --premium-border: #E1ECE5;
}

/* Custom KPI cards - actual app components */
.main .metric-card {
    position: relative;
    background: linear-gradient(145deg,#FFFFFF,#F9FCFA);
    border: 1px solid var(--premium-border);
    border-radius: 18px;
    padding: 23px 21px;
    min-height: 148px;
    box-shadow: 0 5px 18px rgba(19,65,45,.045);
    overflow: hidden;
    animation: premium-enter .55s ease both;
    transition: transform .25s ease,
                box-shadow .25s ease,
                border-color .25s ease;
}

.main .metric-card::after {
    content: "";
    position: absolute;
    top: 0;
    left: 18px;
    right: 18px;
    height: 3px;
    border-radius: 0 0 5px 5px;
    background: linear-gradient(90deg,#07966A,#72DAB0);
    opacity: .8;
}

.main .metric-card:hover {
    transform: translateY(-6px);
    border-color: #A9DCC3;
    box-shadow: 0 15px 32px rgba(19,65,45,.11);
}

.main .metric-icon {
    width: 45px;
    height: 45px;
    border-radius: 13px;
    background: linear-gradient(145deg,#E8F8EF,#DDF2E7);
    box-shadow: inset 0 1px 3px rgba(255,255,255,.9);
}

.main .metric-title {
    color: #71877B;
    font-weight: 650;
    letter-spacing: .1px;
}

.main .metric-value {
    color: #103B30;
    font-size: 29px;
    font-weight: 800;
    letter-spacing: -1px;
}

.main .metric-note {
    color: #8A9D92;
}

/* Section heading cards */
.main .section-card {
    background: #FFFFFF;
    border: 1px solid var(--premium-border);
    border-radius: 17px;
    padding: 21px 22px;
    box-shadow: 0 4px 16px rgba(19,65,45,.035);
    transition: border-color .2s ease,
                box-shadow .2s ease;
}

.main .section-card:hover {
    border-color: #C4E3D1;
    box-shadow: 0 8px 22px rgba(19,65,45,.065);
}

.main .section-title {
    color: #173B30;
    font-size: 18px;
    font-weight: 750;
}

.main .section-caption {
    color: #8A9D92;
    font-size: 12px;
}

/* Actual Matplotlib chart output */
.main [data-testid="stImage"] {
    background: #FFFFFF !important;
    border: 1px solid var(--premium-border);
    border-radius: 16px;
    padding: 9px;
    overflow: hidden;
    box-shadow: 0 5px 17px rgba(19,65,45,.045);
    transition: transform .25s ease,
                box-shadow .25s ease;
}

.main [data-testid="stImage"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 25px rgba(19,65,45,.09);
}

.main [data-testid="stImage"] img {
    border-radius: 10px;
}

/* Recent transaction table */
.main [data-testid="stTable"] {
    background: #FFFFFF !important;
    border: 1px solid var(--premium-border);
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 5px 18px rgba(19,65,45,.04);
}

.main [data-testid="stTable"] table {
    width: 100%;
    background: #FFFFFF !important;
    border-collapse: collapse;
}

.main [data-testid="stTable"] thead th {
    background: #EFF7F2 !important;
    color: #315C49 !important;
    font-weight: 750 !important;
    padding: 14px !important;
    border-bottom: 1px solid #DDEBE2 !important;
}

.main [data-testid="stTable"] tbody td {
    background: #FFFFFF !important;
    color: #29473B !important;
    padding: 13px !important;
    border-bottom: 1px solid #EDF2EE !important;
}

.main [data-testid="stTable"] tbody tr:hover td {
    background: #F2FAF5 !important;
}

/* Better dashboard spacing */
.main .block-container {
    padding-top: 2.3rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

.main .page-heading {
    color: #123B30;
    letter-spacing: -1.2px;
}

.main .page-subtitle {
    margin-bottom: 27px;
}

/* Buttons */
.main div.stButton > button,
.main div.stFormSubmitButton > button {
    border-radius: 10px;
    transition: all .2s ease;
}

.main div.stButton > button:hover,
.main div.stFormSubmitButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(7,150,106,.18);
}

/* Entrance animation */
@keyframes premium-enter {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 900px) {
    .main .metric-card {
        padding: 17px;
        min-height: 130px;
    }
}

@media (prefers-reduced-motion: reduce) {
    .main *, .main *::before, .main *::after {
        animation: none !important;
        transition: none !important;
    }
}
"""

marker = "EXPENSEFLOW REAL COMPONENT UPGRADE"

if marker not in code:
    if "</style>" not in code:
        raise RuntimeError("CSS style block not found.")
    code = code.replace("</style>", css + "\n</style>", 1)

# Replace dark interactive tables with light static tables.
# The dashboard and transaction history data remain unchanged.
code, table_count = re.subn(
    r"st\.dataframe\(\s*(recent|display)\s*,[\s\S]*?\)",
    lambda m: f"st.table({m.group(1)})",
    code
)

path.write_text(code, encoding="utf-8")

print("Premium component styling added.")
print(f"Transaction table calls updated: {table_count}")

