
import streamlit as st

def apply_custom_css_v2():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

        :root {
            --bg-color: #111111; /* Neutral Dark */
            --card-bg: #1a1a1a;
            --text-primary: #ededed;
            --text-secondary: #a0a0a0;
            --border-color: #333333;
            --accent-color: #6366f1; /* Keep accent for buttons/text */
        }

        /* Global Settings */
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif; 
            color: var(--text-primary);
            background-color: var(--bg-color);
        }

        /* Main App Background - Aggressive Reset */
        html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
            background-color: #111111 !important;
            background-image: none !important;
            background: #111111 !important;
            box-shadow: none !important;
        }

        /* Remove any pseudo-element gradients */
        .stApp::before, .stApp::after, 
        [data-testid="stAppViewContainer"]::before, [data-testid="stAppViewContainer"]::after {
            content: none !important;
            background: none !important;
            display: none !important;
        }

        /* Hide Streamlit Header/Decoration Strip */
        header[data-testid="stHeader"], div[class*="stDecoration"] {
            visibility: hidden !important;
            display: none !important;
            height: 0 !important;
        }

        /* Headings */
        h1, h2, h3 {
            color: var(--text-primary);
            font-weight: 700;
            letter-spacing: -0.02em;
        }
        
        h1 {
            color: var(--accent-color);
        }

        /* Input Fields */
        .stTextInput > div > div > input, 
        .stSelectbox > div > div > div, 
        .stNumberInput > div > div > input {
            background-color: var(--card-bg);
            border: 1px solid var(--border-color);
            color: var(--text-primary);
            border-radius: 8px;
        }
        
        .stTextInput > div > div > input:focus, 
        .stSelectbox > div > div > div:focus-within, 
        .stNumberInput > div > div > input:focus {
            border-color: var(--accent-color);
            box-shadow: none !important; /* Remove glow on focus too if desired, or keep subtle */
        }

        /* Form / Card Container */
        [data-testid="stForm"], [data-testid="stExpander"] {
            background: var(--card-bg);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 2rem;
            box-shadow: none !important; 
        }

        /* Buttons */
        div.stButton > button {
            background: var(--accent-color);
            color: white;
            border: none;
            padding: 0.75rem 1.5rem;
            border-radius: 8px;
            font-weight: 600;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 1rem;
            border-bottom: 1px solid var(--border-color);
        }
        
        .stTabs [data-baseweb="tab"] {
            background-color: transparent;
            color: var(--text-secondary);
        }
        
        .stTabs [aria-selected="true"] {
            color: var(--accent-color) !important;
            border-bottom-color: var(--accent-color) !important;
        }
        
        /* Metric Value */
        [data-testid="stMetricValue"] {
            color: var(--accent-color);
        }

        </style>
    """, unsafe_allow_html=True)
