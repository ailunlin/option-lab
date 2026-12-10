
import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
from scipy.stats import norm

st.set_page_config(
    page_title="Option Lab",
    page_icon=":material/monitoring:",
    layout="wide"
)

# Black-Scholes Model
def black_scholes(S, K, r, sigma, T):
    d1 = (np.log(S / K) + (r + sigma**2 / 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    call = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    put = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

    return call, put


# Monte Carlo Simulation
def monte_carlo(S, K, r, sigma, T, N):
    Z = np.random.default_rng(42).standard_normal(N)

    ST = S * np.exp(
        (r - 0.5 * sigma**2) * T
        + sigma * np.sqrt(T) * Z
    )

    call = np.exp(-r * T) * np.mean(np.maximum(ST - K, 0))
    put = np.exp(-r * T) * np.mean(np.maximum(K - ST, 0))

    return call, put


# 網頁標題
st.title("OPTION LAB")
st.caption("From Excel to Python | Financial Modelling Automation")


# Project Navigation
st.sidebar.divider()
st.sidebar.header("Project Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "01 | Project Overview",
        "02 | Motivation & Objectives",
        "03 | Interactive Demo",
        "04 | System Architecture",
        "05 | Python Packages",
        "06 | References",
        "07 | Project Outcomes"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()


# 01 | Project Overview
if page == "01 | Project Overview":

    st.markdown("## From Excel to Python")
    st.markdown("### Automating Option Pricing and Financial Simulation")

    st.write("""
    An interactive financial modelling laboratory
    that transforms spreadsheet-based calculations
    into automated Python applications.
    """)

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Pricing Models", "2")
    col2.metric("Market Scenarios", "4")
    col3.metric("Max. Simulations", "1M")
    col4.metric("AI Integration", "OpenAI")

    st.divider()

    st.markdown("### Project Focus")

    st.markdown("""
    - Financial Modelling
    - Python Programming
    - Process Automation
    - Interactive Visualisation
    - Generative AI
    """)

    st.info(
        "Core Question: How can Python simplify "
        "repetitive financial modelling tasks?"
    )


elif page == "02 | Motivation & Objectives":

    st.markdown("""
    <style>
    .section-label {
        font-size: 12px;
        letter-spacing: 3px;
        color: #84909C;
        font-weight: 600;
    }

    .section-title {
        font-size: 38px;
        font-weight: 700;
        color: #263442;
        margin-bottom: 10px;
    }

    .comparison-card {
        background: #F3F4F6;
        border: 1px solid #E2E5E9;
        border-radius: 14px;
        padding: 28px;
        min-height: 280px;
        color: #374151;
    }

    .python-card {
        background: #FFFFFF;
        border: 1.5px solid #64748B;
        border-radius: 14px;
        padding: 28px;
        min-height: 280px;
        color: #374151;
    }

    .objective-card {
        background: #F5F6F8;
        border: 1px solid #E2E5E9;
        border-radius: 12px;
        padding: 24px;
        text-align: center;
        min-height: 140px;
        color: #374151;
    }

    .card-label {
        font-size: 12px;
        letter-spacing: 2px;
        color: #84909C;
    }

    .card-heading {
        font-size: 26px;
        font-weight: 600;
        margin: 10px 0 20px;
    }

    .card-item {
        font-size: 15px;
        margin-bottom: 14px;
    }
    </style>

    <div class="section-label">
        02 / MOTIVATION & OBJECTIVES
    </div>

    <div class="section-title">
        Why Option Lab?
    </div>
    """, unsafe_allow_html=True)

    st.write(
        "Transforming an academic challenge "
        "into a practical Python solution."
    )

    st.markdown("""
    During my MSc Finance studies, I used Excel
    for option pricing and Monte Carlo simulations
    in the Derivative Securities module.

    While some classmates used Python, our group
    primarily relied on Excel. This inspired me
    to revisit the modelling process through
    Python automation.
    """)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.markdown("""
        <div class="comparison-card">
            <div class="card-label">01 — BEFORE</div>
            <div class="card-heading">Excel</div>
            <div class="card-item">− Manual spreadsheet setup</div>
            <div class="card-item">− Repetitive formulas</div>
            <div class="card-item">− Large simulation tables</div>
            <div class="card-item">− Manual result comparison</div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="python-card">
            <div class="card-label">02 — AFTER</div>
            <div class="card-heading">Python</div>
            <div class="card-item">✓ Reusable functions</div>
            <div class="card-item">✓ Automated calculations</div>
            <div class="card-item">✓ Numerical simulation</div>
            <div class="card-item">✓ Interactive comparison</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Project Objectives")

    objectives = [
        ("01", "Automation", "Reduce manual operations"),
        ("02", "Reusability", "Reusable financial models"),
        ("03", "Interactivity", "Explore market scenarios")
    ]

    columns = st.columns(3)

    for col, (number, title, description) in zip(
        columns, objectives
    ):
        with col:
            st.markdown(f"""
            <div class="objective-card">
                <div class="card-label">{number}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    > **Core Objective**
    >
    > Improve existing financial modelling workflows
    > through Python automation.
    """)

    # Target Audience
    st.divider()

    st.markdown("""
<div style="font-size:12px; letter-spacing:3px; color:#84909C;">TARGET AUDIENCE</div>
<div style="font-size:32px; font-weight:700; color:#263442;">Who Is Option Lab For?</div>
    """, unsafe_allow_html=True)

    st.write("Making financial modelling more accessible.")

    audiences = [
        (
            "PRIMARY AUDIENCE",
            "Finance Students",
            "Learn financial models without complex spreadsheet setup."
        ),
        (
            "SECONDARY AUDIENCE",
            "Derivatives Beginners",
            "Explore option pricing through interactive experiments."
        ),
        (
            "SECONDARY AUDIENCE",
            "Educators",
            "Demonstrate financial concepts through visualisation."
        ),
        (
            "SECONDARY AUDIENCE",
            "Junior Financial Analysts",
            "Perform basic theoretical valuation and scenario testing."
        )
    ]

    for i in range(0, len(audiences), 2):

        columns = st.columns(2)

        for col, (category, title, description) in zip(
            columns, audiences[i:i+2]
        ):

            with col:

                border = (
                    "#64748B"
                    if category == "PRIMARY AUDIENCE"
                    else "#DDE2E7"
                )

                st.markdown(f"""
<div style="background:#F5F6F8; border:1.5px solid {border}; border-radius:12px; padding:24px; min-height:165px; color:#374151;">
<div style="font-size:11px; letter-spacing:2px; color:#84909C;">{category}</div>
<h3 style="color:#263442; margin:12px 0;">{title}</h3>
<p style="color:#64748B;">{description}</p>
</div>
                """, unsafe_allow_html=True)

        st.write("")

    st.markdown("""
<div style="text-align:center; padding:25px; background:#F3F4F6; border-radius:12px; color:#263442;">
<h3>No Coding Knowledge Required.</h3>
<p style="color:#64748B;">Calculate. Simulate. Visualise. Understand.</p>
</div>
    """, unsafe_allow_html=True)


# 04 | System Architecture
elif page == "04 | System Architecture":

    st.markdown("""
    <style>
    .arch-label {
        font-size: 12px;
        letter-spacing: 3px;
        color: #84909C;
    }

    .arch-title {
        font-size: 38px;
        font-weight: 700;
        color: #263442;
    }

    .arch-card {
        background: #F5F6F8;
        border: 1px solid #DDE2E7;
        border-radius: 14px;
        padding: 20px;
        text-align: center;
        color: #374151;
        margin: 5px 0;
    }

    .arch-model {
        background: #FFFFFF;
        border: 1.5px solid #64748B;
        border-radius: 14px;
        padding: 24px;
        text-align: center;
        color: #374151;
    }

    .arch-arrow {
        text-align: center;
        font-size: 28px;
        color: #84909C;
    }

    .arch-tech {
        font-size: 12px;
        color: #64748B;
        letter-spacing: 1px;
    }
    </style>

    <div class="arch-label">
        04 / SYSTEM ARCHITECTURE
    </div>

    <div class="arch-title">
        How Option Lab Works
    </div>
    """, unsafe_allow_html=True)

    st.write(
        "From user input to automated financial "
        "calculation and AI interpretation."
    )

    def architecture_card(title, description, tech):

        st.markdown(f"""
        <div class="arch-card">
            <h3>{title}</h3>
            <p>{description}</p>
            <div class="arch-tech">{tech}</div>
        </div>
        """, unsafe_allow_html=True)

    def arrow():
        st.markdown(
            '<div class="arch-arrow">↓</div>',
            unsafe_allow_html=True
        )

    architecture_card(
        "01 — User Input",
        "Stock price, strike price, volatility, "
        "interest rate and maturity.",
        "STREAMLIT"
    )

    arrow()

    left, right = st.columns(2)

    with left:
        st.markdown("""
        <div class="arch-model">
            <h3>02A — Black-Scholes</h3>
            <p>Analytical option pricing</p>
            <div class="arch-tech">NUMPY · SCIPY</div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="arch-model">
            <h3>02B — Monte Carlo</h3>
            <p>Random numerical simulation</p>
            <div class="arch-tech">NUMPY</div>
        </div>
        """, unsafe_allow_html=True)

    arrow()

    architecture_card(
        "03 — Data Processing",
        "Compare prices, calculate errors and "
        "organise simulation results.",
        "PANDAS · PYTHON"
    )

    arrow()

    architecture_card(
        "04 — Interactive Visualisation",
        "Market scenarios, simulated stock paths, "
        "convergence and performance testing.",
        "PLOTLY · STREAMLIT · TIME"
    )

    arrow()

    architecture_card(
        "05 — AI Interpretation",
        "Generate an English explanation of "
        "the financial modelling results.",
        "OPENAI API · PYTHON-DOTENV"
    )

    st.caption(
        "Financial calculations are performed by Python. "
        "AI is used only to interpret the results."
    )


# 05 | Python Packages
elif page == "05 | Python Packages":

    st.markdown("""
    <div style="font-size:12px; letter-spacing:3px; color:#84909C;">
        05 / TECHNOLOGIES & PACKAGES
    </div>

    <div style="font-size:38px; font-weight:700; color:#263442;">
        Technology Stack
    </div>
    """, unsafe_allow_html=True)

    st.write(
        "The Python technologies behind Option Lab."
    )

    packages = [
        (
            "NumPy",
            "Numerical Computing",
            "Generate random numbers and simulate stock prices.",
            "Z = np.random.default_rng(42).standard_normal(N)"
        ),
        (
            "SciPy",
            "Statistical Computing",
            "Calculate normal distribution probabilities.",
            "norm.cdf(d1)"
        ),
        (
            "Pandas",
            "Data Processing",
            "Organise and compare option pricing results.",
            "results = pd.DataFrame(data)"
        ),
        (
            "Plotly",
            "Data Visualisation",
            "Create interactive financial charts.",
            "fig = px.line(path_df)"
        ),
        (
            "Streamlit",
            "Web Application",
            "Build interactive controls and dashboards.",
            'st.slider("Volatility", 1.0, 100.0, 20.0)'
        ),
        (
            "Time",
            "Performance Testing",
            "Measure Python execution time.",
            "start = time.perf_counter()"
        ),
        (
            "OpenAI API",
            "Generative AI",
            "Generate financial model interpretations.",
            "client.responses.create(...)"
        ),
        (
            "Python-dotenv",
            "Environment Management",
            "Load API credentials from a local environment file.",
            "load_dotenv(override=True)"
        )
    ]

    for i in range(0, len(packages), 2):

        columns = st.columns(2)

        for col, package in zip(
            columns, packages[i:i+2]
        ):

            name, category, description, code = package

            with col:

                st.markdown(f"""
                <div style="
                    background:#F5F6F8;
                    border:1px solid #DDE2E7;
                    border-radius:12px;
                    padding:24px;
                    color:#374151;
                    min-height:170px;
                ">
                    <div style="
                        font-size:11px;
                        letter-spacing:2px;
                        color:#84909C;
                    ">
                        {category.upper()}
                    </div>
                    <h2 style="margin:10px 0;">
                        {name}
                    </h2>
                    <p>{description}</p>
                </div>
                """, unsafe_allow_html=True)

                with st.expander("View Python Code"):
                    st.code(code, language="python")

        st.write("")

    st.divider()

    st.subheader("Core Python Concepts")

    st.markdown("""
    - Variables and mathematical operators
    - Lists and dictionaries
    - Conditional statements
    - For loops
    - User-defined functions
    - Exception handling
    - Data processing and API integration
    """)


# 06 | References
elif page == "06 | References":

    st.markdown("""
    <div style="font-size:12px; letter-spacing:3px; color:#84909C;">
        06 / REFERENCES
    </div>

    <div style="font-size:38px; font-weight:700; color:#263442;">
        Research & Resources
    </div>
    """, unsafe_allow_html=True)

    st.write(
        "Academic foundations and technical resources "
        "behind Option Lab."
    )

    st.divider()

    st.subheader("01 | Academic Foundations")

    st.markdown("""
    <div style="
        background:#F5F6F8;
        border:1px solid #DDE2E7;
        border-radius:12px;
        padding:24px;
        color:#374151;
    ">
        <h3>Derivative Securities</h3>
        <p>BMAN70141 — MSc Finance</p>
        <p>University of Manchester</p>
        <p>Academic foundation for option pricing
        and financial simulation.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div style="
        background:#F5F6F8;
        border:1px solid #DDE2E7;
        border-radius:12px;
        padding:24px;
        color:#374151;
    ">
        <h3>Black & Scholes (1973)</h3>
        <p>The Pricing of Options and Corporate Liabilities</p>
        <p>Journal of Political Economy</p>
        <a href="https://doi.org/10.1086/260062"
           target="_blank">View Academic Paper →</a>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.subheader("02 | Technical Documentation")

    resources = [
        ("Python", "https://docs.python.org/3/"),
        ("NumPy", "https://numpy.org/doc/"),
        ("SciPy", "https://docs.scipy.org/"),
        ("Pandas", "https://pandas.pydata.org/docs/"),
        ("Plotly", "https://plotly.com/python/"),
        ("Streamlit", "https://docs.streamlit.io/"),
        ("Python-dotenv", "https://pypi.org/project/python-dotenv/")
    ]

    for name, url in resources:
        st.markdown(f"- [{name} Documentation]({url})")

    st.divider()

    st.subheader("03 | AI & Development Tools")

    st.markdown("""
    - [OpenAI API Documentation](https://platform.openai.com/docs/)
    - [ChatGPT](https://chatgpt.com/)
    - [GitHub Copilot](https://github.com/features/copilot)
    - [Visual Studio Code](https://code.visualstudio.com/)
    """)

    st.caption(
        "AI-assisted development supports learning, "
        "debugging and code development. "
        "Financial calculations are implemented in Python."
    )


# 07 | Project Outcomes
elif page == "07 | Project Outcomes":

    st.markdown("""
    <div style="font-size:12px; letter-spacing:3px; color:#84909C;">
        07 / PROJECT OUTCOMES
    </div>

    <div style="font-size:38px; font-weight:700; color:#263442;">
        From Learning to Application
    </div>
    """, unsafe_allow_html=True)

    st.write(
        "Turning financial knowledge into an "
        "interactive Python application."
    )

    st.divider()

    st.subheader("Project in Numbers")

    metrics = [
        ("02", "Pricing Models"),
        ("04", "Preset Market Scenarios"),
        ("1M", "Maximum Pricing Simulations"),
        ("06", "Interactive Demo Modules")
    ]

    for col, (value, label) in zip(
        st.columns(4), metrics
    ):
        with col:
            st.markdown(f"""
            <div style="
                background:#F5F6F8;
                border:1px solid #DDE2E7;
                border-radius:12px;
                padding:24px;
                text-align:center;
                color:#374151;
                min-height:130px;
            ">
                <div style="font-size:38px; font-weight:700;">
                    {value}
                </div>
                <div style="font-size:14px; color:#64748B;">
                    {label}
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Workflow Improvement")

    comparison = pd.DataFrame({
        "Task": [
            "Model Setup",
            "Parameter Adjustment",
            "Monte Carlo Simulation",
            "Model Comparison",
            "Data Visualisation",
            "Result Interpretation"
        ],
        "Original Excel Workflow": [
            "Spreadsheet formulas",
            "Manual cell inputs",
            "Simulation tables",
            "Manual comparison",
            "Spreadsheet charts",
            "Manual interpretation"
        ],
        "Option Lab": [
            "Reusable Python functions",
            "Interactive controls",
            "Vectorised simulation",
            "Automated comparison",
            "Interactive Plotly charts",
            "AI-powered explanation"
        ]
    })

    st.dataframe(
        comparison,
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    st.subheader("Skills Developed")

    skills = [
        ("Python Programming",
         "Functions, loops and conditional statements"),

        ("Financial Modelling",
         "Option valuation and numerical simulation"),

        ("Data Analytics",
         "Data processing and model comparison"),

        ("Data Visualisation",
         "Interactive financial charts"),

        ("Process Automation",
         "Reusable computational workflows"),

        ("API Integration",
         "Connecting Python applications with AI")
    ]

    for i in range(0, len(skills), 3):

        columns = st.columns(3)

        for col, (title, description) in zip(
            columns, skills[i:i+3]
        ):
            with col:
                st.markdown(f"""
                <div style="
                    background:#F5F6F8;
                    border:1px solid #DDE2E7;
                    border-radius:12px;
                    padding:20px;
                    min-height:140px;
                    color:#374151;
                ">
                    <h3>{title}</h3>
                    <p>{description}</p>
                </div>
                """, unsafe_allow_html=True)

        st.write("")

    st.divider()

    
    st.markdown("""
<div style="text-align:center; padding:35px; background:#F3F4F6; border-radius:14px; color:#263442;">
<div style="font-size:12px; letter-spacing:3px;">PROJECT CONCLUSION</div>
<h2 style="color:#263442; margin:20px 0;">Finance Knowledge. Python Solutions.</h2>
<p style="font-size:16px;">Transforming repetitive financial calculations into an automated, reusable and interactive workflow.</p>
<div style="font-size:14px; color:#64748B; margin-top:25px;">FINANCE × PYTHON × AUTOMATION × AI</div>
</div>
    """, unsafe_allow_html=True)


# 暫時隱藏其他 Demo 內容
if page != "03 | Interactive Demo":
    st.stop()


# 側邊欄：使用者輸入參數

# Market Scenario Playground
st.sidebar.header("Market Scenario")

scenario = st.sidebar.radio(
    "Choose a market scenario",
    [
        "Normal Market",
        "Bull Market",
        "Bear Market",
        "High Volatility",
        "Custom"
    ]
)

# 根據市場情境設定參數
scenarios = {
    "Normal Market": (100.0, 20.0),
    "Bull Market": (120.0, 20.0),
    "Bear Market": (80.0, 20.0),
    "High Volatility": (100.0, 50.0),
    "Custom": (100.0, 20.0)
}

default_S, default_sigma = scenarios[scenario]

# Model Parameters
st.sidebar.header("Model Parameters")

S = st.sidebar.number_input(
    "Stock Price ($)",
    min_value=0.01,
    value=default_S,
    key=f"stock_{scenario}"
)

K = st.sidebar.number_input(
    "Strike Price ($)",
    min_value=0.01,
    value=100.0
)

r = st.sidebar.slider(
    "Risk-free Rate (%)",
    0.0, 15.0, 5.0
) / 100

sigma = st.sidebar.slider(
    "Volatility (%)",
    1.0, 100.0, default_sigma,
    key=f"vol_{scenario}"
) / 100

T = st.sidebar.slider(
    "Time to Maturity (Years)",
    0.1, 5.0, 1.0
)


N = st.sidebar.selectbox(
    "Number of Simulations",
    [1000, 10000, 100000, 1000000],
    index=2
)

# 執行模型
call, put = black_scholes(S, K, r, sigma, T)
call_mc, put_mc = monte_carlo(S, K, r, sigma, T, N)

# 顯示定價結果
st.header("01 | Option Valuation")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Black-Scholes Call", f"${call:.4f}")
c2.metric("Black-Scholes Put", f"${put:.4f}")
c3.metric("Monte Carlo Call", f"${call_mc:.4f}")
c4.metric("Monte Carlo Put", f"${put_mc:.4f}")

# 建立比較表格
st.header("02 | Model Comparison")

results = pd.DataFrame({
    "Option Type": ["Call", "Put"],
    "Black-Scholes": [call, put],
    "Monte Carlo": [call_mc, put_mc]
})

results["Absolute Error"] = abs(
    results["Black-Scholes"] - results["Monte Carlo"]
)

st.dataframe(results.round(4))

# 建立互動式圖表
fig = px.bar(
    results,
    x="Option Type",
    y=["Black-Scholes", "Monte Carlo"],
    barmode="group",
    color_discrete_sequence=["#566573", "#B0BEC5"],
    template="plotly_white",
    labels={"value": "Option Price ($)", "variable": "Model"}
)

st.plotly_chart(fig)

# Monte Carlo Stock Price Paths
st.divider()
st.header("03 | Monte Carlo Simulation Lab")

st.caption("Explore possible future stock price paths.")

# 設定顯示的模擬路徑數量
num_paths = st.slider(
    "Number of Stock Price Paths",
    min_value=10,
    max_value=100,
    value=30,
    step=10
)

# 設定模擬時間步數
steps = 252
dt = T / steps

# 生成隨機數
rng = np.random.default_rng(42)
Z = rng.standard_normal((steps, num_paths))

# 計算股價變動
increments = (
    (r - 0.5 * sigma**2) * dt
    + sigma * np.sqrt(dt) * Z
)

# 建立完整股價路徑
paths = S * np.exp(np.cumsum(increments, axis=0))
paths = np.vstack([np.full(num_paths, S), paths])

# 轉換為 DataFrame
path_df = pd.DataFrame(paths)
path_df.index = np.linspace(0, T, steps + 1)

# 建立互動式折線圖
path_fig = px.line(
    path_df,
    template="plotly_white",
    labels={
        "index": "Time (Years)",
        "value": "Stock Price ($)"
    }
)

path_fig.update_traces(
    line=dict(width=1, color="#64748B"),
    opacity=0.4
)

path_fig.update_layout(
    showlegend=False,
    height=500
)

st.plotly_chart(path_fig)

st.caption(
    "Illustrative risk-neutral simulated paths, "
    "not actual stock price forecasts."
)

st.caption("European options | No dividends | Theoretical valuation")


# Monte Carlo Convergence Analysis
st.divider()
st.header("04 | Convergence Analysis")

st.caption(
    "Explore how simulation size affects pricing accuracy."
)

# 設定不同模擬次數
simulation_sizes = [
    100, 1000, 10000, 100000, 1000000
]

convergence_results = []

# 使用迴圈重複執行模型
for n in simulation_sizes:

    mc_call, mc_put = monte_carlo(
        S, K, r, sigma, T, n
    )

    convergence_results.append({
        "Simulations": n,
        "Monte Carlo": mc_call,
        "Black-Scholes": call,
        "Absolute Error": abs(mc_call - call)
    })

# 整理模擬結果
convergence_df = pd.DataFrame(convergence_results)

# 建立收斂分析圖
convergence_fig = px.line(
    convergence_df,
    x="Simulations",
    y=["Monte Carlo", "Black-Scholes"],
    markers=True,
    log_x=True,
    template="plotly_white",
    color_discrete_sequence=["#64748B", "#B8A080"],
    labels={
        "value": "Call Option Price ($)",
        "variable": "Pricing Model"
    }
)

st.plotly_chart(convergence_fig)

st.dataframe(
    convergence_df.round(4),
    hide_index=True
)

st.caption(
    "Larger samples generally reduce sampling uncertainty, "
    "but pricing errors do not necessarily decrease monotonically."
)


import time

# Computational Performance
st.divider()
st.header("05 | Computational Performance")

st.caption(
    "Benchmark the execution time of Monte Carlo simulations."
)

if st.button("Run Performance Test"):

    performance_results = []

    for n in [1000, 10000, 100000, 1000000]:

        start = time.perf_counter()

        monte_carlo(S, K, r, sigma, T, n)

        end = time.perf_counter()

        performance_results.append({
            "Simulations": n,
            "Execution Time (ms)": (end - start) * 1000
        })

    performance_df = pd.DataFrame(performance_results)

    st.dataframe(
        performance_df.round(3),
        hide_index=True
    )

    performance_fig = px.bar(
        performance_df,
        x="Simulations",
        y="Execution Time (ms)",
        text_auto=".3f",
        template="plotly_white",
        color_discrete_sequence=["#64748B"]
    )

    performance_fig.update_xaxes(type="category")

    st.plotly_chart(performance_fig)

st.caption(
    "Execution times depend on hardware and system workload."
)

# OpenAI API Integration
import hashlib
import hmac
import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

st.divider()
st.header("06 | AI Model Interpretation")

st.caption(
    "AI-powered interpretation of option pricing results."
)

st.caption("Private access for the project owner.")
owner_password = st.text_input("Owner password", type="password")
owner_digest = hashlib.sha256(owner_password.encode("utf-8")).hexdigest()
if not hmac.compare_digest(owner_digest, "af1d86b2ca6fbd3491d95d9d323e90537d01698a2c4446e1bbba066756efbdbe"):
    st.stop()

api_key = os.environ.get("OPENAI_API_KEY") or st.text_input(
    "OpenAI API key for this session", type="password"
)
if st.button("Generate AI Analysis", disabled=not api_key):

    with st.spinner("Analysing model results..."):

        try:
            client = OpenAI(api_key=api_key)

            prompt = f"""
            Act as a financial modelling analyst.

            Model Parameters:
            Stock Price: {S}
            Strike Price: {K}
            Risk-free Rate: {r:.2%}
            Volatility: {sigma:.2%}
            Time to Maturity: {T} years
            Number of Simulations: {N}

            Black-Scholes Results:
            Call: {call:.4f}
            Put: {put:.4f}

            Monte Carlo Results:
            Call: {call_mc:.4f}
            Put: {put_mc:.4f}

            Explain the following in professional English:

            1. Option Pricing Overview
            2. Comparison of the Two Models
            3. Reasons for Pricing Differences
            4. Model Assumptions and Limitations

            Use only the provided numerical results.
            Be concise and easy to understand.
            Do not provide investment recommendations.
            """

            response = client.responses.create(
                model="gpt-4.1-mini",
                input=prompt,
                max_output_tokens=600
            )

            st.markdown(response.output_text)

        except Exception:
            st.error("Unable to generate AI analysis. Please check the API connection.")

st.caption(
    "AI-generated interpretation for educational purposes only."
)
