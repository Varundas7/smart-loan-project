import streamlit as st


def apply_enterprise_theme():
    """Applies a clean Samsung / HP inspired enterprise design system."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        /* Global Font & Canvas */
        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #111827;
        }

        .stApp {
            background-color: #F5F7FA;
        }

        /* Remove Default Streamlit Developer Chrome */
        [data-testid="stDecoration"] { display: none !important; }
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        [data-testid="stToolbar"] { visibility: hidden; }

        /* Page Container Width & Spacing */
        .block-container {
            max-width: 1220px;
            padding-top: 1.5rem;
            padding-bottom: 4rem;
        }

        /* Top Corporate Navbar */
        .enterprise-navbar {
            background: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 12px;
            padding: 0.9rem 1.75rem;
            margin-bottom: 1.4rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 1px 3px rgba(16, 24, 40, 0.04);
        }
        .brand-logo {
            font-size: 1.15rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: #1428A0;
        }
        .brand-logo span {
            color: #111827;
            font-weight: 600;
        }
        .nav-badge {
            background: #EEF4FF;
            color: #0066CC;
            font-size: 0.78rem;
            font-weight: 600;
            padding: 0.35rem 0.9rem;
            border-radius: 9999px;
            letter-spacing: 0.01em;
        }

        /* Hero Banner */
        .hero-banner {
            background: linear-gradient(135deg, #0F172A 0%, #1428A0 65%, #0066CC 100%);
            border-radius: 16px;
            padding: 2.6rem 3rem;
            color: #FFFFFF;
            margin-bottom: 1.85rem;
            box-shadow: 0 10px 25px -5px rgba(20, 40, 160, 0.18);
        }
        .hero-eyebrow {
            text-transform: uppercase;
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.1em;
            color: #93C5FD;
            margin-bottom: 0.55rem;
        }
        .hero-title {
            font-size: 2.1rem;
            font-weight: 700;
            letter-spacing: -0.03em;
            line-height: 1.2;
            margin: 0 0 0.7rem 0;
            color: #FFFFFF;
        }
        .hero-subtitle {
            font-size: 1rem;
            line-height: 1.6;
            color: #E2E8F0;
            max-width: 680px;
            margin: 0;
        }

        /* Section Header */
        .section-header {
            margin: 1.5rem 0 1rem 0;
            padding-bottom: 0.6rem;
            border-bottom: 1px solid #E5E7EB;
        }
        .section-header h3 {
            font-size: 1.15rem;
            font-weight: 700;
            color: #111827;
            margin: 0;
            letter-spacing: -0.01em;
        }
        .section-header p {
            font-size: 0.88rem;
            color: #6B7280;
            margin: 0.2rem 0 0 0;
        }

        /* Elevated White Cards for Forms & Uploaders */
        [data-testid="stForm"], [data-testid="stFileUploader"] {
            background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 14px;
            padding: 1.6rem;
            box-shadow: 0 1px 3px rgba(16, 24, 40, 0.05);
        }

        /* KPI Metric Cards */
        [data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 12px;
            padding: 1.1rem 1.25rem;
            box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04);
        }
        [data-testid="stMetricLabel"] {
            font-size: 0.8rem;
            font-weight: 600;
            color: #6B7280;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        [data-testid="stMetricValue"] {
            font-size: 1.6rem;
            font-weight: 700;
            color: #111827;
            letter-spacing: -0.02em;
        }

        /* Pill-Shaped Enterprise Buttons */
        div.stButton > button,
        div[data-testid="stFormSubmitButton"] > button,
        div[data-testid="stDownloadButton"] > button {
            background-color: #0066CC;
            color: #FFFFFF;
            border: none;
            border-radius: 9999px;
            padding: 0.58rem 1.75rem;
            font-weight: 600;
            font-size: 0.9rem;
            letter-spacing: 0.01em;
            transition: all 0.2s ease;
            box-shadow: 0 2px 6px rgba(0, 102, 204, 0.22);
        }
        div.stButton > button:hover,
        div[data-testid="stFormSubmitButton"] > button:hover,
        div[data-testid="stDownloadButton"] > button:hover {
            background-color: #004C99;
            color: #FFFFFF;
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(0, 102, 204, 0.3);
        }

        /* Clean Tabs */
        button[data-baseweb="tab"] {
            font-weight: 600;
            font-size: 0.92rem;
            color: #4B5563;
            padding: 0.65rem 1.25rem;
        }
        button[data-baseweb="tab"][aria-selected="true"] {
            color: #0066CC;
        }

        /* Input & Select Borders */
        div[data-baseweb="input"] > div, div[data-baseweb="select"] > div {
            border-radius: 8px !important;
            border-color: #D1D5DB !important;
            background-color: #FFFFFF !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header(
    brand="SMARTLOAN",
    sub_brand="ENTERPRISE",
    badge="AI Credit Risk & Underwriting Suite",
    eyebrow="Automated Credit Intelligence",
    title="Precision Loan Eligibility & Risk Assessment",
    subtitle=(
        "Evaluate borrower creditworthiness in real time with machine learning scoring, "
        "SHAP explainability breakdowns, and instant audit-ready PDF documentation."
    ),
):
    """Renders the top corporate navbar and hero banner."""
    st.markdown(
        f"""
        <div class="enterprise-navbar">
            <div class="brand-logo">{brand} <span>{sub_brand}</span></div>
            <div class="nav-badge">{badge}</div>
        </div>

        <div class="hero-banner">
            <div class="hero-eyebrow">{eyebrow}</div>
            <h1 class="hero-title">{title}</h1>
            <p class="hero-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_header(title: str, subtitle: str = ""):
    """Renders a clean enterprise section divider."""
    sub_html = f"<p>{subtitle}</p>" if subtitle else ""
    st.markdown(
        f"""
        <div class="section-header">
            <h3>{title}</h3>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_decision_card(approved: bool, title: str = None, details: str = None):
    """Renders a structured underwriting decision card instead of raw st.success/st.error."""
    if approved:
        card_title = title or "Application Approved"
        card_details = details or (
            "Applicant meets credit score, debt-to-income, and collateral underwriting thresholds."
        )
        st.markdown(
            f"""
            <div style="background:#ECFDF5; border:1px solid #A7F3D0; border-left:5px solid #059669;
                        border-radius:12px; padding:1.25rem 1.5rem; margin:1rem 0;">
                <div style="font-size:0.75rem; font-weight:700; color:#059669; text-transform:uppercase; letter-spacing:0.06em;">
                    Underwriting Decision
                </div>
                <div style="font-size:1.3rem; font-weight:700; color:#065F46; margin-top:0.2rem;">
                    {card_title}
                </div>
                <div style="font-size:0.92rem; color:#047857; margin-top:0.25rem;">
                    {card_details}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        card_title = title or "Application Declined — High Risk Profile"
        card_details = details or (
            "Review the SHAP risk factor breakdown below for primary decline drivers."
        )
        st.markdown(
            f"""
            <div style="background:#FEF2F2; border:1px solid #FECACA; border-left:5px solid #DC2626;
                        border-radius:12px; padding:1.25rem 1.5rem; margin:1rem 0;">
                <div style="font-size:0.75rem; font-weight:700; color:#DC2626; text-transform:uppercase; letter-spacing:0.06em;">
                    Underwriting Decision
                </div>
                <div style="font-size:1.3rem; font-weight:700; color:#991B1B; margin-top:0.2rem;">
                    {card_title}
                </div>
                <div style="font-size:0.92rem; color:#B91C1C; margin-top:0.25rem;">
                    {card_details}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def get_option_menu_styles():
    """Returns clean Samsung/HP styling for streamlit-option-menu."""
    return {
        "container": {
            "padding": "0.35rem",
            "background-color": "#FFFFFF",
            "border": "1px solid #E5E7EB",
            "border-radius": "12px",
            "margin-bottom": "1.5rem",
        },
        "icon": {"color": "#0066CC", "font-size": "15px"},
        "nav-link": {
            "font-size": "14px",
            "font-weight": "500",
            "color": "#374151",
            "border-radius": "8px",
            "padding": "0.55rem 1rem",
        },
        "nav-link-selected": {
            "background-color": "#1428A0",
            "color": "#FFFFFF",
            "font-weight": "600",
        },
    }
