import sys
import os
import json
from pathlib import Path
from datetime import date

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
BUDGET_FILE = DATA_DIR / "budgets.json"

os.chdir(ROOT)
sys.path.insert(0, str(DATA_DIR))

from models import Expense, Income
from storage import save_transaction, load_transactions
from budget import BudgetAdvisor

st.set_page_config(
    page_title="ExpenseFlow | Finance Dashboard",
    page_icon="💚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- DESIGN SYSTEM ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #0D2530;
    --green: #009B68;
    --mint: #F1F7F4;
    --text: #19332A;
    --muted: #82958B;
    --border: #E3ECE6;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--mint);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: var(--navy);
    border-right: 1px solid #203C43;
}

[data-testid="stSidebar"] * {
    color: #EAF5EF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 12px;
    border-radius: 9px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #183D3B;
}

[data-testid="stSidebar"] hr {
    border-color: #34504D;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: var(--text) !important;
    letter-spacing: -0.6px;
}

p, label {
    color: #61766B;
}

.small-label {
    font-size: 12px;
    font-weight: 700;
    color: #82958B;
    text-transform: uppercase;
    letter-spacing: 1.2px;
}

.page-heading {
    font-size: 32px;
    font-weight: 800;
    color: #19332A;
    margin: 5px 0;
}

.page-subtitle {
    color: #82958B;
    font-size: 14px;
    margin-bottom: 24px;
}

.metric-card {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 22px;
    min-height: 142px;
    box-shadow: 0 5px 18px rgba(25, 51, 42, 0.035);
}

.metric-top {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 16px;
}

.metric-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    background: #E8F7EF;
}

.metric-title {
    color: #82958B;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    font-size: 27px;
    font-weight: 800;
    color: #19332A;
    letter-spacing: -1px;
}

.metric-note {
    font-size: 12px;
    color: #91A198;
    margin-top: 5px;
}

.section-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 22px;
    box-shadow: 0 5px 18px rgba(25, 51, 42, 0.035);
}

.section-title {
    font-size: 17px;
    font-weight: 700;
    color: #19332A;
    margin-bottom: 5px;
}

.section-caption {
    font-size: 12px;
    color: #82958B;
    margin-bottom: 18px;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: #009B68;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 700;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #007D55;
    color: white;
    border: none;
}

div[data-baseweb="input"] input,
div[data-baseweb="select"] {
    border-radius: 9px;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 15px;
}

hr {
    border-color: var(--border);
}

footer {
    visibility: hidden;
}



/* ===== EXPENSEFLOW SIDEBAR V2 ===== */

section[data-testid="stSidebar"] {
    width: 260px !important;
    min-width: 260px !important;
}

section[data-testid="stSidebar"] > div {
    width: 260px !important;
    min-width: 260px !important;
    background: linear-gradient(180deg,#0B202A,#102D35) !important;
    padding: 20px 15px 18px !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    line-height: 1.4;
}

[data-testid="stSidebar"] .brand-header {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 5px 2px 25px;
}

[data-testid="stSidebar"] .brand-emblem {
    width: 46px;
    height: 46px;
    flex: 0 0 46px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 13px;
    background: linear-gradient(145deg,#16D69A,#007A55);
    border: 1px solid rgba(190,255,220,.55);
    box-shadow:
        inset 1px 1px 4px rgba(255,255,255,.3),
        inset -2px -3px 5px rgba(0,50,35,.35),
        0 4px 13px rgba(0,190,125,.17);
}

[data-testid="stSidebar"] .brand-name {
    color: #F1FAF5;
    font-size: 19px;
    font-weight: 800;
    letter-spacing: -.5px;
}

[data-testid="stSidebar"] .brand-subtitle {
    color: #83B7A2;
    font-size: 8px;
    font-weight: 700;
    letter-spacing: 1.8px;
    margin-top: 3px;
}

[data-testid="stSidebar"] .workspace-label {
    color: #80A99A;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.7px;
    padding: 0 9px 10px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] {
    margin: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    display: none !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {
    gap: 5px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label {
    display: flex !important;
    align-items: center !important;
    min-height: 41px !important;
    width: 100% !important;
    padding: 7px 10px !important;
    margin: 0 !important;
    border: 1px solid transparent;
    border-radius: 9px;
    background: transparent;
    transition: background .18s ease, border-color .18s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label:hover {
    background: rgba(255,255,255,.07);
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(100deg,#087D59,#07966A);
    border-color: rgba(115,255,190,.25);
    box-shadow: 0 3px 10px rgba(0,140,90,.15);
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #E6F2EC !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] input {
    accent-color: #65E8AD;
}

[data-testid="stSidebar"] .sidebar-divider {
    height: 1px;
    background: rgba(180,220,200,.17);
    margin: 24px 2px 17px;
}

[data-testid="stSidebar"] .project-card {
    background: linear-gradient(135deg,#173C3A,#15332F);
    border: 1px solid rgba(160,220,190,.10);
    border-radius: 11px;
    padding: 13px 12px;
}

[data-testid="stSidebar"] .project-title {
    color: #F1FAF5;
    font-size: 13px;
    font-weight: 700;
}

[data-testid="stSidebar"] .project-caption {
    color: #9ABCAF;
    font-size: 10px;
    margin-top: 4px;
}

[data-testid="stSidebar"] .sidebar-footer {
    color: #789D8E;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: .7px;
    margin-top: 15px;
}

@media (max-width: 700px) {
    section[data-testid="stSidebar"] > div {
        padding: 16px 12px !important;
    }
}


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


/* EXPENSEFLOW LIVE ANIMATION PACK */

/* Smooth entrance */
@keyframes efRise {
    0% {
        opacity: 0;
        transform: translateY(24px);
        filter: blur(3px);
    }
    100% {
        opacity: 1;
        transform: translateY(0);
        filter: blur(0);
    }
}

@keyframes efFade {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes efSlide {
    from {
        opacity: 0;
        transform: translateX(-16px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

/* Dashboard heading */
.main h1 {
    animation: efRise .8s cubic-bezier(.2,.8,.2,1) both;
}

.main h2 {
    animation: efRise .7s ease both;
    animation-delay: .12s;
}

.main h3 {
    animation: efFade .7s ease both;
    animation-delay: .18s;
}

/* KPI cards */
.main .metric-card {
    animation: efRise .8s cubic-bezier(.2,.8,.2,1) both;
}

.main [data-testid="stHorizontalBlock"]:has(.metric-card)
[data-testid="column"]:nth-child(1) .metric-card {
    animation-delay: .12s;
}

.main [data-testid="stHorizontalBlock"]:has(.metric-card)
[data-testid="column"]:nth-child(2) .metric-card {
    animation-delay: .24s;
}

.main [data-testid="stHorizontalBlock"]:has(.metric-card)
[data-testid="column"]:nth-child(3) .metric-card {
    animation-delay: .36s;
}

.main [data-testid="stHorizontalBlock"]:has(.metric-card)
[data-testid="column"]:nth-child(4) .metric-card {
    animation-delay: .48s;
}

/* Cards hover */
.main .metric-card,
.main .section-card {
    transition:
        transform .35s cubic-bezier(.2,.8,.2,1),
        box-shadow .35s ease,
        border-color .3s ease;
}

.main .metric-card:hover,
.main .section-card:hover {
    transform: translateY(-5px);
}

/* Charts */
.main [data-testid="stImage"] {
    animation: efRise .9s ease both;
    animation-delay: .45s;
    transition: transform .35s ease,
                box-shadow .35s ease;
}

/* Transaction tables */
.main [data-testid="stTable"],
.main [data-testid="stDataFrame"] {
    animation: efRise .85s ease both;
    animation-delay: .7s;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    animation: efSlide .7s ease both;
}

section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    animation: efFade .8s ease both;
    animation-delay: .12s;
}

section[data-testid="stSidebar"] .stButton button {
    transition: all .25s ease;
}

section[data-testid="stSidebar"] .stButton button:hover {
    transform: translateX(5px);
}

/* Buttons */
.main button {
    transition: transform .25s ease,
                box-shadow .25s ease;
}

.main button:hover {
    transform: translateY(-2px);
}

/* Smooth page appearance */
.main [data-testid="stMainBlockContainer"] {
    animation: efFade .65s ease both;
}

/* Accessibility */
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: .01ms !important;
        scroll-behavior: auto !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------------- DATA MANAGEMENT ----------------

def get_data():

    records = load_transactions()

    columns = [
        "Type", "Amount", "Category", "Date", "Description"
    ]

    if not records:
        return pd.DataFrame(columns=columns)

    df = pd.DataFrame(records)

    df["Amount"] = pd.to_numeric(
        df["Amount"], errors="coerce"
    )

    df["Date"] = pd.to_datetime(
        df["Date"], errors="coerce"
    )

    df.dropna(
        subset=["Amount", "Date", "Category", "Type"],
        inplace=True
    )

    df.drop_duplicates(inplace=True)

    return df


def get_budgets():

    default = BudgetAdvisor().budgets.copy()

    if BUDGET_FILE.exists():
        try:
            with open(BUDGET_FILE, "r") as file:
                saved = json.load(file)

            default.update(saved)

        except (json.JSONDecodeError, OSError):
            pass

    return default


def save_budgets(budgets):

    DATA_DIR.mkdir(exist_ok=True)

    with open(BUDGET_FILE, "w") as file:
        json.dump(budgets, file, indent=4)


def money(value):
    return f"₹{value:,.2f}"


def metric_card(icon, label, value, note):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-top">
            <div class="metric-icon">{icon}</div>
            <div class="metric-title">{label}</div>
        </div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def page_header(section, title, subtitle):
    st.markdown(
        f'<div class="small-label">{section}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="page-heading">{title}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


def chart_style(ax):
    ax.set_facecolor("white")
    ax.grid(axis="y", alpha=0.12)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color("#E3ECE6")
    ax.tick_params(colors="#82958B")


df = get_data()
budgets = get_budgets()

income_df = df[df["Type"] == "Income"]
expense_df = df[df["Type"] == "Expense"]

total_income = income_df["Amount"].sum()
total_expense = expense_df["Amount"].sum()
balance = total_income - total_expense



# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <div class="brand-header">
        <div class="brand-emblem">
            <svg viewBox="0 0 64 64" width="32" height="32"
                 xmlns="http://www.w3.org/2000/svg">
                <path d="M32 5 L55 18 V46 L32 59 L9 46 V18 Z"
                      fill="none" stroke="#D4FFEA" stroke-width="2.5"/>
                <path d="M32 13 L47 22 V42 L32 51 L17 42 V22 Z"
                      fill="#10C982" stroke="#B9FFE0" stroke-width="1.5"/>
                <path d="M22 36 L30 28 L36 33 L44 23"
                      fill="none" stroke="#FFFFFF" stroke-width="3.5"
                      stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M38 23 H44 V29"
                      fill="none" stroke="#FFFFFF" stroke-width="3"/>
            </svg>
        </div>
        <div>
            <div class="brand-name">ExpenseFlow</div>
            <div class="brand-subtitle">PERSONAL FINANCE</div>
        </div>
    </div>

    <div class="workspace-label">WORKSPACE</div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Add Transaction",
            "Transactions",
            "Budget Manager",
            "Analytics"
        ],
        format_func=lambda x: {
            "Dashboard": "▦   Dashboard",
            "Add Transaction": "+   Add Transaction",
            "Transactions": "▤   Transactions",
            "Budget Manager": "◈   Budget Manager",
            "Analytics": "↗   Analytics"
        }[x],
        label_visibility="collapsed"
    )

    st.markdown("""
    <div class="sidebar-divider"></div>

    <div class="project-card">
        <div class="project-title">Personal Finance</div>
        <div class="project-caption">CSE101 Capstone Project</div>
    </div>

    <div class="sidebar-footer">
        BUILT WITH PYTHON & STREAMLIT
    </div>
    """, unsafe_allow_html=True)


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    page_header(
        "FINANCIAL CONTROL CENTER",
        "Welcome to your Dashboard",
        "Your finances at a glance. Everything in one place."
    )

    st.markdown("""
    <div style="background:white;border:1px solid #E3ECE6;
    padding:12px 18px;border-radius:12px;margin-bottom:20px;">
        <span style="color:#009B68;">●</span>
        <span style="font-size:13px;color:#61766B;">
            Live transaction data
        </span>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("💰", "Total Income",
                    money(total_income), "All recorded income")

    with c2:
        metric_card("💸", "Total Expenses",
                    money(total_expense), "All recorded expenses")

    with c3:
        metric_card("📈", "Available Balance",
                    money(balance), "Income minus expenses")

    with c4:
        metric_card("🧾", "Transactions",
                    str(len(df)), "Total recorded entries")

    st.write("")
    left, right = st.columns([1.1, 1])

    with left:

        st.markdown("""
        <div class="section-card">
            <div class="section-title">Expense distribution</div>
            <div class="section-caption">
                Spending across different categories
            </div>
        """, unsafe_allow_html=True)

        if not expense_df.empty:

            category_data = expense_df.groupby(
                "Category"
            )["Amount"].sum()

            fig, ax = plt.subplots(figsize=(7, 3.5))
            category_data.plot(
                kind="bar",
                ax=ax,
                color="#009B68",
                width=0.55
            )
            chart_style(ax)
            ax.set_ylabel("Amount (₹)", color="#82958B")
            ax.set_xlabel("")
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

        else:
            st.info("Add expenses to view category distribution.")

        st.markdown("</div>", unsafe_allow_html=True)

    with right:

        st.markdown("""
        <div class="section-card">
            <div class="section-title">Income vs Expenses</div>
            <div class="section-caption">
                Overview of your financial position
            </div>
        """, unsafe_allow_html=True)

        fig, ax = plt.subplots(figsize=(6, 3.5))

        ax.bar(
            ["Income", "Expenses"],
            [total_income, total_expense],
            color=["#009B68", "#E9A45B"],
            width=0.48
        )

        chart_style(ax)
        ax.set_ylabel("Amount (₹)", color="#82958B")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

        st.markdown("</div>", unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="section-title">Recent Transactions</div>
    <div class="section-caption">
        Your latest financial activity
    </div>
    """, unsafe_allow_html=True)

    if not df.empty:

        recent = df.sort_values(
            "Date", ascending=False
        ).head(5).copy()

        recent["Date"] = recent["Date"].dt.strftime("%d %b %Y")
        recent["Amount"] = recent["Amount"].map(money)

        st.table(recent)

    else:
        st.info("No transactions yet. Add your first transaction.")


# ---------------- ADD TRANSACTION ----------------

elif page == "Add Transaction":

    page_header(
        "TRANSACTION MANAGEMENT",
        "Add Transaction",
        "Record your income and expenses."
    )

    st.markdown('<div class="section-card">', unsafe_allow_html=True)

    with st.form("transaction_form"):

        col1, col2 = st.columns(2)

        with col1:
            transaction_type = st.selectbox(
                "Transaction Type",
                ["Expense", "Income"]
            )

        with col2:
            amount = st.number_input(
                "Amount (₹)",
                min_value=0.0,
                step=100.0
            )

        col3, col4 = st.columns(2)

        with col3:
            category = st.selectbox(
                "Category",
                [
                    "Food", "Travel", "Shopping",
                    "Education", "Entertainment",
                    "Salary", "Scholarship", "Other"
                ]
            )

        with col4:
            transaction_date = st.date_input(
                "Transaction Date",
                value=date.today()
            )

        description = st.text_input(
            "Description",
            placeholder="e.g. Monthly grocery shopping"
        )

        submitted = st.form_submit_button(
            "Save Transaction",
            use_container_width=True
        )

        if submitted:

            if amount <= 0:
                st.error("Amount must be greater than zero.")

            elif not description.strip():
                st.error("Please enter a description.")

            else:

                formatted_date = transaction_date.strftime(
                    "%Y-%m-%d"
                )

                if transaction_type == "Expense":
                    transaction = Expense(
                        amount, category,
                        formatted_date, description.strip()
                    )
                else:
                    transaction = Income(
                        amount, category,
                        formatted_date, description.strip()
                    )

                try:
                    save_transaction(transaction)
                    st.success("Transaction saved successfully!")
                    st.rerun()

                except (OSError, ValueError) as error:
                    st.error(f"Could not save transaction: {error}")

    st.markdown("</div>", unsafe_allow_html=True)


# ---------------- TRANSACTIONS ----------------

elif page == "Transactions":

    page_header(
        "FINANCIAL RECORDS",
        "Transaction History",
        "Search, filter and review your financial activity."
    )

    if not df.empty:

        c1, c2, c3 = st.columns(3)

        with c1:
            selected_type = st.selectbox(
                "Transaction Type",
                ["All", "Income", "Expense"]
            )

        with c2:
            selected_category = st.selectbox(
                "Category",
                ["All"] + sorted(
                    df["Category"].unique().tolist()
                )
            )

        with c3:
            search = st.text_input(
                "Search description",
                placeholder="Search..."
            )

        filtered = df.copy()

        if selected_type != "All":
            filtered = filtered[
                filtered["Type"] == selected_type
            ]

        if selected_category != "All":
            filtered = filtered[
                filtered["Category"] == selected_category
            ]

        if search:
            filtered = filtered[
                filtered["Description"].str.contains(
                    search, case=False, na=False
                )
            ]

        st.markdown(
            f"**{len(filtered)} transactions found**"
        )

        display = filtered.sort_values(
            "Date", ascending=False
        ).copy()

        display["Date"] = display["Date"].dt.strftime(
            "%d %b %Y"
        )
        display["Amount"] = display["Amount"].map(money)

        st.table(display)

        st.download_button(
            "Download CSV",
            data=filtered.to_csv(index=False),
            file_name="expense_transactions.csv",
            mime="text/csv"
        )

    else:
        st.info("No transaction records found.")


# ---------------- BUDGET MANAGER ----------------

elif page == "Budget Manager":

    page_header(
        "BUDGET CONTROL CENTER",
        "Budget Manager",
        "Plan your spending and monitor your monthly limits."
    )

    st.markdown("""
    <div class="section-title">Manage your budgets</div>
    <div class="section-caption">
        Update category-wise monthly spending limits
    </div>
    """, unsafe_allow_html=True)

    with st.form("budget_form"):

        c1, c2 = st.columns(2)

        with c1:
            selected_category = st.selectbox(
                "Select Category",
                list(budgets.keys())
            )

        with c2:
            new_limit = st.number_input(
                "Monthly Budget (₹)",
                min_value=1.0,
                value=float(budgets[selected_category])
            )

        update = st.form_submit_button(
            "Update Budget",
            use_container_width=True
        )

        if update:
            budgets[selected_category] = new_limit
            save_budgets(budgets)
            st.success("Budget updated successfully!")
            st.rerun()

    st.divider()

    st.markdown("""
    <div class="section-title">Budget utilization</div>
    <div class="section-caption">
        Track how much of each budget has been used
    </div>
    """, unsafe_allow_html=True)

    for category, limit in budgets.items():

        spent = expense_df[
            expense_df["Category"] == category
        ]["Amount"].sum()

        progress = min(float(spent / limit), 1.0)

        c1, c2 = st.columns([4, 1])

        with c1:
            st.markdown(
                f"**{category}**  \n"
                f"{money(spent)} spent of {money(limit)}"
            )
            st.progress(progress)

        with c2:
            if spent > limit:
                st.error("Over budget")
            else:
                st.success(money(limit - spent) + " left")


# ---------------- ANALYTICS ----------------

elif page == "Analytics":

    page_header(
        "DATA & INSIGHTS",
        "Financial Analytics",
        "Understand your spending patterns with data."
    )

    if not df.empty:

        average = (
            expense_df["Amount"].mean()
            if not expense_df.empty else 0
        )

        maximum = (
            expense_df["Amount"].max()
            if not expense_df.empty else 0
        )

        minimum = (
            expense_df["Amount"].min()
            if not expense_df.empty else 0
        )

        deviation = (
            np.std(expense_df["Amount"])
            if not expense_df.empty else 0
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Average Expense", money(average))
        c2.metric("Highest Expense", money(maximum))
        c3.metric("Lowest Expense", money(minimum))
        c4.metric("Std. Deviation", money(deviation))

        st.divider()

        if not expense_df.empty:

            monthly = expense_df.copy()

            monthly["Month"] = monthly["Date"].dt.to_period(
                "M"
            ).astype(str)

            monthly_data = monthly.groupby(
                "Month"
            )["Amount"].sum()

            st.markdown("### Monthly Expense Trend")
            st.line_chart(monthly_data)

            st.markdown("### Category Performance")

            category_data = expense_df.groupby(
                "Category"
            )["Amount"].sum().sort_values(
                ascending=False
            )

            st.bar_chart(category_data)

            st.success(
                "Highest spending category: "
                + str(category_data.idxmax())
            )

        report = (
            "PERSONAL EXPENSE ANALYSIS\n"
            "=========================\n"
            f"Total Income: ₹{total_income:.2f}\n"
            f"Total Expenses: ₹{total_expense:.2f}\n"
            f"Balance: ₹{balance:.2f}\n"
            f"Average Expense: ₹{average:.2f}\n"
            f"Maximum Expense: ₹{maximum:.2f}\n"
            f"Minimum Expense: ₹{minimum:.2f}\n"
            f"Standard Deviation: ₹{deviation:.2f}\n"
        )

        if st.button("Generate Insights Report"):

            DATA_DIR.mkdir(exist_ok=True)

            with open(DATA_DIR / "insights.txt", "w") as file:
                file.write(report)

            st.success("Insights report generated successfully!")

            st.download_button(
                "Download Insights",
                data=report,
                file_name="financial_insights.txt"
            )

    else:
        st.info("Add transactions to unlock financial analytics.")


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center;padding:12px;color:#91A198;
font-size:12px;">
    ExpenseFlow • Personal Finance Management • Built with Python
</div>
""", unsafe_allow_html=True)
