import streamlit as st
import urllib.parse

from src.predict import predict


st.set_page_config(
    page_title="Demand Forecast",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

        .stApp {
            font-family: 'Manrope', sans-serif;
            background:
                radial-gradient(circle at top left, rgba(255, 191, 105, 0.34), transparent 30%),
                radial-gradient(circle at 85% 15%, rgba(120, 201, 255, 0.28), transparent 26%),
                linear-gradient(135deg, #f6efe7 0%, #f2f8ff 55%, #fff5ea 100%);
            color: #1a1d24;
            min-height: 100vh;
        }

        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        #MainMenu,
        footer {
            visibility: hidden;
        }

        .hero-shell {
            position: relative;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.7);
            border-radius: 30px;
            background: rgba(255, 255, 255, 0.62);
            backdrop-filter: blur(18px);
            box-shadow: 0 24px 80px rgba(36, 48, 71, 0.14);
            padding: 2.25rem;
        }

        .hero-shell::before,
        .hero-shell::after {
            content: '';
            position: absolute;
            border-radius: 999px;
            filter: blur(10px);
            opacity: 0.9;
            pointer-events: none;
            animation: floaty 10s ease-in-out infinite;
        }

        .hero-shell::before {
            width: 180px;
            height: 180px;
            top: -60px;
            right: -40px;
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.55), rgba(255, 120, 80, 0.22));
        }

        .hero-shell::after {
            width: 130px;
            height: 130px;
            bottom: -35px;
            left: -25px;
            background: linear-gradient(135deg, rgba(116, 183, 255, 0.38), rgba(92, 214, 180, 0.2));
            animation-delay: -4s;
        }

        @keyframes floaty {
            0%, 100% { transform: translate3d(0, 0, 0) scale(1); }
            50% { transform: translate3d(0, -14px, 0) scale(1.05); }
        }

        .eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 0.85rem;
            border-radius: 999px;
            background: rgba(23, 31, 46, 0.88);
            color: #ffffff;
            font-size: 0.82rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            box-shadow: 0 12px 26px rgba(18, 24, 36, 0.18);
        }

        .app-title {
            margin-top: 1rem;
            font-size: clamp(2.4rem, 4vw, 4.4rem);
            line-height: 0.98;
            font-weight: 800;
            color: #10131a;
            letter-spacing: -0.05em;
        }

        .app-subtitle {
            max-width: 42rem;
            margin-top: 0.9rem;
            font-size: 1.02rem;
            line-height: 1.65;
            color: rgba(16, 19, 26, 0.76);
        }

        .field-label {
            color: #1a1d24;
            font-weight: 700;
            font-size: 0.92rem;
            margin-bottom: 0.45rem;
            display: block;
        }

        div[data-baseweb="input"] {
            border-radius: 18px;
        }

        div[data-baseweb="input"] > div {
            background: rgba(255, 255, 255, 0.95);
            border: 1px solid rgba(35, 45, 67, 0.12);
            border-radius: 18px;
            box-shadow: 0 10px 22px rgba(28, 37, 54, 0.06);
        }

        div[data-baseweb="input"] input {
            color: #11151c !important;
            font-size: 1rem;
            font-weight: 600;
        }

        div[data-baseweb="input"] input::placeholder {
            color: rgba(17, 21, 28, 0.38);
        }

        div[data-testid="stForm"] {
            border: none;
            background: transparent;
            padding: 0;
            margin-top: 0.9rem;
            color: #1a1d24;
        }

        div[data-testid="stForm"] .field-label {
            color: #1a1d24 !important;
        }

        div[data-testid="stForm"] div[data-baseweb="input"] > div {
            background: rgba(255, 255, 255, 0.95);
            border: 1px solid rgba(35, 45, 67, 0.12);
        }

        div[data-testid="stForm"] div[data-baseweb="input"] input {
            color: #11151c !important;
        }

        div[data-testid="stButton"] button,
        div[data-testid="stFormSubmitButton"] button,
        button[kind="secondary"],
        button[data-testid="baseButton-secondary"] {
            width: 100%;
            height: 3.5rem;
            border: none;
            border-radius: 18px;
            font-size: 1rem;
            font-weight: 800;
            letter-spacing: 0.02em;
            color: #ffffff !important;
            background: linear-gradient(135deg, #f97316 0%, #fb7185 100%) !important;
            box-shadow: 0 18px 34px rgba(249, 115, 22, 0.28);
            transition: transform 180ms ease, box-shadow 180ms ease, filter 180ms ease;
        }

        div[data-testid="stButton"] button,
        div[data-testid="stFormSubmitButton"] button,
        button[kind="secondary"],
        button[data-testid="baseButton-secondary"],
        div[data-testid="stButton"] button *,
        div[data-testid="stFormSubmitButton"] button * {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
            opacity: 1 !important;
        }

        div[data-testid="stButton"] button p,
        div[data-testid="stButton"] button span,
        div[data-testid="stButton"] button div,
        div[data-testid="stFormSubmitButton"] button p,
        div[data-testid="stFormSubmitButton"] button span,
        div[data-testid="stFormSubmitButton"] button div {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
        }

        div[data-testid="stButton"] button:hover,
        div[data-testid="stFormSubmitButton"] button:hover,
        button[kind="secondary"]:hover,
        button[data-testid="baseButton-secondary"]:hover {
            transform: translateY(-2px);
            box-shadow: 0 22px 40px rgba(249, 115, 22, 0.34);
            filter: brightness(1.04);
        }

        .result-card {
            margin-top: 1.5rem;
            padding: 1.4rem 1.5rem;
            background: linear-gradient(135deg, #06b6d4 0%, #0ea5a4 100%);
            box-shadow: 0 18px 34px rgba(6, 18, 30, 0.18);
            color: #ffffff;
            box-shadow: 0 24px 44px rgba(17, 24, 37, 0.24);
            animation: popin 260ms ease-out;
        }

            box-shadow: 0 26px 46px rgba(6, 18, 30, 0.22);
            filter: brightness(1.06);
            to { transform: translateY(0); opacity: 1; }
        }

        .result-label {
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.12em;
            color: rgba(255, 255, 255, 0.72);
            margin-bottom: 0.5rem;
            font-weight: 700;
        }

        .result-value {
            font-size: clamp(2rem, 3vw, 3rem);
            line-height: 1.05;
            font-weight: 800;
            color: #ffffff;
        }

        .result-note {
            margin-top: 0.55rem;
            font-size: 1rem;
            line-height: 1.5;
            color: rgba(255, 255, 255, 0.84);
        }

        .decision-pill {
            display: inline-flex;
            align-items: center;
            margin-top: 1rem;
            padding: 0.7rem 1rem;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.14);
            color: #ffffff;
            font-weight: 700;
        }

        .insight-band {
            display: grid;
            grid-template-columns: 88px 1fr;
            gap: 1rem;
            align-items: center;
            margin-top: 1.4rem;
            padding: 1rem 1.1rem;
            border-radius: 22px;
            background: rgba(255, 255, 255, 0.72);
            border: 1px solid rgba(35, 45, 67, 0.08);
        }

        .insight-icon {
            width: 88px;
            height: 88px;
            border-radius: 22px;
            overflow: hidden;
            box-shadow: 0 14px 28px rgba(25, 36, 50, 0.14);
        }

        .insight-title {
            color: #10131a;
            font-size: 1.1rem;
            font-weight: 800;
            margin: 0;
        }

        .insight-copy {
            margin-top: 0.35rem;
            color: rgba(16, 19, 26, 0.72);
            line-height: 1.5;
        }

        .soft-chips {
            display: flex;
            flex-wrap: wrap;
            gap: 0.65rem;
            margin-top: 1rem;
        }

        .soft-chip {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            padding: 0.58rem 0.85rem;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.8);
            color: #1a1d24;
            font-weight: 700;
            font-size: 0.9rem;
            border: 1px solid rgba(35, 45, 67, 0.08);
        }

        .mini-stat-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.75rem;
            margin-top: 1rem;
        }

        .mini-stat {
            border-radius: 20px;
            padding: 0.9rem 1rem;
            background: rgba(255, 255, 255, 0.76);
            border: 1px solid rgba(35, 45, 67, 0.08);
        }

        .mini-stat-label {
            display: block;
            color: rgba(16, 19, 26, 0.6);
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.09em;
        }

        .mini-stat-value {
            display: block;
            margin-top: 0.35rem;
            color: #10131a;
            font-size: 1.05rem;
            font-weight: 800;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-shell">
        <div class="app-title">DemandIQ <br><h2> AI-Powered Demand Forecasting & Business Insights Platform</h2></div>
    </div>
    """,
    unsafe_allow_html=True,
)

def make_inline_svg(label, colors, symbol):
    primary, secondary, accent = colors
    svg = f"""
    <svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 120' width='120' height='120'>
        <defs>
            <linearGradient id='bg' x1='0%' y1='0%' x2='100%' y2='100%'>
                <stop offset='0%' stop-color='{primary}'/>
                <stop offset='100%' stop-color='{secondary}'/>
            </linearGradient>
            <linearGradient id='accent' x1='0%' y1='0%' x2='100%' y2='100%'>
                <stop offset='0%' stop-color='{accent}'/>
                <stop offset='100%' stop-color='{secondary}' stop-opacity='0.2'/>
            </linearGradient>
        </defs>
        <rect width='120' height='120' rx='26' fill='url(#bg)'/>
        <circle cx='86' cy='34' r='20' fill='rgba(255,255,255,0.18)'/>
        <circle cx='34' cy='88' r='24' fill='rgba(255,255,255,0.12)'/>
        <path d='M26 73 C42 55, 53 49, 63 58 S85 84, 99 47' fill='none' stroke='white' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>
        <path d='M28 32 h56 v16 h-56z' fill='rgba(255,255,255,0.18)'/>
        <text x='60' y='78' text-anchor='middle' font-family='Arial, sans-serif' font-size='34' font-weight='700' fill='white'>{symbol}</text>
        <text x='60' y='106' text-anchor='middle' font-family='Arial, sans-serif' font-size='12' font-weight='700' fill='rgba(255,255,255,0.84)'>{label}</text>
    </svg>
    """
    return "data:image/svg+xml;utf8," + urllib.parse.quote(svg)

with st.form("forecast_form", clear_on_submit=False):
    row1_left, row1_right = st.columns(2)
    with row1_left:
        st.markdown('<span class="field-label">Yesterday Sales</span>', unsafe_allow_html=True)
        lag_1 = st.number_input("Yesterday Sales", min_value=0.0, step=1.0, format="%.2f", label_visibility="collapsed")
    with row1_right:
        st.markdown('<span class="field-label">2 Days Ago Sales</span>', unsafe_allow_html=True)
        lag_2 = st.number_input("2 Days Ago Sales", min_value=0.0, step=1.0, format="%.2f", label_visibility="collapsed")

    row2_left, row2_right = st.columns(2)
    with row2_left:
        st.markdown('<span class="field-label">3 Days Ago Sales</span>', unsafe_allow_html=True)
        lag_3 = st.number_input("3 Days Ago Sales", min_value=0.0, step=1.0, format="%.2f", label_visibility="collapsed")
    with row2_right:
        st.markdown('<span class="field-label">Calendar Day</span>', unsafe_allow_html=True)
        day = st.number_input("Calendar Day", min_value=1, max_value=31, step=1, label_visibility="collapsed")

    st.markdown('<span class="field-label">Month</span>', unsafe_allow_html=True)
    month = st.number_input("Month", min_value=1, max_value=12, step=1, label_visibility="collapsed")

    submitted = st.form_submit_button("Predict demand")

if submitted:
    data = {
        "lag_1": lag_1,
        "lag_2": lag_2,
        "lag_3": lag_3,
        "day": day,
        "month": month,
    }

    result = predict(data)

    if result["decision"] == "Increase stock":
        icon_src = make_inline_svg("UP", ("#f59e0b", "#ef4444", "#f97316"), "▲")
        insight_title = "Demand is running hot"
        insight_copy = "The forecast is high enough that extra stock would reduce the risk of running out."
        chip_text = "Higher inventory pressure"
    elif result["decision"] == "Reduce stock":
        icon_src = make_inline_svg("LOW", ("#38bdf8", "#2563eb", "#0ea5e9"), "▼")
        insight_title = "Demand is softer than usual"
        insight_copy = "The model is signaling a lighter period, so carrying less stock may be safer."
        chip_text = "Lower inventory pressure"
    else:
        icon_src = make_inline_svg("OK", ("#34d399", "#059669", "#10b981"), "●")
        insight_title = "Demand looks stable"
        insight_copy = "The forecast is in a balanced range, so keeping stock steady makes sense."
        chip_text = "Balanced inventory"

    st.markdown(
        f"""
        <div class="result-card">
            <div class="insight-band">
                <img class="insight-icon" src="{icon_src}" alt="Forecast illustration" />
                <div>
                    <p class="insight-title">{insight_title}</p>
                    <div class="insight-copy">{insight_copy}</div>
                </div>
            </div>
            <div class="result-label">Predicted sales</div>
            <div class="result-value">{result['predicted_sales']:.2f}</div>
            <div class="decision-pill">Inventory decision: {result['decision']}</div>
            <div class="soft-chips">
                <div class="soft-chip">{chip_text}</div>
                <div class="soft-chip">Recent sales + calendar signals</div>
            </div>
            <div class="mini-stat-grid">
                <div class="mini-stat"><span class="mini-stat-label">Yesterday</span><span class="mini-stat-value">{lag_1:.0f}</span></div>
                <div class="mini-stat"><span class="mini-stat-label">2 days ago</span><span class="mini-stat-value">{lag_2:.0f}</span></div>
                <div class="mini-stat"><span class="mini-stat-label">3 days ago</span><span class="mini-stat-value">{lag_3:.0f}</span></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )