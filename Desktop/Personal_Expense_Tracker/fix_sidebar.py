from pathlib import Path
import re

path = Path("app.py")
code = path.read_text(encoding="utf-8")

# Replace old sidebar CSS
css = r"""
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
"""

pattern = (
    r"/\* ===== EXPENSEFLOW PREMIUM SIDEBAR ===== \*/"
    r".*?(?=\n</style>)"
)

code, count = re.subn(
    pattern, lambda _: css, code, count=1, flags=re.S
)

if count != 1:
    raise RuntimeError("Old sidebar CSS section not found. Backup is safe.")

# Replace old sidebar markup, preserving navigation logic
sidebar = r'''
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


'''

start = code.find("# ---------------- SIDEBAR ----------------")
end = code.find("# ---------------- DASHBOARD ----------------")

if start == -1 or end == -1 or end <= start:
    raise RuntimeError("Sidebar boundaries not found. Backup is safe.")

code = code[:start] + sidebar + code[end:]

path.write_text(code, encoding="utf-8")

print("Premium sidebar V2 installed successfully.")
