from pathlib import Path

path = Path("app.py")
code = path.read_text(encoding="utf-8")

marker = "EXPENSEFLOW LIVE ANIMATION PACK"

if marker in code:
    print("Animation pack already installed.")
    raise SystemExit(0)

css = r"""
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
"""

if "</style>" not in code:
    raise SystemExit(
        "Could not find existing style block. No changes made."
    )

code = code.replace("</style>", css + "\n</style>", 1)

path.write_text(code, encoding="utf-8")

print("ExpenseFlow animation pack installed!")

