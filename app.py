# ============================================================
# AI TRADING SYSTEM PRO
# P1 UI + P2 Yahoo Finance / AI ML Functionality
# ============================================================

from pathlib import Path
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
import io
import hashlib
import hmac
import secrets
import sqlite3

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# Keep Plotly visualizations consistent with the black-and-gold UI theme.
px.defaults.template = "plotly_dark"
import streamlit as st
import yfinance as yf

import random
import math

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI Trading System Pro",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# PATHS
# ============================================================

BASE = Path(__file__).resolve().parent
DB = BASE / "ai_trading.db"
LOGO_PATH = BASE / "assets" / "logo.png"



# ============================================================
# P1 STYLE UI - PROFESSIONAL LIGHT THEME
# ============================================================

st.markdown(
    """
    <style>
    :root {
        --gold: #d4af37;
        --gold-light: #f4d675;
        --gold-dark: #9f7f19;
        --bg: #090909;
        --panel: #141414;
        --panel-soft: #1b1b1b;
        --border: #34302a;
        --text: #f5f1e6;
        --muted: #b7b0a0;
    }

    html, body, [data-testid="stAppViewContainer"],
    .stApp, [data-testid="stMain"], [data-testid="stHeader"] {
        background: var(--bg) !important;
        color: var(--text) !important;
        color-scheme: dark !important;
    }

    [data-testid="stMain"] h1, [data-testid="stMain"] h2,
    [data-testid="stMain"] h3, [data-testid="stMain"] h4,
    [data-testid="stMain"] p, [data-testid="stMain"] label,
    [data-testid="stMain"] li, [data-testid="stMain"] span {
        color: var(--text);
        text-shadow: none !important;
    }

    [data-testid="stMain"] a { color: var(--gold-light) !important; }

    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] > div {
        background: #101010 !important;
        border-right: 1px solid var(--border) !important;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] span {
        color: var(--text) !important;
    }

    .sidebar-brand {
        padding: 4px 2px 14px;
        border-bottom: 1px solid var(--border);
        margin-bottom: 14px;
    }
    .sidebar-brand-title {
        font-size: 20px; font-weight: 800; color: var(--gold-light) !important;
        line-height: 1.1;
    }
    .sidebar-brand-subtitle {
        font-size: 12px; color: var(--muted) !important; margin-top: 5px;
    }
    .sidebar-account {
        background: var(--panel) !important; border: 1px solid var(--border);
        border-radius: 12px; padding: 12px; margin-bottom: 14px;
    }
    .sidebar-account-name { font-size: 14px; font-weight: 750; color: var(--gold-light) !important; }
    .sidebar-account-meta { font-size: 12px; color: var(--muted) !important; margin-top: 3px; }

    section[data-testid="stSidebar"] [data-testid="stRadio"] > label {
        font-size: 12px !important; font-weight: 700 !important; color: var(--muted) !important;
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] { gap: 6px !important; }
    section[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radio"] {
        background: #171717 !important; border: 1px solid #35312a !important;
        border-radius: 10px !important; padding: 8px 10px !important; min-height: 38px !important;
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radio"]:hover {
        border-color: var(--gold) !important; background: #242016 !important;
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radio"][aria-checked="true"] {
        background: #332a12 !important; border-color: var(--gold) !important;
        box-shadow: inset 3px 0 0 var(--gold);
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radio"][aria-checked="true"] p,
    section[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radio"][aria-checked="true"] span {
        color: var(--gold-light) !important;
    }

    input, textarea, [data-baseweb="select"] > div,
    [data-testid="stNumberInput"] > div, [data-testid="stDateInput"] > div,
    [data-testid="stTimeInput"] > div {
        background: #181818 !important; color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
        border-color: #48402e !important; border-radius: 8px !important;
    }
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background: #181818 !important; color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
    }
    [data-baseweb="popover"], [role="listbox"], [role="option"] {
        background: #191919 !important; color: var(--text) !important;
    }
    [role="option"]:hover { background: #332a12 !important; }

    .stButton > button, [data-testid="stDownloadButton"] button,
    button[kind="primary"] {
        background: linear-gradient(135deg, #d4af37, #a8841f) !important;
        color: #111111 !important; border: 1px solid var(--gold) !important;
        border-radius: 9px !important; font-weight: 800 !important; min-height: 40px !important;
    }
    .stButton > button:hover, [data-testid="stDownloadButton"] button:hover,
    button[kind="primary"]:hover {
        background: var(--gold-light) !important; color: #000000 !important;
        border-color: var(--gold-light) !important;
    }
    button[kind="secondary"] {
        background: #1b1b1b !important; color: var(--gold-light) !important;
        border: 1px solid var(--gold-dark) !important;
    }

    .brand-title { color: var(--gold-light) !important; font-size: 38px; font-weight: 850; line-height: 1.05; letter-spacing: -0.8px; }
    .brand-subtitle, .page-desc { color: var(--muted) !important; font-size: 14px; margin-top: 6px; }
    .page-kicker { color: var(--gold) !important; font-size: 13px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; }
    .page-title { color: var(--gold-light) !important; font-size: 31px; font-weight: 820; margin: 2px 0; }
    .section-title { color: var(--gold-light) !important; font-size: 21px; font-weight: 800; margin: 20px 0 10px; }
    .auth-title { color: var(--gold-light) !important; font-size: 34px; font-weight: 800; text-align: center; margin-bottom: 5px; }
    .auth-subtitle { color: var(--muted) !important; text-align: center; margin-bottom: 25px; }

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #191919, #111111) !important;
        color: var(--text) !important; border: 1px solid #4a3d1c !important;
        border-radius: 14px !important; padding: 17px 18px !important;
        min-height: 95px !important; box-shadow: 0 6px 20px rgba(0,0,0,.24) !important;
        transition: box-shadow .15s ease, transform .15s ease;
    }
    [data-testid="stMetric"]:hover { border-color: var(--gold) !important; transform: translateY(-1px); }
    [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p { color: var(--muted) !important; }
    [data-testid="stMetricValue"], [data-testid="stMetricValue"] div { color: var(--gold-light) !important; }

    [data-testid="stDataFrame"], [data-testid="stTable"] {
        background: var(--panel) !important; border: 1px solid var(--border) !important; border-radius: 10px !important;
    }
    [data-testid="stPlotlyChart"] {
        border: 1px solid #40371f; border-radius: 14px; padding: 8px; background: #121212;
    }

    .admin-hero {
        display: flex; align-items: center; gap: 16px; padding: 22px 24px;
        margin: 8px 0 18px; border: 1px solid #57471e; border-radius: 18px;
        background: linear-gradient(120deg, #201b0e 0%, #121212 75%);
        box-shadow: 0 8px 24px rgba(0,0,0,.30);
    }
    .admin-hero-icon {
        display: flex; align-items: center; justify-content: center; width: 58px; height: 58px;
        flex: 0 0 58px; border-radius: 15px; background: #332a12;
        border: 1px solid var(--gold-dark); font-size: 29px;
    }
    .admin-hero-copy { flex: 1; min-width: 0; }
    .admin-hero-eyebrow { color: var(--gold) !important; text-transform: uppercase; letter-spacing: 1.4px; font-size: 10px; font-weight: 800; margin-bottom: 5px; }
    .admin-hero-title { color: var(--gold-light) !important; font-size: clamp(23px, 2.4vw, 31px); line-height: 1.15; font-weight: 850; margin: 0; }
    .admin-hero-subtitle { color: var(--muted) !important; font-size: 13px; margin-top: 7px; }
    .admin-hero-badge { flex: 0 0 auto; color: var(--gold-light); background: #332a12; border: 1px solid var(--gold-dark); border-radius: 999px; padding: 7px 11px; font-size: 11px; font-weight: 800; white-space: nowrap; }

    [data-testid="stTabs"] > div:first-child {
        gap: 7px; border-bottom: 1px solid var(--border); margin-bottom: 18px;
    }
    [data-testid="stTabs"] button[role="tab"] {
        background: #171717 !important; border: 1px solid #3d3522 !important;
        color: var(--muted) !important; border-radius: 10px 10px 0 0;
        padding: 10px 14px; font-weight: 700;
    }
    [data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
        background: #332a12 !important; border-color: var(--gold) !important;
        color: var(--gold-light) !important;
    }

    [data-testid="stAlert"] { background: #19160e !important; border: 1px solid #5b4820 !important; color: var(--text) !important; }
    [data-testid="stExpander"] { background: #151515 !important; border: 1px solid var(--border) !important; border-radius: 10px !important; }
    [data-testid="stForm"] { background: #141414 !important; border: 1px solid var(--border) !important; padding: 16px !important; border-radius: 12px !important; }
    [data-testid="stCheckbox"] label, [data-testid="stRadio"] label { color: var(--text) !important; }
    [data-testid="stProgressBar"] > div > div { background: var(--gold) !important; }

    hr { border: 0 !important; border-top: 1px solid var(--border) !important; }
    [data-testid="stMain"], [data-testid="stSidebar"], [data-testid="stAppViewContainer"] {
        filter: none !important; backdrop-filter: none !important; -webkit-backdrop-filter: none !important;
    }
    @media (max-width: 700px) {
        .admin-hero { padding: 16px; gap: 11px; align-items: flex-start; }
        .admin-hero-icon { width: 44px; height: 44px; flex-basis: 44px; font-size: 23px; }
        .admin-hero-badge { display: none; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# DATABASE
# ============================================================

def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE COLLATE NOCASE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            phone TEXT,
            city TEXT,
            security_question TEXT,
            security_answer_hash TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            symbol TEXT NOT NULL,
            buy_price REAL DEFAULT 0,
            quantity INTEGER DEFAULT 1,
            current_price REAL,
            signal TEXT,
            confidence REAL,
            model TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS watchlist (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            symbol TEXT NOT NULL,
            UNIQUE(user_id, symbol),
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS portfolio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            symbol TEXT NOT NULL,
            buy_price REAL NOT NULL,
            quantity INTEGER NOT NULL,
            UNIQUE(user_id, symbol),
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
        )
        """
    )

    # Safe migrations for prediction verification (preserve existing records).
    existing_prediction_cols = {
        row["name"] for row in conn.execute("PRAGMA table_info(predictions)").fetchall()
    }
    for col_name, col_def in {
        "market_data_date": "TEXT",
        "actual_trading_date": "TEXT",
        "actual_close": "REAL",
        "verification_result": "TEXT",
    }.items():
        if col_name not in existing_prediction_cols:
            conn.execute(f"ALTER TABLE predictions ADD COLUMN {col_name} {col_def}")

    conn.commit()

    # Academic/admin account from P1 functionality.
    admin_email = "admin@aitrading.local"
    if not conn.execute(
        "SELECT 1 FROM users WHERE email = ?", (admin_email,)
    ).fetchone():
        conn.execute(
            """
            INSERT INTO users
            (full_name, email, password_hash, role, phone, city,
             security_question, security_answer_hash)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "Administrator",
                admin_email,
                hash_value("Admin@123"),
                "admin",
                "",
                "",
                "Default",
                hash_value("admin"),
            ),
        )
        conn.commit()

    return conn


# ============================================================
# SECURITY
# ============================================================

def hash_value(value, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    digest = hashlib.pbkdf2_hmac(
        "sha256",
        value.encode("utf-8"),
        salt.encode("utf-8"),
        150000,
    )

    return f"{salt}${digest.hex()}"


def verify_value(value, stored):
    try:
        salt, expected = stored.split("$", 1)
        digest = hashlib.pbkdf2_hmac(
            "sha256",
            value.encode("utf-8"),
            salt.encode("utf-8"),
            150000,
        )
        return hmac.compare_digest(digest.hex(), expected)
    except Exception:
        return False


def create_user(
    full_name,
    email,
    password,
    phone,
    city,
    security_question,
    security_answer,
):
    conn = db()

    try:
        conn.execute(
            """
            INSERT INTO users
            (full_name, email, password_hash, role, phone, city,
             security_question, security_answer_hash)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                full_name.strip(),
                email.strip().lower(),
                hash_value(password),
                "user",
                phone.strip(),
                city.strip(),
                security_question,
                hash_value(security_answer.strip().lower()),
            ),
        )
        conn.commit()
        return True, "Registration successful."
    except sqlite3.IntegrityError:
        return False, "This email is already registered."
    finally:
        conn.close()


def authenticate(email, password):
    conn = db()
    row = conn.execute(
        "SELECT * FROM users WHERE email = ?",
        (email.strip().lower(),),
    ).fetchone()
    conn.close()

    if row and verify_value(password, row["password_hash"]):
        return dict(row)

    return None


def reset_password(email, security_answer, new_password):
    conn = db()

    row = conn.execute(
        "SELECT * FROM users WHERE email = ?",
        (email.strip().lower(),),
    ).fetchone()

    if not row:
        conn.close()
        return False, "Account not found."

    if not verify_value(
        security_answer.strip().lower(),
        row["security_answer_hash"],
    ):
        conn.close()
        return False, "Security answer is incorrect."

    conn.execute(
        "UPDATE users SET password_hash = ? WHERE id = ?",
        (hash_value(new_password), row["id"]),
    )
    conn.commit()
    conn.close()

    return True, "Password reset successful."


def query_df(sql, params=()):
    conn = db()
    frame = pd.read_sql_query(sql, conn, params=params)
    conn.close()
    return frame


def execute(sql, params=()):
    conn = db()
    cur = conn.execute(sql, params)
    conn.commit()
    value = cur.lastrowid
    conn.close()
    return value


# ============================================================
# YAHOO FINANCE DATA - P2 FUNCTIONALITY
# ============================================================

@st.cache_data(ttl=300)
def get_data(symbol):
    try:
        df = yf.download(
            symbol,
            period="2y",
            interval="1d",
            auto_adjust=False,
            progress=False,
        )

        if df is None or df.empty:
            return pd.DataFrame()

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        df = df.reset_index()

        required = [
            "Date",
            "Open",
            "High",
            "Low",
            "Close",
            "Volume",
        ]

        if any(col not in df.columns for col in required):
            return pd.DataFrame()

        for col in ["Open", "High", "Low", "Close", "Volume"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        df.dropna(subset=["Close"], inplace=True)
        return df

    except Exception:
        return pd.DataFrame()


def add_indicators(df):
    df = df.copy()

    df["SMA_20"] = df["Close"].rolling(20).mean()
    df["SMA_50"] = df["Close"].rolling(50).mean()

    delta = df["Close"].diff()

    gain = delta.where(delta > 0, 0).rolling(14).mean()
    loss = -delta.where(delta < 0, 0).rolling(14).mean()
    loss = loss.replace(0, np.nan)

    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))

    ema12 = df["Close"].ewm(span=12, adjust=False).mean()
    ema26 = df["Close"].ewm(span=26, adjust=False).mean()

    df["MACD"] = ema12 - ema26

    return df


def create_target(df):
    df = df.copy()

    df["Future"] = df["Close"].shift(-1)
    df.dropna(subset=["Future"], inplace=True)

    df["Target"] = 1
    df.loc[df["Future"] > df["Close"], "Target"] = 2
    df.loc[df["Future"] < df["Close"], "Target"] = 0

    return df


def get_signal(prediction):
    """Translate the ML model's predicted next-session movement into a label."""
    if prediction == 2:
        return "🟢 BUY"
    if prediction == 0:
        return "🔴 SELL"
    return "🟡 HOLD"


def get_investment_action(current_value, investment):
    """Apply the project rule: profit means SELL; break-even/loss means HOLD."""
    if current_value is None or investment is None:
        return "⚪ N/A"
    try:
        current_value = float(current_value)
        investment = float(investment)
    except (TypeError, ValueError):
        return "⚪ N/A"
    if not np.isfinite(current_value) or not np.isfinite(investment):
        return "⚪ N/A"
    # Compare rounded currency values to avoid floating-point noise.
    if round(current_value, 2) > round(investment, 2):
        return "🔴 SELL"
    return "🟡 HOLD"


class PurePythonRandomForest:
    """Random Forest classifier implemented in Python without scikit-learn."""

    def __init__(self, n_estimators=100, max_depth=8,
                 min_samples_split=6, min_samples_leaf=3, random_state=42):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.random_state = random_state
        self.trees = []
        self.classes_ = []

    @staticmethod
    def _gini(labels):
        if not labels:
            return 0.0
        counts = {}
        for value in labels:
            counts[value] = counts.get(value, 0) + 1
        n = len(labels)
        return 1.0 - sum((count / n) ** 2 for count in counts.values())

    def _leaf(self, labels):
        counts = {cls: 0 for cls in self.classes_}
        for value in labels:
            counts[value] += 1
        total = max(len(labels), 1)
        return {"leaf": True, "probabilities": {
            cls: counts[cls] / total for cls in self.classes_
        }}

    def _build_tree(self, rows, labels, depth, rng):
        if (depth >= self.max_depth or len(rows) < self.min_samples_split
                or len(set(labels)) <= 1):
            return self._leaf(labels)

        feature_count = len(rows[0])
        feature_indices = rng.sample(
            range(feature_count), min(feature_count, max(1, int(math.sqrt(feature_count))))
        )
        parent_impurity = self._gini(labels)
        best = None
        best_impurity = float("inf")

        for feature in feature_indices:
            values = sorted({row[feature] for row in rows})
            if len(values) < 2:
                continue
            thresholds = [(values[i] + values[i + 1]) / 2
                          for i in range(len(values) - 1)]
            if len(thresholds) > 12:
                thresholds = sorted(rng.sample(thresholds, 12))
            for threshold in thresholds:
                left_idx = [i for i, row in enumerate(rows) if row[feature] <= threshold]
                right_idx = [i for i, row in enumerate(rows) if row[feature] > threshold]
                if (len(left_idx) < self.min_samples_leaf
                        or len(right_idx) < self.min_samples_leaf):
                    continue
                left_labels = [labels[i] for i in left_idx]
                right_labels = [labels[i] for i in right_idx]
                impurity = (
                    len(left_labels) * self._gini(left_labels)
                    + len(right_labels) * self._gini(right_labels)
                ) / len(labels)
                if impurity < best_impurity:
                    best_impurity = impurity
                    best = (feature, threshold, left_idx, right_idx)

        if best is None or best_impurity >= parent_impurity:
            return self._leaf(labels)

        feature, threshold, left_idx, right_idx = best
        return {
            "leaf": False,
            "feature": feature,
            "threshold": threshold,
            "left": self._build_tree([rows[i] for i in left_idx],
                                     [labels[i] for i in left_idx], depth + 1, rng),
            "right": self._build_tree([rows[i] for i in right_idx],
                                      [labels[i] for i in right_idx], depth + 1, rng),
        }

    def fit(self, X, y):
        rows = X.values.tolist()
        labels = [int(value) for value in y.tolist()]
        if not rows or len(rows) != len(labels):
            raise ValueError("Training features and labels are empty or mismatched.")
        self.classes_ = sorted(set(labels))
        self.trees = []
        rng = random.Random(self.random_state)
        n = len(rows)
        for tree_number in range(self.n_estimators):
            indices = [rng.randrange(n) for _ in range(n)]
            sample_rows = [rows[i] for i in indices]
            sample_labels = [labels[i] for i in indices]
            tree_rng = random.Random(self.random_state + tree_number + 1)
            self.trees.append(self._build_tree(sample_rows, sample_labels, 0, tree_rng))
        return self

    @staticmethod
    def _tree_probabilities(tree, row):
        node = tree
        while not node["leaf"]:
            node = node["left"] if row[node["feature"]] <= node["threshold"] else node["right"]
        return node["probabilities"]

    def predict_proba(self, X):
        results = []
        for row in X.values.tolist():
            totals = {cls: 0.0 for cls in self.classes_}
            for tree in self.trees:
                probs = self._tree_probabilities(tree, row)
                for cls in self.classes_:
                    totals[cls] += probs[cls]
            results.append([totals[cls] / len(self.trees) for cls in self.classes_])
        return results

    def predict(self, X):
        probabilities = self.predict_proba(X)
        return np.asarray([
            self.classes_[max(range(len(row)), key=lambda i: row[i])]
            for row in probabilities
        ], dtype=int)


def create_models():
    """Return the custom pure-Python Random Forest used by this application."""
    return {
        "Random Forest": PurePythonRandomForest(
            n_estimators=100,
            max_depth=8,
            min_samples_split=6,
            min_samples_leaf=3,
            random_state=42,
        )
    }


def calculate_classification_metrics(actual, predicted):
    actual = [int(value) for value in actual]
    predicted = [int(value) for value in predicted]
    if not actual:
        raise ValueError("No observations are available for evaluation.")
    accuracy = sum(a == p for a, p in zip(actual, predicted)) / len(actual)
    classes = sorted(set(actual))
    precision_total = recall_total = f1_total = 0.0
    for cls in classes:
        tp = sum(a == cls and p == cls for a, p in zip(actual, predicted))
        fp = sum(a != cls and p == cls for a, p in zip(actual, predicted))
        fn = sum(a == cls and p != cls for a, p in zip(actual, predicted))
        support = sum(a == cls for a in actual)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        weight = support / len(actual)
        precision_total += precision * weight
        recall_total += recall * weight
        f1_total += f1 * weight
    return {"Accuracy": accuracy, "Precision": precision_total,
            "Recall": recall_total, "F1 Score": f1_total}


def calculate_per_class_metrics(actual, predicted, labels):
    """Per-class precision/recall/F1 for the given label set (actual model predictions)."""
    actual = [int(value) for value in actual]
    predicted = [int(value) for value in predicted]
    metrics = {}
    for cls in labels:
        tp = sum(a == cls and p == cls for a, p in zip(actual, predicted))
        fp = sum(a != cls and p == cls for a, p in zip(actual, predicted))
        fn = sum(a == cls and p != cls for a, p in zip(actual, predicted))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        metrics[cls] = {
            "Precision": precision,
            "Recall": recall,
            "F1 Score": f1,
            "Support": sum(a == cls for a in actual),
        }
    return metrics


def calculate_confusion_matrix(actual, predicted, labels):
    matrix = [[0 for _ in labels] for _ in labels]
    positions = {label: index for index, label in enumerate(labels)}
    for actual_value, predicted_value in zip(actual, predicted):
        if actual_value in positions and predicted_value in positions:
            matrix[positions[actual_value]][positions[predicted_value]] += 1
    return matrix


def train_and_evaluate(X, y):
    """Evaluate on a chronological 80/20 split; no random shuffling."""
    if len(X) != len(y):
        raise ValueError("Features and target must contain the same number of rows.")
    split_index = int(len(X) * 0.80)
    if split_index <= 0 or split_index >= len(X):
        raise ValueError("Not enough historical rows for an 80/20 train-test split.")
    X_train, X_test = X.iloc[:split_index], X.iloc[split_index:]
    y_train, y_test = y.iloc[:split_index], y.iloc[split_index:]
    model_name = "Random Forest"
    model = create_models()[model_name]
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)
    train_predicted = model.predict(X_train)
    metrics = calculate_classification_metrics(y_test.tolist(), predicted.tolist())
    train_metrics = calculate_classification_metrics(y_train.tolist(), train_predicted.tolist())
    labels = [0, 1, 2]
    per_class_test = calculate_per_class_metrics(y_test.tolist(), predicted.tolist(), labels)
    per_class_train = calculate_per_class_metrics(y_train.tolist(), train_predicted.tolist(), labels)
    results_df = pd.DataFrame([{"Model": model_name, **metrics}])
    predictions = {model_name: predicted}
    return (
        X_train,
        X_test,
        y_train,
        y_test,
        results_df,
        predictions,
        model_name,
        train_metrics,
        train_predicted,
        per_class_test,
        per_class_train,
    )


# ============================================================
# PDF REPORT
# ============================================================

def make_pdf(
    symbol,
    current_price,
    buy_price,
    quantity,
    signal,
    confidence,
    best_model,
    results_df,
    latest_row,
):
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=35,
        leftMargin=35,
        topMargin=35,
        bottomMargin=35,
    )

    styles = getSampleStyleSheet()
    story = []

    story.append(
        Paragraph(
            "AI Trading System Pro",
            styles["Title"],
        )
    )
    story.append(
        Paragraph(
            "Stock Management AI Trading",
            styles["Heading2"],
        )
    )
    story.append(Spacer(1, 15))

    details = [
        ["Stock", symbol],
        ["Latest Available Price", f"₹{current_price:,.2f}"],
        ["Buy Price", f"₹{buy_price:,.2f}"],
        ["Quantity", str(quantity)],
        ["ML Market Prediction", signal],
        ["Portfolio Action", get_investment_action(current_price * int(quantity), buy_price * int(quantity))],
        [
            "Confidence",
            f"{confidence:.2f}%" if confidence is not None else "N/A",
        ],
        ["Best Model", best_model],
    ]

    table = Table(details, colWidths=[150, 320])
    table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
                ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("PADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )

    story.append(table)
    story.append(Spacer(1, 18))

    story.append(Paragraph("Model Performance", styles["Heading2"]))

    report_df = results_df.copy()
    for col in ["Accuracy", "Precision", "Recall", "F1 Score"]:
        report_df[col] = (report_df[col] * 100).round(2)

    report_data = [
        [
            "Model",
            "Accuracy %",
            "Precision %",
            "Recall %",
            "F1 %",
        ]
    ]

    for _, row in report_df.iterrows():
        report_data.append(
            [
                row["Model"],
                row["Accuracy"],
                row["Precision"],
                row["Recall"],
                row["F1 Score"],
            ]
        )

    performance_table = Table(
        report_data,
        colWidths=[125, 85, 85, 85, 75],
    )

    performance_table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("PADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )

    story.append(performance_table)
    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            f"Latest RSI: {latest_row['RSI']:.2f}<br/>"
            f"SMA 20: ₹{latest_row['SMA_20']:.2f}<br/>"
            f"SMA 50: ₹{latest_row['SMA_50']:.2f}<br/>"
            f"MACD: {latest_row['MACD']:.4f}",
            styles["BodyText"],
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Data source: Yahoo Finance through yfinance. "
            "This report is an academic demonstration and is not financial advice.",
            styles["BodyText"],
        )
    )

    doc.build(story)

    buffer.seek(0)
    return buffer.getvalue()


# ============================================================
# SESSION STATE
# ============================================================

db()

if "user" not in st.session_state:
    st.session_state.user = None

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# ============================================================
# AUTHENTICATION UI - P1
# ============================================================

def auth_screen():
    left, center, right = st.columns([1, 2, 1])

    with center:
        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=100)

        st.markdown(
            '<div class="auth-title">🤖 AI Trading System Pro</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="auth-subtitle">'
            "Machine Learning stock analysis • academic demonstration"
            "</div>",
            unsafe_allow_html=True,
        )

        login_tab, register_tab, forgot_tab = st.tabs(
            ["🔐 Login", "📝 New Registration", "🔑 Forgot Password"]
        )

        with login_tab:
            st.subheader("Login")

            email = st.text_input(
                "Email",
                key="login_email",
            )
            password = st.text_input(
                "Password",
                type="password",
                key="login_password",
            )

            if st.button(
                "Login",
                key="login_btn",
                use_container_width=True,
            ):
                user = authenticate(email, password)

                if user:
                    st.session_state.user = user
                    # Land each account on the correct role-specific home page.
                    st.session_state.page = (
                        "Admin Dashboard" if user.get("role") == "admin" else "Dashboard"
                    )
                    # Reset the sidebar widget when the logged-in role changes.
                    st.session_state.pop("main_navigation", None)
                    st.rerun()
                else:
                    st.error("Invalid email or password.")

        with register_tab:
            st.subheader("Create Account")

            full_name = st.text_input("Full Name")
            email = st.text_input("Email", key="register_email")
            phone = st.text_input("Phone")
            city = st.text_input("City")

            question = st.selectbox(
                "Security Question",
                [
                    "What is your favorite city?",
                    "What is your favorite color?",
                    "What is your childhood nickname?",
                ],
            )

            answer = st.text_input("Security Answer")

            password = st.text_input(
                "Password",
                type="password",
                key="register_password",
            )
            confirm = st.text_input(
                "Confirm Password",
                type="password",
                key="register_confirm",
            )

            if st.button(
                "Create Account",
                key="register_btn",
                use_container_width=True,
            ):
                if not all(
                    [
                        full_name.strip(),
                        email.strip(),
                        password,
                        confirm,
                        answer.strip(),
                    ]
                ):
                    st.error("Please fill all required fields.")
                elif password != confirm:
                    st.error("Passwords do not match.")
                elif len(password) < 6:
                    st.error("Password must contain at least 6 characters.")
                else:
                    ok, message = create_user(
                        full_name,
                        email,
                        password,
                        phone,
                        city,
                        question,
                        answer,
                    )

                    if ok:
                        st.success(message)
                    else:
                        st.error(message)

        with forgot_tab:
            st.subheader("Reset Password")

            email = st.text_input(
                "Registered Email",
                key="forgot_email",
            )

            answer = st.text_input(
                "Security Answer",
                key="forgot_answer",
            )

            new_password = st.text_input(
                "New Password",
                type="password",
                key="forgot_new_password",
            )

            if st.button(
                "Reset Password",
                key="reset_btn",
                use_container_width=True,
            ):
                if not new_password:
                    st.error("Enter a new password.")
                else:
                    ok, message = reset_password(
                        email,
                        answer,
                        new_password,
                    )

                    if ok:
                        st.success(message)
                    else:
                        st.error(message)

        st.info(
            "Academic administrator account: "
            "admin@aitrading.local / Admin@123"
        )


# ============================================================
# PROFILE
# ============================================================

def profile_page():
    st.markdown(
        '<div class="section-title">👤 My Profile</div>',
        unsafe_allow_html=True,
    )

    user = st.session_state.user

    col1, col2 = st.columns(2)

    with col1:
        st.text_input("Full Name", value=user["full_name"], disabled=True)
        st.text_input("Email", value=user["email"], disabled=True)
        st.text_input("Role", value=user["role"].title(), disabled=True)

    with col2:
        st.text_input("Phone", value=user["phone"] or "", disabled=True)
        st.text_input("City", value=user["city"] or "", disabled=True)
        st.text_input(
            "Account Created",
            value=user["created_at"],
            disabled=True,
        )

    st.divider()

    st.subheader("Edit Profile")

    name = st.text_input(
        "Full Name",
        value=user["full_name"],
        key="edit_name",
    )
    phone = st.text_input(
        "Phone",
        value=user["phone"] or "",
        key="edit_phone",
    )
    city = st.text_input(
        "City",
        value=user["city"] or "",
        key="edit_city",
    )

    if st.button("✏️ Update Profile"):
        execute(
            """
            UPDATE users
            SET full_name = ?, phone = ?, city = ?
            WHERE id = ?
            """,
            (name.strip(), phone.strip(), city.strip(), user["id"]),
        )

        user["full_name"] = name.strip()
        user["phone"] = phone.strip()
        user["city"] = city.strip()

        st.session_state.user = user
        st.success("Profile updated successfully.")
        st.rerun()

    st.divider()

    st.subheader("🔒 Change Password")

    old_password = st.text_input(
        "Current Password",
        type="password",
        key="profile_old_password",
    )
    new_password = st.text_input(
        "New Password",
        type="password",
        key="profile_new_password",
    )
    confirm_password = st.text_input(
        "Confirm New Password",
        type="password",
        key="profile_confirm_password",
    )

    if st.button("Change Password"):
        row = query_df(
            "SELECT password_hash FROM users WHERE id = ?",
            (user["id"],),
        )

        if row.empty:
            st.error("User account could not be found.")
        elif not verify_value(
            old_password,
            row.iloc[0]["password_hash"],
        ):
            st.error("Current password is incorrect.")
        elif new_password != confirm_password:
            st.error("New passwords do not match.")
        elif len(new_password) < 6:
            st.error("Password must contain at least 6 characters.")
        else:
            execute(
                "UPDATE users SET password_hash = ? WHERE id = ?",
                (hash_value(new_password), user["id"]),
            )
            st.success("Password changed successfully.")


# ============================================================
# WATCHLIST
# ============================================================

def watchlist_page():
    st.markdown(
        '<div class="section-title">⭐ Watchlist</div>',
        unsafe_allow_html=True,
    )

    user_id = st.session_state.user["id"]

    stocks = [
        "RELIANCE.NS",
        "TCS.NS",
        "INFY.NS",
        "HDFCBANK.NS",
    ]

    symbol = st.selectbox(
        "Add Stock",
        stocks,
        key="watch_add",
    )

    if st.button("➕ Add to Watchlist"):
        try:
            execute(
                """
                INSERT OR IGNORE INTO watchlist(user_id, symbol)
                VALUES (?, ?)
                """,
                (user_id, symbol),
            )
            st.success("Watchlist updated.")
        except Exception as exc:
            st.error(str(exc))

    frame = query_df(
        "SELECT id, symbol FROM watchlist WHERE user_id = ? ORDER BY symbol",
        (user_id,),
    )

    if frame.empty:
        st.info("No stocks have been added to the watchlist.")
        return

    rows = []

    for _, row in frame.iterrows():
        data = get_data(row["symbol"])

        if data.empty:
            current = None
        else:
            current = float(data["Close"].iloc[-1])

        rows.append(
            {
                "Symbol": row["symbol"],
                "Current Price": (
                    f"₹{current:,.2f}"
                    if current is not None
                    else "N/A"
                ),
            }
        )

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True,
    )

    remove_symbol = st.selectbox(
        "Remove Stock",
        frame["symbol"].tolist(),
        key="watch_remove",
    )

    if st.button("🗑️ Remove from Watchlist"):
        execute(
            "DELETE FROM watchlist WHERE user_id = ? AND symbol = ?",
            (user_id, remove_symbol),
        )
        st.success("Stock removed.")
        st.rerun()


# ============================================================
# PORTFOLIO
# ============================================================

def portfolio_page():
    st.markdown(
        '<div class="section-title">💼 Portfolio</div>',
        unsafe_allow_html=True,
    )

    user_id = st.session_state.user["id"]
    stocks = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS"]

    col1, col2, col3 = st.columns(3)
    with col1:
        symbol = st.selectbox("Stock", stocks, key="portfolio_symbol")
    with col2:
        buy_price = st.number_input(
            "Buy Price", min_value=0.0, step=1.0, key="portfolio_buy"
        )
    with col3:
        quantity = st.number_input(
            "Quantity", min_value=1, step=1, key="portfolio_qty"
        )

    if st.button("➕ Add / Update Holding"):
        if buy_price <= 0:
            st.error("Enter your actual buy price greater than ₹0.")
        elif int(quantity) < 1:
            st.error("Quantity must be at least 1.")
        else:
            execute(
                """
                INSERT INTO portfolio(user_id, symbol, buy_price, quantity)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(user_id, symbol)
                DO UPDATE SET buy_price = excluded.buy_price,
                              quantity = excluded.quantity
                """,
                (user_id, symbol, float(buy_price), int(quantity)),
            )
            st.success("Portfolio updated.")

    frame = query_df(
        """
        SELECT id, symbol, buy_price, quantity
        FROM portfolio
        WHERE user_id = ?
        ORDER BY symbol
        """,
        (user_id,),
    )

    if frame.empty:
        st.info("No portfolio holdings available.")
        return

    rows = []
    unavailable_symbols = []

    for _, row in frame.iterrows():
        data = get_data(row["symbol"])
        current = np.nan
        if not data.empty and "Close" in data.columns:
            quote = pd.to_numeric(data["Close"].iloc[-1], errors="coerce")
            if pd.notna(quote) and np.isfinite(float(quote)) and float(quote) > 0:
                current = float(quote)

        investment = float(row["buy_price"]) * int(row["quantity"])
        current_value = (
            current * int(row["quantity"]) if pd.notna(current) else np.nan
        )
        pnl = current_value - investment if pd.notna(current_value) else np.nan
        quote_status = "Available" if pd.notna(current) else "Unavailable"
        if pd.isna(current):
            unavailable_symbols.append(str(row["symbol"]))

        rows.append(
            {
                "Symbol": row["symbol"],
                "Buy Price": float(row["buy_price"]),
                "Quantity": int(row["quantity"]),
                "Latest Price": current,
                "Investment": investment,
                "Current Value": current_value,
                "P/L": pnl,
                "Action": get_investment_action(current_value, investment),
                "Quote Status": quote_status,
            }
        )

    portfolio_df = pd.DataFrame(rows)
    st.dataframe(portfolio_df, use_container_width=True, hide_index=True)
    st.caption(
        "Latest Price uses the most recent available Yahoo Finance daily Close; it may not be a live intraday quote."
    )

    total_investment = float(portfolio_df["Investment"].sum())
    total_value = portfolio_df["Current Value"].sum(min_count=1)
    total_pnl = portfolio_df["P/L"].sum(min_count=1)
    available_quotes = int(portfolio_df["Quote Status"].eq("Available").sum())
    total_holdings = len(portfolio_df)

    p1, p2, p3 = st.columns(3)
    p1.metric("Total Investment", f"₹{total_investment:,.2f}")
    p2.metric(
        f"Current Value ({available_quotes}/{total_holdings} quotes)",
        f"₹{total_value:,.2f}" if pd.notna(total_value) else "N/A",
    )
    p3.metric(
        "P/L (quoted holdings)" if available_quotes < total_holdings else "Total P/L",
        f"₹{total_pnl:,.2f}" if pd.notna(total_pnl) else "N/A",
    )

    if unavailable_symbols:
        st.warning(
            "Latest price could not be loaded for: "
            + ", ".join(unavailable_symbols)
            + ". Their values are shown as N/A and excluded from Current Value/P&L totals."
        )

    remove_symbol = st.selectbox(
        "Remove Holding", frame["symbol"].tolist(), key="portfolio_remove"
    )
    if st.button("🗑️ Remove Holding"):
        execute(
            "DELETE FROM portfolio WHERE user_id = ? AND symbol = ?",
            (user_id, remove_symbol),
        )
        st.success("Holding removed.")
        st.rerun()


# ============================================================
# PREDICTION TIMESTAMP / DUPLICATE-SAVE HELPERS
# ============================================================

IST = ZoneInfo("Asia/Kolkata")


def prediction_timestamp_ist():
    """Return current prediction timestamp in IST (Asia/Kolkata)."""
    return datetime.now(IST)


def format_prediction_timestamp(dt):
    """Store timezone-aware IST timestamp consistently for new records."""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=IST)
    return dt.astimezone(IST).strftime("%Y-%m-%d %H:%M:%S%z")


def parse_saved_prediction_timestamp(value):
    """Parse stored prediction timestamps (new offset-aware or legacy naive)."""
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S%z", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    try:
        # Handle '+05:30' style offsets in fromisoformat on newer Python
        return datetime.fromisoformat(text.replace(" ", "T", 1))
    except Exception:
        return None


def split_prediction_datetime(value):
    """Return display date/time strings from stored created_at without altering data."""
    if value is None:
        return "", ""
    text = str(value).strip()
    if not text:
        return "", ""
    dt = parse_saved_prediction_timestamp(text)
    if dt is not None:
        return dt.strftime("%Y-%m-%d"), dt.strftime("%H:%M:%S %Z").strip()
    # Fallback for unexpected legacy formats
    if " " in text:
        date_part, time_part = text.split(" ", 1)
        return date_part, time_part
    return text, ""


def is_recent_duplicate_prediction(user_id, symbol, buy_price, quantity, current_price,
                                   signal, confidence, model, within_seconds=120):
    """Prevent accidental duplicate saves from repeated clicks (keeps history)."""
    recent = query_df(
        """
        SELECT created_at, symbol, buy_price, quantity, current_price,
               signal, confidence, model
        FROM predictions
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (user_id,),
    )
    if recent.empty:
        return False
    row = recent.iloc[0]

    def _eq_num(a, b, tol=1e-9):
        try:
            if a is None and b is None:
                return True
            if a is None or b is None:
                return False
            return abs(float(a) - float(b)) <= tol
        except Exception:
            return str(a) == str(b)

    if str(row.get("symbol")) != str(symbol):
        return False
    if not _eq_num(row.get("buy_price"), buy_price):
        return False
    try:
        if int(row.get("quantity")) != int(quantity):
            return False
    except Exception:
        if str(row.get("quantity")) != str(quantity):
            return False
    if not _eq_num(row.get("current_price"), current_price):
        return False
    if str(row.get("signal")) != str(signal):
        return False
    if str(row.get("model")) != str(model):
        return False
    if not _eq_num(row.get("confidence"), confidence, tol=1e-6):
        return False

    saved_dt = parse_saved_prediction_timestamp(row.get("created_at"))
    if saved_dt is None:
        return True  # same payload; avoid accidental repeat when timestamp unparsable
    now_ist = datetime.now(IST)
    if saved_dt.tzinfo is None:
        # Legacy naive timestamps are treated as UTC for duplicate-window comparison
        saved_dt = saved_dt.replace(tzinfo=timezone.utc)
    try:
        delta = abs((now_ist - saved_dt.astimezone(IST)).total_seconds())
    except Exception:
        delta = abs((now_ist - saved_dt).total_seconds())
    return delta <= within_seconds


# ============================================================
# ANALYSIS
# ============================================================

def run_analysis(stock, buy_price, quantity):
    """Evaluate models on historical data and predict from the newest available row."""
    try:
        buy_price = float(buy_price)
        quantity = int(quantity)
    except (TypeError, ValueError):
        return None, "Enter a valid buy price and whole-number quantity."

    if not np.isfinite(buy_price) or buy_price <= 0:
        return None, "Enter your actual buy price greater than ₹0 before analyzing."
    if quantity < 1:
        return None, "Quantity must be at least 1."

    with st.spinner("Downloading stock market data..."):
        raw_df = get_data(stock)

    if raw_df is None or raw_df.empty:
        return None, "Stock data could not be loaded. Check your internet connection and try again."

    raw_df = raw_df.copy()
    if "Date" not in raw_df.columns or "Close" not in raw_df.columns:
        return None, "Stock data is missing the required Date or Close column."
    raw_df["Date"] = pd.to_datetime(raw_df["Date"], errors="coerce")
    raw_df["Close"] = pd.to_numeric(raw_df["Close"], errors="coerce")
    raw_df.dropna(subset=["Date", "Close"], inplace=True)
    raw_df = raw_df[np.isfinite(raw_df["Close"]) & (raw_df["Close"] > 0)]
    raw_df.sort_values("Date", inplace=True)
    raw_df.reset_index(drop=True, inplace=True)

    if raw_df.empty:
        return None, "No valid dated stock prices are available for this stock."

    # Calculate indicators for every real observation, including the newest one.
    indicator_df = add_indicators(raw_df)
    features = ["Close", "SMA_20", "SMA_50", "RSI", "MACD"]
    indicator_df[features] = indicator_df[features].replace(
        [np.inf, -np.inf], np.nan
    )

    feature_df = indicator_df.dropna(subset=features).copy()
    if feature_df.empty:
        return None, "Not enough clean price history is available to calculate indicators."

    # Labels require the following day's Close. This drops only rows whose target
    # cannot yet be known; that final unlabeled row is kept separately for prediction.
    labelled_df = create_target(indicator_df)
    labelled_df.dropna(subset=features + ["Target"], inplace=True)
    if len(labelled_df) < 50:
        return None, "Not enough labeled historical data is available for Machine Learning analysis."

    X = labelled_df[features].copy()
    y = labelled_df["Target"].astype(int).copy()
    split_index = int(len(X) * 0.80)
    if y.iloc[:split_index].nunique() < 2:
        return None, (
            "The available historical data does not contain enough different "
            "market-movement classes to train the models. Try another stock or "
            "retry when more data is available."
        )

    (
        X_train,
        X_test,
        y_train,
        y_test,
        results_df,
        predictions,
        best_model_name,
        train_metrics,
        train_predicted,
        per_class_test,
        per_class_train,
    ) = train_and_evaluate(X, y)

    final_model = create_models()[best_model_name]
    final_model.fit(X, y)

    # Predict from the newest actual row, which is not included in training labels.
    latest_features = feature_df[features].iloc[[-1]].copy()
    latest = feature_df.iloc[-1]
    prediction = int(final_model.predict(latest_features)[0])
    signal = get_signal(prediction)

    confidence = None
    if hasattr(final_model, "predict_proba"):
        try:
            probability = final_model.predict_proba(latest_features)[0]
            confidence = float(np.max(probability)) * 100
        except Exception:
            confidence = None

    current_price = float(latest["Close"])
    investment = buy_price * quantity
    current_value = current_price * quantity
    profit = current_value - investment
    profit_percentage = (profit / investment) * 100 if investment > 0 else 0.0
    investment_action = get_investment_action(current_value, investment)

    # market_data_date must come from the exact latest market-data row used for prediction.
    latest_market_date = pd.to_datetime(latest.get("Date"), errors="coerce")
    market_data_date = (
        latest_market_date.strftime("%Y-%m-%d")
        if pd.notna(latest_market_date)
        else None
    )

    return {
        "df": feature_df,
        "features": features,
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "results_df": results_df,
        "predictions": predictions,
        "best_model_name": best_model_name,
        "prediction": prediction,
        "signal": signal,
        "investment_action": investment_action,
        "confidence": confidence,
        "current_price": current_price,
        "data_date": pd.to_datetime(latest["Date"]).strftime("%d %b %Y"),
        "market_data_date": market_data_date,
        "buy_price": buy_price,
        "quantity": quantity,
        "investment": investment,
        "current_value": current_value,
        "profit": profit,
        "profit_percentage": profit_percentage,
        "latest": latest,
    }, None


# ============================================================
# PREDICTION VERIFICATION (NEXT TRADING SESSION)
# ============================================================


@st.cache_data(ttl=900, show_spinner=False)
def get_next_trading_close(symbol, market_data_date):
    """
    Return (actual_trading_date 'YYYY-MM-DD', actual_close float) for the first
    completed trading session strictly after market_data_date, or None if unavailable.
    Uses Yahoo Finance (same market data source used by this project).
    """
    try:
        if not symbol or not market_data_date:
            return None
        base_date = pd.to_datetime(market_data_date, errors="coerce")
        if pd.isna(base_date):
            return None
        start_date = (base_date + pd.Timedelta(days=1)).strftime("%Y-%m-%d")
        # Look ahead far enough to skip weekends/holidays but keep request bounded.
        end_date = (base_date + pd.Timedelta(days=15)).strftime("%Y-%m-%d")
        df = yf.download(
            symbol,
            start=start_date,
            end=end_date,
            interval="1d",
            auto_adjust=False,
            progress=False,
        )
        if df is None or df.empty:
            return None
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.reset_index()
        if "Date" not in df.columns or "Close" not in df.columns:
            return None
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
        df = df.dropna(subset=["Date", "Close"])
        df = df[df["Date"].dt.normalize() > base_date.normalize()]
        df = df.sort_values("Date")
        if df.empty:
            return None
        row = df.iloc[0]
        close_value = float(row["Close"])
        if not np.isfinite(close_value):
            return None
        return row["Date"].strftime("%Y-%m-%d"), close_value
    except Exception:
        return None


def normalize_predicted_signal(signal):
    text = str(signal or "").upper()
    if "BUY" in text:
        return "BUY"
    if "SELL" in text:
        return "SELL"
    if "HOLD" in text:
        return "HOLD"
    return None


def evaluate_prediction_outcome(signal, recorded_price, actual_close):
    """Apply verification rules. Returns CORRECT/INCORRECT or None if unverifiable."""
    try:
        recorded = float(recorded_price)
        actual = float(actual_close)
    except Exception:
        return None
    if not np.isfinite(recorded) or not np.isfinite(actual):
        return None
    side = normalize_predicted_signal(signal)
    if side == "BUY":
        if actual > recorded:
            return "CORRECT"
        if actual < recorded:
            return "INCORRECT"
        return "INCORRECT"  # no upward movement
    if side == "SELL":
        if actual < recorded:
            return "CORRECT"
        if actual > recorded:
            return "INCORRECT"
        return "INCORRECT"  # no downward movement
    if side == "HOLD":
        # Inclusive ₹0.01 tolerance with float-safe epsilon
        if abs(actual - recorded) <= 0.01 + 1e-9:
            return "CORRECT"
        return "INCORRECT"
    return None


def verify_pending_predictions_for_user(user_id):
    """
    Check pending predictions for a user and update only when next-session actual
    close is available. Preserves existing records; does not overwrite verified results.
    """
    pending = query_df(
        """
        SELECT id, symbol, market_data_date, current_price, signal, verification_result
        FROM predictions
        WHERE user_id = ?
        """,
        (user_id,),
    )
    if pending.empty:
        return

    for _, row in pending.iterrows():
        status = str(row.get("verification_result") or "").upper().strip()
        if status in {"CORRECT", "INCORRECT"}:
            continue  # never overwrite an already verified result
        market_data_date = row.get("market_data_date")
        recorded_price = row.get("current_price")
        symbol = row.get("symbol")
        signal = row.get("signal")
        if not market_data_date or recorded_price is None or not symbol:
            continue  # keep PENDING (e.g. historical records without reliable reference date)

        next_session = get_next_trading_close(symbol, str(market_data_date))
        if not next_session:
            continue  # retain PENDING (weekend/holiday/missing/unavailable)
        actual_trading_date, actual_close = next_session
        outcome = evaluate_prediction_outcome(signal, recorded_price, actual_close)
        if outcome not in {"CORRECT", "INCORRECT"}:
            continue

        execute(
            """
            UPDATE predictions
            SET actual_trading_date = ?, actual_close = ?, verification_result = ?
            WHERE id = ?
              AND (verification_result IS NULL OR UPPER(TRIM(verification_result)) NOT IN ('CORRECT', 'INCORRECT'))
            """,
            (actual_trading_date, float(actual_close), outcome, int(row["id"])),
        )


# ============================================================
# SAVE PREDICTION
# ============================================================

def save_prediction(result):
    """Save prediction with exact IST timestamp and recorded prediction/market-data info."""
    user_id = st.session_state.user["id"]
    symbol = st.session_state.analysis["stock"]
    buy_price = result["buy_price"]
    quantity = result["quantity"]
    current_price = result["current_price"]  # actual Close used for prediction
    market_data_date = result.get("market_data_date")  # market-data date for recorded Close
    signal = result["signal"]
    confidence = result["confidence"]
    model = result["best_model_name"]
    created_at = format_prediction_timestamp(prediction_timestamp_ist())

    # Safe validation: never silently save a new prediction without a valid market-data date.
    market_data_date_text = str(market_data_date).strip() if market_data_date is not None else ""
    market_data_dt = pd.to_datetime(market_data_date_text, format="%Y-%m-%d", errors="coerce")
    if pd.isna(market_data_dt):
        return {
            "saved": False,
            "reason": "missing_market_data_date",
            "error": "Prediction not saved: valid market_data_date (YYYY-MM-DD) is required.",
        }
    market_data_date = market_data_dt.strftime("%Y-%m-%d")

    if is_recent_duplicate_prediction(
        user_id,
        symbol,
        buy_price,
        quantity,
        current_price,
        signal,
        confidence,
        model,
    ):
        return {"saved": False, "reason": "duplicate", "created_at": created_at}

    execute(
        """
        INSERT INTO predictions
        (user_id, created_at, symbol, buy_price, quantity, current_price,
         market_data_date, signal, confidence, model, verification_result)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            created_at,
            symbol,
            buy_price,
            quantity,
            current_price,
            market_data_date,
            signal,
            confidence,
            model,
            "PENDING",
        ),
    )
    return {"saved": True, "created_at": created_at, "market_data_date": market_data_date}



# ============================================================
# DASHBOARD
# ============================================================

def dashboard_page():

    st.markdown(
        '<div class="page-kicker">Workspace</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-title">Dashboard</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-desc">'
        "Your stock analysis, portfolio activity and AI model results in one place."
        "</div>",
        unsafe_allow_html=True,
    )

    stock_options = [
        "RELIANCE.NS",
        "TCS.NS",
        "INFY.NS",
        "HDFCBANK.NS",
    ]

    # Analysis input stays inside the sidebar with the navigation.
    with st.sidebar:
        st.markdown("### 🔍 Quick Analysis")

        stock = st.selectbox(
            "Select Stock",
            stock_options,
            key="analysis_stock",
        )

        buy_price = st.number_input(
            "Buy Price",
            min_value=0.0,
            value=0.0,
            step=1.0,
            key="analysis_buy",
        )

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            value=1,
            step=1,
            key="analysis_quantity",
        )

        analyze = st.button(
            "🚀 Analyze & Save",
            use_container_width=True,
            type="primary",
        )

    if analyze:
        result, error = run_analysis(stock, buy_price, quantity)
        if error:
            st.error(error)
        else:
            st.session_state.analysis = {
                "stock": stock,
                "result": result,
            }
            save_status = save_prediction(result)
            if isinstance(save_status, dict) and not save_status.get("saved", False):
                reason = save_status.get("reason")
                if reason == "duplicate":
                    st.info(
                        "Analysis completed. An identical recent prediction was already saved; "
                        "duplicate save prevented."
                    )
                elif reason == "missing_market_data_date":
                    st.error(
                        save_status.get(
                            "error",
                            "Prediction not saved: valid market_data_date (YYYY-MM-DD) is required.",
                        )
                    )
                else:
                    st.error(
                        save_status.get("error", "Prediction was not saved due to a validation error.")
                    )
            else:
                st.success("Analysis completed and saved to your history.")

    # Real database summary.
    user_id = st.session_state.user["id"]

    history = query_df(
        """
        SELECT signal
        FROM predictions
        WHERE user_id = ?
        """,
        (user_id,),
    )

    portfolio = query_df(
        """
        SELECT buy_price, quantity, symbol
        FROM portfolio
        WHERE user_id = ?
        """,
        (user_id,),
    )

    total_predictions = len(history)

    buy_count = (
        int(history["signal"].str.contains("BUY", na=False).sum())
        if not history.empty
        else 0
    )

    sell_count = (
        int(history["signal"].str.contains("SELL", na=False).sum())
        if not history.empty
        else 0
    )

    hold_count = (
        int(history["signal"].str.contains("HOLD", na=False).sum())
        if not history.empty
        else 0
    )

    portfolio_pnl_values = []
    unavailable_dashboard_quotes = []

    if portfolio.empty:
        portfolio_pnl_display = "₹0.00"
        portfolio_pnl_label = "Portfolio P/L"
    else:
        for _, row in portfolio.iterrows():
            data = get_data(row["symbol"])
            quote = np.nan
            if not data.empty and "Close" in data.columns:
                candidate = pd.to_numeric(data["Close"].iloc[-1], errors="coerce")
                if pd.notna(candidate) and np.isfinite(float(candidate)) and float(candidate) > 0:
                    quote = float(candidate)
            if pd.notna(quote):
                portfolio_pnl_values.append(
                    (quote - float(row["buy_price"])) * int(row["quantity"])
                )
            else:
                unavailable_dashboard_quotes.append(str(row["symbol"]))

        if portfolio_pnl_values:
            portfolio_pnl_display = f"₹{sum(portfolio_pnl_values):,.2f}"
            portfolio_pnl_label = (
                "Portfolio P/L (partial)"
                if unavailable_dashboard_quotes
                else "Portfolio P/L"
            )
        else:
            portfolio_pnl_display = "N/A"
            portfolio_pnl_label = "Portfolio P/L"

    st.markdown(
        '<div class="section-title">Overview</div>',
        unsafe_allow_html=True,
    )

    a, b, c, d = st.columns(4)

    a.metric("Predictions", total_predictions)
    b.metric("BUY Signals", buy_count)
    c.metric("SELL Signals", sell_count)
    d.metric(portfolio_pnl_label, portfolio_pnl_display)
    if unavailable_dashboard_quotes:
        st.caption(
            "Portfolio P/L excludes holdings with unavailable Yahoo Finance prices: "
            + ", ".join(unavailable_dashboard_quotes)
            + "."
        )

    analysis = st.session_state.analysis

    if analysis is None:

        st.markdown(
            '<div class="section-title">Start an Analysis</div>',
            unsafe_allow_html=True,
        )

        left, right = st.columns([1.35, 1], gap="large")

        with left:
            with st.container(border=True):
                st.subheader("🤖 AI Stock Analysis")
                st.write(
                    "Choose a stock from the **Quick Analysis** section in the sidebar, "
                    "enter your buy price and quantity, and click **Analyze & Save**."
                )
                st.caption(
                    "Latest available price, ML market prediction, portfolio action, selected model, confidence, "
                    "chart and technical indicators will appear here."
                )

        with right:
            with st.container(border=True):
                st.subheader("🧭 Your Workspace")
                st.write(
                    "Use the sidebar to open Watchlist, Portfolio, Random Forest Evaluation, "
                    "Indicators, My History, Profile, PDF Report or CSV Analyzer."
                )

        return

    result = analysis["result"]
    df = result["df"]

    st.markdown(
        '<div class="section-title">AI Decision</div>',
        unsafe_allow_html=True,
    )

    result_col, metrics_col = st.columns([1.0, 2.2], gap="large")

    with result_col:
        with st.container(border=True):
            st.subheader("🤖 ML Market Prediction")
            st.markdown(f"## {result['signal']}")
            st.caption(
                f"Selected model: {result['best_model_name']} · Data date: {result['data_date']}"
            )
            st.markdown("**Portfolio Action (your rule)**")
            st.markdown(f"### {result['investment_action']}")
            st.caption(
                "Current Value > Investment: SELL. Equal or lower: HOLD. "
                "The ML market prediction is shown separately."
            )

            if result["confidence"] is not None:
                st.progress(
                    min(
                        max(float(result["confidence"]) / 100, 0.0),
                        1.0,
                    ),
                    text=f"Confidence: {result['confidence']:.2f}%",
                )
            else:
                st.caption("Confidence is not available.")

    with metrics_col:

        r1, r2 = st.columns(2)
        r1.metric(
            "Latest Available Price",
            f"₹{result['current_price']:,.2f}",
        )
        r2.metric(
            "Best Model",
            result["best_model_name"],
        )

        r3, r4 = st.columns(2)
        r3.metric(
            "Buy Price",
            f"₹{result['buy_price']:,.2f}",
        )
        r4.metric(
            "Quantity",
            result["quantity"],
        )

        r5, r6 = st.columns(2)
        r5.metric(
            "Current Value",
            f"₹{result['current_value']:,.2f}",
        )
        r6.metric(
            "P/L",
            f"₹{result['profit']:,.2f}",
            f"{result['profit_percentage']:.2f}%",
        )

    st.markdown(
        '<div class="section-title">Random Forest Evaluation</div>',
        unsafe_allow_html=True,
    )

    with st.container(border=True):

        comparison = result["results_df"].copy()

        for metric in [
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score",
        ]:
            comparison[metric] = (
                comparison[metric] * 100
            ).round(2)

        comparison.rename(
            columns={
                "Accuracy": "Accuracy (%)",
                "Precision": "Precision (%)",
                "Recall": "Recall (%)",
                "F1 Score": "F1 Score (%)",
            },
            inplace=True,
        )

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True,
        )

        st.caption(
            "The current model-selection logic chooses the model with the highest "
            "F1 Score; Accuracy is used as the tie-breaker."
        )

    st.markdown(
        '<div class="section-title">Price Trend</div>',
        unsafe_allow_html=True,
    )

    chart = df.tail(150)

    fig = go.Figure()

    fig.add_trace(
        go.Candlestick(
            x=chart["Date"],
            open=chart["Open"],
            high=chart["High"],
            low=chart["Low"],
            close=chart["Close"],
            name="Price",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=chart["Date"],
            y=chart["SMA_20"],
            mode="lines",
            name="SMA 20",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=chart["Date"],
            y=chart["SMA_50"],
            mode="lines",
            name="SMA 50",
        )
    )

    fig.update_layout(
        height=560,
        template="plotly_dark",
        xaxis_rangeslider_visible=False,
        margin=dict(l=20, r=20, t=25, b=20),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
        ),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.markdown(
        '<div class="section-title">Technical Snapshot</div>',
        unsafe_allow_html=True,
    )

    latest = result["latest"]

    t1, t2, t3, t4 = st.columns(4)

    t1.metric("RSI 14", f"{latest['RSI']:.2f}")
    t2.metric("SMA 20", f"₹{latest['SMA_20']:,.2f}")
    t3.metric("SMA 50", f"₹{latest['SMA_50']:,.2f}")
    t4.metric("MACD", f"{latest['MACD']:.4f}")


# ============================================================
# MODEL COMPARISON
# ============================================================

def model_comparison_page():
    st.markdown(
        '<div class="section-title">🌲 Random Forest Model Evaluation</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.analysis is None:
        st.info("Run a stock analysis first.")
        return

    result = st.session_state.analysis["result"]
    results_df = result["results_df"]

    comparison = results_df.copy()

    for metric in [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
    ]:
        comparison[metric] = (
            comparison[metric] * 100
        ).round(2)

    comparison.rename(
        columns={
            "Accuracy": "Accuracy (%)",
            "Precision": "Precision (%)",
            "Recall": "Recall (%)",
            "F1 Score": "F1 Score (%)",
        },
        inplace=True,
    )

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True,
    )

    st.caption(
        "This project uses one machine-learning algorithm: Random Forest Classifier. Metrics are calculated from the chronological 20% test data."
    )

    st.markdown(
        '<div class="section-title">🏆 Best Model Metrics</div>',
        unsafe_allow_html=True,
    )

    best = results_df.iloc[0]

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("Accuracy", f"{best['Accuracy'] * 100:.2f}%")
    m2.metric("Precision", f"{best['Precision'] * 100:.2f}%")
    m3.metric("Recall", f"{best['Recall'] * 100:.2f}%")
    m4.metric("F1 Score", f"{best['F1 Score'] * 100:.2f}%")

    chart_df = results_df.copy()
    chart_df["Accuracy"] *= 100
    chart_df["Precision"] *= 100
    chart_df["Recall"] *= 100
    chart_df["F1 Score"] *= 100

    fig = px.bar(
        chart_df,
        x="Model",
        y=["Accuracy", "Precision", "Recall", "F1 Score"],
        barmode="group",
        title="Random Forest Performance Metrics",
    )

    fig.update_layout(
        template="plotly_dark",
        height=500,
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        '<div class="section-title">🔎 Confusion Matrix</div>',
        unsafe_allow_html=True,
    )

    best_prediction = result["predictions"][result["best_model_name"]]

    cm = calculate_confusion_matrix(
        result["y_test"].tolist(),
        best_prediction.tolist() if hasattr(best_prediction, "tolist") else list(best_prediction),
        labels=[0, 1, 2],
    )

    cm_df = pd.DataFrame(
        cm,
        index=["Actual SELL", "Actual HOLD", "Actual BUY"],
        columns=[
            "Predicted SELL",
            "Predicted HOLD",
            "Predicted BUY",
        ],
    )

    st.dataframe(
        cm_df,
        use_container_width=True,
    )


# ============================================================
# INDICATORS
# ============================================================

def indicators_page():
    st.markdown(
        '<div class="section-title">📉 Technical Indicators</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.analysis is None:
        st.info("Run a stock analysis first.")
        return

    result = st.session_state.analysis["result"]
    df = result["df"]
    latest = result["latest"]

    a, b, c, d = st.columns(4)

    a.metric("RSI 14", f"{latest['RSI']:.2f}")
    b.metric("SMA 20", f"₹{latest['SMA_20']:,.2f}")
    c.metric("SMA 50", f"₹{latest['SMA_50']:,.2f}")
    d.metric("MACD", f"{latest['MACD']:.4f}")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### RSI")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=df["Date"],
                y=df["RSI"],
                mode="lines",
                name="RSI",
            )
        )

        fig.add_hline(
            y=70,
            line_dash="dash",
            annotation_text="Overbought",
        )

        fig.add_hline(
            y=30,
            line_dash="dash",
            annotation_text="Oversold",
        )

        fig.update_layout(
            height=400,
            template="plotly_dark",
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### MACD")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=df["Date"],
                y=df["MACD"],
                mode="lines",
                name="MACD",
            )
        )

        fig.update_layout(
            height=400,
            template="plotly_dark",
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### 📊 Trading Volume")

    volume_fig = go.Figure()

    volume_fig.add_trace(
        go.Bar(
            x=df["Date"],
            y=df["Volume"],
            name="Volume",
        )
    )

    volume_fig.update_layout(
        height=400,
        template="plotly_dark",
    )

    st.plotly_chart(
        volume_fig,
        use_container_width=True,
    )


# ============================================================
# HISTORY
# ============================================================

def history_page():
    st.markdown(
        '<div class="section-title">📜 My Prediction History</div>',
        unsafe_allow_html=True,
    )

    # Auto-verify pending predictions when history opens (safe, no overwrite of verified).
    try:
        verify_pending_predictions_for_user(st.session_state.user["id"])
    except Exception:
        # Keep history usable if Yahoo Finance/data is temporarily unavailable.
        pass

    frame = query_df(
        """
        SELECT id,
               created_at AS "Saved Timestamp",
               symbol AS Stock,
               current_price AS "Recorded Price",
               signal AS "Predicted Signal",
               confidence AS Confidence,
               model AS Model,
               actual_trading_date AS "Actual Trading Date",
               actual_close AS "Actual Closing Price",
               verification_result AS "Verification Result"
        FROM predictions
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (st.session_state.user["id"],),
    )

    if frame.empty:
        st.info("No prediction history available.")
        return

    # Display prediction date and time from stored timestamp without altering records.
    dt_parts = frame["Saved Timestamp"].apply(split_prediction_datetime)
    frame.insert(0, "Prediction Date", dt_parts.apply(lambda x: x[0]))
    frame.insert(1, "Prediction Time", dt_parts.apply(lambda x: x[1]))
    frame.drop(columns=["Saved Timestamp"], inplace=True)

    # Normalize display/status (do not modify old stored prices/timestamps).
    frame["Verification Result"] = frame["Verification Result"].apply(
        lambda v: str(v).upper() if v is not None and str(v).strip() else "PENDING"
    )

    # Verification summary (exclude PENDING from accuracy denominator).
    verified = frame[frame["Verification Result"].isin(["CORRECT", "INCORRECT"])]
    correct_count = int((verified["Verification Result"] == "CORRECT").sum())
    incorrect_count = int((verified["Verification Result"] == "INCORRECT").sum())
    pending_count = int((frame["Verification Result"] == "PENDING").sum())
    total_verified = int(len(verified))
    accuracy_pct = (correct_count / total_verified * 100) if total_verified > 0 else None

    st.markdown('<div class="section-title">Verification Summary</div>', unsafe_allow_html=True)
    s1, s2, s3, s4, s5 = st.columns(5)
    s1.metric("Total Verified", total_verified)
    s2.metric("Correct", correct_count)
    s3.metric("Incorrect", incorrect_count)
    s4.metric("Pending", pending_count)
    s5.metric("Directional Accuracy", f"{accuracy_pct:.2f}%" if accuracy_pct is not None else "N/A")
    st.caption(
        "Accuracy = (Correct Predictions / Total Verified Predictions) × 100. "
        "PENDING predictions are excluded. A prediction is verified only when the "
        "actual next trading session close (after the recorded market-data date) is available."
    )

    display_frame = frame.drop(columns=["id"])
    st.dataframe(
        display_frame,
        use_container_width=True,
        hide_index=True,
    )

    st.download_button(
        "⬇️ Download History CSV",
        display_frame.to_csv(index=False).encode("utf-8"),
        file_name="prediction_history.csv",
        mime="text/csv",
    )

# ============================================================
# PDF REPORT
# ============================================================

def pdf_page():
    st.markdown(
        '<div class="section-title">📄 PDF Report</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.analysis is None:
        st.info("Run a stock analysis first.")
        return

    analysis = st.session_state.analysis
    result = analysis["result"]

    pdf = make_pdf(
        analysis["stock"],
        result["current_price"],
        result["buy_price"],
        result["quantity"],
        result["signal"],
        result["confidence"],
        result["best_model_name"],
        result["results_df"],
        result["latest"],
    )

    st.download_button(
        "⬇️ Download PDF Report",
        pdf,
        file_name=f"{analysis['stock']}_AI_Trading_Report.pdf",
        mime="application/pdf",
        use_container_width=True,
    )


# ============================================================
# CSV ANALYZER
# ============================================================

def csv_analyzer_page():
    st.markdown(
        '<div class="section-title">📑 CSV Analyzer</div>',
        unsafe_allow_html=True,
    )

    uploaded = st.file_uploader(
        "Upload CSV",
        type=["csv"],
    )

    if uploaded is None:
        st.info(
            "Upload a CSV containing Date, Open, High, Low, Close and Volume columns."
        )
        return

    try:
        df = pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"Could not read CSV: {exc}")
        return

    required = [
        "Date",
        "Open",
        "High",
        "Low",
        "Close",
        "Volume",
    ]

    missing = [col for col in required if col not in df.columns]

    if missing:
        st.error(
            "Missing required columns: "
            + ", ".join(missing)
        )
        return

    for col in required[1:]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce",
    )

    df.dropna(
        subset=required,
        inplace=True,
    )

    st.dataframe(
        df.tail(100),
        use_container_width=True,
        hide_index=True,
    )

    st.write(
        f"Rows: {len(df)} | "
        f"Start: {df['Date'].min()} | "
        f"End: {df['Date'].max()}"
    )


# ============================================================
# ADMIN DASHBOARD
# ============================================================

def admin_page():
    """Administrative workspace. All metrics are read from the app database."""
    current_user = st.session_state.get("user")
    if not current_user or current_user.get("role") != "admin":
        st.error("Access denied. This page is available to administrators only.")
        st.session_state.page = "Dashboard"
        st.stop()

    st.markdown(
        """
        <div class="admin-hero">
            <div class="admin-hero-icon">🛡️</div>
            <div class="admin-hero-copy">
                <div class="admin-hero-eyebrow">AI Trading System Pro · Administration</div>
                <div class="admin-hero-title">Admin Control Center</div>
                <div class="admin-hero-subtitle">Manage accounts, monitor trading activity, and review system data from one workspace.</div>
            </div>
            <div class="admin-hero-badge">● ADMIN ACCESS</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption(
        "Live database view · Counts and records below come from your existing database; no demo business data is added."
    )

    # Load fresh records on each Streamlit rerun; do not create demo values.
    users = query_df(
        """
        SELECT id, full_name AS "Full Name", email AS Email,
               role AS Role, phone AS Phone, city AS City,
               created_at AS "Registered At"
        FROM users ORDER BY id DESC
        """
    )
    predictions = query_df(
        """
        SELECT p.id AS ID, u.full_name AS User,
               u.email AS Email, p.symbol AS Stock,
               p.signal AS Signal, p.confidence AS Confidence,
               p.model AS Model, p.current_price AS "Current Price",
               p.created_at AS "Created At"
        FROM predictions p
        LEFT JOIN users u ON u.id = p.user_id
        ORDER BY p.id DESC
        """
    )
    portfolio = query_df(
        """
        SELECT u.full_name AS User, u.email AS Email,
               p.symbol AS Stock, p.buy_price AS "Investment Amount",
               p.quantity AS Quantity
        FROM portfolio p LEFT JOIN users u ON u.id = p.user_id
        ORDER BY u.full_name, p.symbol
        """
    )
    watchlist = query_df(
        """
        SELECT u.full_name AS User, u.email AS Email,
               w.symbol AS Stock
        FROM watchlist w LEFT JOIN users u ON u.id = w.user_id
        ORDER BY u.full_name, w.symbol
        """
    )

    overview_tab, users_tab, analytics_tab, holdings_tab, health_tab = st.tabs(
        [
            "📊 Overview",
            "👥 User Management",
            "📈 Prediction Analytics",
            "💼 Portfolio & Watchlists",
            "🧰 System Health",
        ]
    )

    with overview_tab:
        total_users = int(len(users))
        total_predictions = int(len(predictions))
        total_portfolio_rows = int(len(portfolio))
        total_watchlist_rows = int(len(watchlist))
        admins = int((users["Role"].astype(str).str.lower() == "admin").sum()) if not users.empty else 0
        normal_users = total_users - admins

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Registered Accounts", total_users)
        m2.metric("Admin Accounts", admins)
        m3.metric("Prediction Records", total_predictions)
        m4.metric("Portfolio Entries", total_portfolio_rows)

        m5, m6 = st.columns(2)
        m5.metric("Normal User Accounts", normal_users)
        m6.metric("Watchlist Entries", total_watchlist_rows)

        st.markdown("### Recent System Activity")
        if predictions.empty:
            st.info("No prediction activity is recorded in the database yet.")
        else:
            activity_display = predictions.head(10).copy()  
            activity_display = activity_display.fillna("").astype(str)
            st.dataframe(activity_display, use_container_width=True, hide_index=True)

        st.markdown("### Accounts by Role")
        if users.empty:
            st.info("No registered accounts are available.")
        else:
            role_counts = users["Role"].fillna("Unknown").value_counts().rename_axis("Role").reset_index(name="Accounts")
            role_fig = px.bar(role_counts, x="Role", y="Accounts", title="Registered Accounts by Role", text="Accounts")
            role_fig.update_layout(template="plotly_dark", xaxis_title=None, yaxis_title="Accounts")
            st.plotly_chart(role_fig, use_container_width=True)

    with users_tab:
        st.markdown("### Search and filter accounts")
        search_text = st.text_input("Search name, email, phone, or city", key="admin_user_search")
        role_values = sorted(users["Role"].dropna().astype(str).unique().tolist()) if not users.empty else []
        role_filter_options = ["All roles"] + role_values
        role_filter = st.selectbox("Filter by role", role_filter_options, key="admin_role_filter")
        filtered_users = users.copy()
        if search_text.strip():
            needle = search_text.strip().lower()
            mask = filtered_users.astype(str).apply(lambda col: col.str.lower().str.contains(needle, na=False)).any(axis=1)
            filtered_users = filtered_users[mask]
        if role_filter != "All roles" and not filtered_users.empty:
            filtered_users = filtered_users[filtered_users["Role"].astype(str) == role_filter]
        st.dataframe(filtered_users, use_container_width=True, hide_index=True)
        st.caption(f"Showing {len(filtered_users)} of {len(users)} account(s).")

        st.markdown("### Change an account role")
        st.caption("Role changes are saved to the existing database. Your own admin role cannot be changed here.")
        if users.empty:
            st.info("There are no accounts to manage.")
        else:
            manageable = users[users["id"] != current_user.get("id")].copy()
            if manageable.empty:
                st.info("No other accounts are available to manage.")
            else:
                id_to_label = {
                    int(row["id"]): f'{row["Full Name"]} — {row["Email"]} (current: {row["Role"]})'
                    for _, row in manageable.iterrows()
                }
                selected_id = st.selectbox(
                    "Choose account", list(id_to_label.keys()),
                    format_func=lambda value: id_to_label[value], key="admin_manage_user_id",
                )
                selected_row = manageable[manageable["id"] == selected_id].iloc[0]
                current_role = str(selected_row["Role"] or "user").lower()
                role_options = ["user", "admin"]
                default_role_index = role_options.index(current_role) if current_role in role_options else 0
                new_role = st.selectbox("New role", role_options, index=default_role_index, key="admin_new_role")
                if st.button("💾 Save Role Change", key="admin_save_role", use_container_width=True):
                    if new_role == current_role:
                        st.info("This account already has the selected role.")
                    elif current_role == "admin" and new_role != "admin":
                        admin_count = int((users["Role"].astype(str).str.lower() == "admin").sum())
                        if admin_count <= 1:
                            st.error("The last administrator cannot be demoted.")
                        else:
                            execute("UPDATE users SET role = ? WHERE id = ?", (new_role, int(selected_id)))
                            st.success("Account role updated. The account must log in again to refresh its permissions.")
                            st.rerun()
                    else:
                        execute("UPDATE users SET role = ? WHERE id = ?", (new_role, int(selected_id)))
                        st.success("Account role updated. The account must log in again to refresh its permissions.")
                        st.rerun()

    with analytics_tab:
        st.markdown("### Prediction history and model usage")
        if predictions.empty:
            st.info("No prediction records are available for analysis yet.")
        else:
            f1, f2 = st.columns(2)
            stock_options = ["All stocks"] + sorted(predictions["Stock"].dropna().astype(str).unique().tolist())
            model_options = ["All models"] + sorted(predictions["Model"].dropna().astype(str).unique().tolist())
            selected_stock = f1.selectbox("Stock filter", stock_options, key="admin_prediction_stock")
            selected_model = f2.selectbox("Model filter", model_options, key="admin_prediction_model")
            filtered_predictions = predictions.copy()
            if selected_stock != "All stocks":
                filtered_predictions = filtered_predictions[filtered_predictions["Stock"].astype(str) == selected_stock]
            if selected_model != "All models":
                filtered_predictions = filtered_predictions[filtered_predictions["Model"].astype(str) == selected_model]

            p1, p2, p3 = st.columns(3)
            p1.metric("Filtered Records", int(len(filtered_predictions)))
            p2.metric("Unique Stocks", int(filtered_predictions["Stock"].nunique()))
            p3.metric("Models Used", int(filtered_predictions["Model"].nunique()))

            st.markdown("#### Signal distribution")
            if filtered_predictions["Signal"].notna().any():
                signal_counts = filtered_predictions["Signal"].fillna("Unknown").value_counts().rename_axis("Signal").reset_index(name="Count")
                signal_fig = px.pie(signal_counts, names="Signal", values="Count", title="Recorded Signals")
                signal_fig.update_layout(template="plotly_dark")
                st.plotly_chart(signal_fig, use_container_width=True)
            else:
                st.info("Prediction records do not contain signal values yet.")

            model_counts = filtered_predictions["Model"].fillna("Unknown").value_counts().rename_axis("Model").reset_index(name="Records")
            if not model_counts.empty:
                model_fig = px.bar(model_counts, x="Model", y="Records", title="Prediction Records by Model", text="Records")
                model_fig.update_layout(template="plotly_dark", xaxis_title=None, yaxis_title="Records")
                st.plotly_chart(model_fig, use_container_width=True)
            st.markdown("#### Filtered prediction records")
            st.dataframe(filtered_predictions, use_container_width=True, hide_index=True)
            st.download_button(
                "⬇️ Export Filtered Predictions CSV",
                filtered_predictions.to_csv(index=False).encode("utf-8"),
                file_name="admin_filtered_predictions.csv",
                mime="text/csv",
                key="admin_export_predictions",
            )

    with holdings_tab:
        st.markdown("### Portfolio entries saved by users")
        if portfolio.empty:
            st.info("No portfolio entries are stored in the database yet.")
        else:
            st.dataframe(portfolio, use_container_width=True, hide_index=True)
            st.download_button(
                "⬇️ Export Portfolio CSV", portfolio.to_csv(index=False).encode("utf-8"),
                file_name="admin_portfolio.csv", mime="text/csv", key="admin_export_portfolio",
            )
        st.markdown("### Watchlist entries saved by users")
        if watchlist.empty:
            st.info("No watchlist entries are stored in the database yet.")
        else:
            st.dataframe(watchlist, use_container_width=True, hide_index=True)
            st.download_button(
                "⬇️ Export Watchlists CSV", watchlist.to_csv(index=False).encode("utf-8"),
                file_name="admin_watchlists.csv", mime="text/csv", key="admin_export_watchlists",
            )

    with health_tab:
        st.markdown("### Database health overview")
        # Query the actual schema and row counts, rather than presenting fixed/demo numbers.
        table_names = query_df(
            "SELECT name AS 'Table' FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        )
        if table_names.empty:
            st.warning("No application tables were found in the current database.")
        else:
            health_rows = []
            for table_name in table_names["Table"].astype(str).tolist():
                # Table names come from sqlite_master, not from user input.
                safe_name = table_name.replace('"', '""')
                count_frame = query_df(f'SELECT COUNT(*) AS records FROM "{safe_name}"')
                health_rows.append({"Table": table_name, "Records": int(count_frame.iloc[0]["records"])})
            health_df = pd.DataFrame(health_rows)
            st.dataframe(health_df, use_container_width=True, hide_index=True)
            total_rows = int(health_df["Records"].sum())
            st.metric("Total rows across application tables", total_rows)

        st.markdown("### Admin safety notes")
        st.info(
            "Passwords are stored as hashes and are not shown here. "
            "This panel does not expose password hashes or security answers. "
            "Role changes affect the stored role; the user should sign out and sign in again."
        )


# ============================================================
# MAIN APP
# ============================================================

if st.session_state.user is None:
    auth_screen()
    st.stop()

user = st.session_state.user

# Keep the selected page inside the signed-in user's allowed pages.
# This also prevents a stale page/session value from exposing admin content.
if user.get("role") == "admin":
    allowed_pages = {"Admin Dashboard", "Profile"}
    if st.session_state.page not in allowed_pages:
        st.session_state.page = "Admin Dashboard"
else:
    allowed_pages = {
        "Dashboard", "Watchlist", "Portfolio", "Model Comparison",
        "Indicators", "My History", "Profile", "PDF Report", "CSV Analyzer",
    }
    if st.session_state.page not in allowed_pages:
        st.session_state.page = "Dashboard"


# ============================================================
# MAIN HEADER
# ============================================================

header_logo, header_text = st.columns(
    [0.8, 6],
    vertical_alignment="center",
)

with header_logo:
    if LOGO_PATH.exists():
        st.image(
            str(LOGO_PATH),
            width=78,
        )
    else:
        st.markdown("## 🤖")

with header_text:
    st.markdown(
        '<div class="brand-title">AI Trading System Pro</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="brand-subtitle">'
        "Personal stock analysis workspace • Yahoo Finance • Machine Learning"
        "</div>",
        unsafe_allow_html=True,
    )

st.divider()


# ============================================================
# PROFESSIONAL SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    if user.get("role") == "admin":
        # Admin gets system-wide administration, not a regular trader workspace.
        pages = [
            "🛡️ Admin Dashboard",
            "👤 Profile",
        ]
    else:
        pages = [
            "📊 Dashboard",
            "⭐ Watchlist",
            "💼 Portfolio",
            "🤖 Random Forest Evaluation",
            "📉 Indicators",
            "📜 My History",
            "👤 Profile",
            "📄 PDF Report",
            "📑 CSV Analyzer",
        ]

    page_map = {
        "📊 Dashboard": "Dashboard",
        "⭐ Watchlist": "Watchlist",
        "💼 Portfolio": "Portfolio",
        "🤖 Random Forest Evaluation": "Model Comparison",
        "📉 Indicators": "Indicators",
        "📜 My History": "My History",
        "👤 Profile": "Profile",
        "📄 PDF Report": "PDF Report",
        "📑 CSV Analyzer": "CSV Analyzer",
        "🛡️ Admin Dashboard": "Admin Dashboard",
    }

    current_display = next(
        (
            display
            for display, value in page_map.items()
            if value == st.session_state.page
        ),
        "📊 Dashboard",
    )

    if LOGO_PATH.exists():
        st.image(
            str(LOGO_PATH),
            width=70,
        )

    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-title">AI Trading System Pro</div>
            <div class="sidebar-brand-subtitle">
                Stock analysis workspace
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="sidebar-account">
            <div class="sidebar-account-name">
                👤 {user["full_name"]}
            </div>
            <div class="sidebar-account-meta">
                {user["email"]}
            </div>
            <div class="sidebar-account-meta">
                Role: {user["role"].title()}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    selected_display = st.radio(
        "Navigation",
        pages,
        index=pages.index(current_display),
        key="main_navigation",
    )

    selected_page = page_map[selected_display]
    st.session_state.page = selected_page

    st.divider()

    if user.get("role") == "admin":
        st.caption("Admin workspace: accounts, analytics, holdings, and database health.")
    elif st.session_state.page == "Dashboard":
        st.caption("Use Quick Analysis below to run a stock analysis.")

    if st.button(
        "🚪 Logout",
        use_container_width=True,
        key="sidebar_logout",
    ):
        st.session_state.user = None
        st.session_state.analysis = None
        st.session_state.page = "Dashboard"
        st.session_state.pop("main_navigation", None)
        st.rerun()


# ============================================================
# PAGE ROUTING
# ============================================================

page = st.session_state.page

if page == "Dashboard":
    dashboard_page()

elif page == "Watchlist":
    watchlist_page()

elif page == "Portfolio":
    portfolio_page()

elif page == "Model Comparison":
    model_comparison_page()

elif page == "Indicators":
    indicators_page()

elif page == "My History":
    history_page()

elif page == "Profile":
    profile_page()

elif page == "PDF Report":
    pdf_page()

elif page == "CSV Analyzer":
    csv_analyzer_page()

elif page == "Admin Dashboard":
    admin_page()

