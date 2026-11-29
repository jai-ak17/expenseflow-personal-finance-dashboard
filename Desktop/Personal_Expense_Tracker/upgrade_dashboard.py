from pathlib import Path

path = Path("app.py")
code = path.read_text(encoding="utf-8")

premium_css = r"""
/* ===== EXPENSEFLOW PREMIUM DASHBOARD V3 ===== */

:root {
    --ef-green: #07966A;
    --ef-dark: #102D35;
    --ef-text: #17352E;
    --ef-muted: #82978E;
    --ef-border: #E1ECE6;
    --ef-surface: #FFFFFF;
}

.main .block-container {
    max-width: 1500px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

/* Smooth page entrance */
@keyframes ef-page-enter {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Floating card entrance */
@keyframes ef-card-enter {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Subtle live indicator */
@keyframes ef-pulse {
    0%, 100% {
        box-shadow: 0 0 0 0 rgba(7,150,106,.25);
    }
    50% {
        box-shadow: 0 0 0 6px rgba(7,150,106,0);
    }
}

.main [data-testid="stVerticalBlock"] {
    animation: ef-page-enter .45s ease both;
}

/* KPI metric cards */
.main [data-testid="stMetric"] {
    background: var(--ef-surface);
    border: 1px solid var(--ef-border);
    border-radius: 17px;
    padding: 20px 19px;
    min-height: 135px;
    box-shadow: 0 5px 18px rgba(24,65,48,.035);
    animation: ef-card-enter .55s ease both;
    transition:
        transform .25s ease,
        box-shadow .25s ease,
        border-color .25s ease;
}

.main [data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: rgba(7,150,106,.35);
    box-shadow: 0 13px 30px rgba(24,65,48,.10);
}

.main [data-testid="stMetricLabel"] {
    color: #71877D !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

.main [data-testid="stMetricValue"] {
    color: var(--ef-dark) !important;
    font-weight: 800 !important;
    letter-spacing: -.7px;
}

.main [data-testid="stMetricDelta"] {
    font-size: 12px !important;
}

/* Chart containers */
.main [data-testid="stPlotlyChart"],
.main [data-testid="stArrowVegaLiteChart"],
.main [data-testid="stVegaLiteChart"] {
    background: #FFFFFF;
    border: 1px solid var(--ef-border);
    border-radius: 16px;
    padding: 9px;
    overflow: hidden;
    box-shadow: 0 5px 18px rgba(24,65,48,.035);
    transition:
        transform .25s ease,
        box-shadow .25s ease;
}

.main [data-testid="stPlotlyChart"]:hover,
.main [data-testid="stArrowVegaLiteChart"]:hover,
.main [data-testid="stVegaLiteChart"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 25px rgba(24,65,48,.08);
}

/* Section headings */
.main h1 {
    color: #12372F !important;
    font-weight: 800 !important;
    letter-spacing: -1.1px;
}

.main h2, .main h3 {
    color: #173B32 !important;
    font-weight: 750 !important;
    letter-spacing: -.35px;
}

/* Tables - light premium theme */
.main [data-testid="stTable"] {
    background: #FFFFFF !important;
    border: 1px solid var(--ef-border);
    border-radius: 13px;
    overflow: hidden;
}

.main [data-testid="stTable"] table {
    background: #FFFFFF !important;
    border-collapse: collapse;
    width: 100%;
}

.main [data-testid="stTable"] thead tr th {
    background: #F0F7F3 !important;
    color: #31594A !important;
    font-weight: 700 !important;
    border-bottom: 1px solid #DFEAE3 !important;
    padding: 13px !important;
}

.main [data-testid="stTable"] tbody tr td {
    background: #FFFFFF !important;
    color: #29463C !important;
    border-bottom: 1px solid #EDF2EF !important;
    padding: 12px !important;
}

.main [data-testid="stTable"] tbody tr:hover td {
    background: #F2FAF6 !important;
}

/* Streamlit dataframe wrapper */
.main [data-testid="stDataFrame"] {
    border: 1px solid var(--ef-border);
    border-radius: 13px;
    overflow: hidden;
    background: #FFFFFF;
    box-shadow: 0 4px 14px rgba(24,65,48,.035);
}

/* Buttons */
.main .stButton > button {
    border-radius: 10px;
    font-weight: 650;
    transition: all .2s ease;
}

.main .stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(7,150,106,.14);
}

/* Inputs */
.main input, .main textarea, .main [data-baseweb="select"] {
    border-radius: 9px !important;
}

/* Dividers */
.main hr {
    border-color: #E2ECE6;
    margin-top: 22px;
    margin-bottom: 22px;
}

/* Responsive layout */
@media (max-width: 900px) {
    .main .block-container {
        padding: 1.2rem 1rem 2rem;
    }

    .main [data-testid="stMetric"] {
        padding: 14px;
        min-height: 110px;
    }
}

/* Accessibility: respect reduced motion */
@media (prefers-reduced-motion: reduce) {
    .main *,
    .main *::before,
    .main *::after {
        animation: none !important;
        transition: none !important;
        scroll-behavior: auto !important;
    }
}
"""

if "</style>" not in code:
    raise RuntimeError("Could not find existing style block. No changes made.")

if "EXPENSEFLOW PREMIUM DASHBOARD V3" in code:
    raise RuntimeError("V3 styling already exists. Not inserting twice.")

code = code.replace("</style>", premium_css + "\n</style>", 1)

path.write_text(code, encoding="utf-8")

print("ExpenseFlow Premium Dashboard V3 installed!")
