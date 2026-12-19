
# ============================================================
# SEPHORA | THE BEAUTY EDIT
# Premium Beauty Analytics Dashboard
# ============================================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="The Beauty Edit | Sephora Analytics",
    page_icon="✿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. COLOUR PALETTE
# ============================================================

PURPLE = "#39234D"
AUBERGINE = "#30203F"
NAVY = "#273B68"
MAGENTA = "#B52D79"
ROSE = "#D98AB5"

BLUSH = "#F5EAF0"
LAVENDER = "#EAE6F4"
BLUE = "#E5EDF5"
SAGE = "#E5EEE8"
CREAM = "#FBF7F3"

DARK_TEXT = "#30243A"
MUTED_TEXT = "#65556D"

CHART_COLORS = [
    PURPLE,
    MAGENTA,
    NAVY,
    "#A88BC1",
    ROSE,
    "#7895B5",
    "#91A99A",
    "#C9A9C7",
    "#D5A5B8",
    "#8793B7"
]

# ============================================================
# 3. CUSTOM CSS AND TYPOGRAPHY
# ============================================================

st.markdown("""
<style>

/* GOOGLE FONTS */

@import url(
'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@500;600;700;800&display=swap'
);

/* MAIN PAGE */

.stApp {
    background: #F8F3F7;
    font-family: 'DM Sans', sans-serif;
    color: #30243A;
}

/* MAIN CONTENT WIDTH AND SPACING */

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* HEADINGS */

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #39234D !important;
}

h1 {
    font-size: 2.6rem !important;
    font-weight: 700 !important;
}

h2 {
    font-size: 1.8rem !important;
}

h3 {
    font-size: 1.3rem !important;
}

/* GENERAL TEXT */

p, label, li {
    font-family: 'DM Sans', sans-serif !important;
    color: #30243A;
}

/* DARK SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #30203F 0%,
        #39234D 55%,
        #482650 100%
    );
    border-right: 1px solid #68466D;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #F9EDF5 !important;
}

/* SIDEBAR INPUTS */

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #F6EDF3;
    color: #39234D;
    border-radius: 9px;
}

[data-testid="stSidebar"] [data-testid="stMultiSelect"] span {
    color: #39234D !important;
}

[data-testid="stSidebar"] [data-testid="stSlider"] {
    color: #F3B5D3;
}

/* SIDEBAR DIVIDER */

[data-testid="stSidebar"] hr {
    border-color: #735477;
}

/* HERO BANNER */

.hero {
    background: linear-gradient(
        120deg,
        #39234D 0%,
        #63305F 55%,
        #A43E78 100%
    );
    padding: 38px 38px 32px 38px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(57,35,77,0.16);
    position: relative;
    overflow: hidden;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 2.8rem !important;
    margin-bottom: 5px;
}

.hero p {
    color: #F5E4EF !important;
    font-size: 1rem;
}

.hero .eyebrow {
    color: #F3B5D3;
    letter-spacing: 3px;
    font-size: 0.75rem;
    font-weight: 800;
}

.hero .flowers {
    color: #F3B5D3;
    font-size: 2.5rem;
    text-align: right;
    letter-spacing: 10px;
}

/* KPI CARDS */

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #E8D8E7;
    border-bottom: 4px solid #B52D79;
    box-shadow: 0 5px 15px rgba(57,35,77,0.06);
}

[data-testid="stMetricLabel"] {
    color: #594766 !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: #39234D !important;
    font-weight: 800 !important;
}

/* CHART CONTAINERS */

[data-testid="stPlotlyChart"],
[data-testid="stImage"] {
    border-radius: 14px;
}

/* DATA TABLE */

[data-testid="stDataFrame"] {
    border: 1px solid #E3D5E5;
    border-radius: 12px;
    overflow: hidden;
}

/* BUTTONS */

.stButton > button {
    background: #39234D;
    color: white;
    border: none;
    border-radius: 10px;
}

/* SECTION LABELS */

.section-label {
    color: #B52D79;
    font-size: 0.75rem;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 5px;
}

/* DECORATIVE INSIGHT CARD */

.insight-card {
    background: linear-gradient(
        120deg,
        #EAE6F4,
        #F5EAF0
    );
    border-left: 5px solid #B52D79;
    padding: 22px;
    border-radius: 13px;
    margin: 12px 0 20px 0;
}

.insight-card h3 {
    color: #39234D !important;
    margin-bottom: 8px;
}

.insight-card p {
    color: #273B68 !important;
}

/* FOOTER */

.footer {
    background: #30203F;
    padding: 20px;
    border-radius: 14px;
    text-align: center;
    margin-top: 30px;
}

.footer p {
    color: #F5EAF0 !important;
    margin: 0;
}

hr {
    border-color: #E4D7E5;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# 4. LOAD DATA
# ============================================================

PROJECT_FOLDER = Path(__file__).resolve().parent.parent

clean_file = (
    PROJECT_FOLDER
    / "data"
    / "processed"
    / "sephora_products_clean.csv"
)

raw_file = (
    PROJECT_FOLDER
    / "data"
    / "raw"
    / "product_info.csv"
)

if clean_file.exists():
    DATA_FILE = clean_file

elif raw_file.exists():
    DATA_FILE = raw_file

else:
    st.error("Dataset not found. Check your data folder.")
    st.stop()

df = pd.read_csv(DATA_FILE)

# ============================================================
# 5. DATA PREPARATION
# ============================================================

df.columns = df.columns.str.strip()

numeric_columns = [
    "price_usd",
    "rating",
    "reviews",
    "loves_count",
    "brand_id"
]

for column in numeric_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

df["brand_name"] = df["brand_name"].fillna("Unknown")

df["primary_category"] = (
    df["primary_category"].fillna("Uncategorized")
)

# ============================================================
# 6. SIDEBAR BRANDING AND FILTERS
# ============================================================

st.sidebar.markdown("""
<div style="text-align:center; padding:20px 5px 10px 5px;">

<div style="font-size:35px; color:#F3B5D3;">✿ ❀ ✿</div>

<h1 style="
font-family:'Playfair Display',serif;
font-size:29px;
color:#FFFFFF;
margin:0;
">
THE BEAUTY EDIT
</h1>

<p style="
color:#E9CDE0;
letter-spacing:3px;
font-size:10px;
font-weight:700;
">
SEPHORA ANALYTICS
</p>

</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("### ✧ Explore the data")

categories = sorted(
    df["primary_category"].dropna().unique().tolist()
)

selected_categories = st.sidebar.multiselect(
    "Product categories",
    categories,
    default=categories
)

brands = sorted(
    df["brand_name"].dropna().unique().tolist()
)

selected_brands = st.sidebar.multiselect(
    "Beauty brands",
    brands,
    default=brands
)

min_price = float(df["price_usd"].min())
max_price = float(df["price_usd"].max())

price_range = st.sidebar.slider(
    "Price range (USD)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price)
)

st.sidebar.divider()

st.sidebar.markdown("""
<div style="
text-align:center;
padding:12px 0;
">
<p style="color:#E9CDE0; font-size:12px;">
✦ BEAUTY · BRANDS · INSIGHTS ✦
</p>
<p style="color:#C9B2D0; font-size:10px;">
A DATA ANALYTICS PORTFOLIO PROJECT
</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 7. FILTER DATA
# ============================================================

filtered_df = df[
    df["primary_category"].isin(selected_categories)
    &
    df["brand_name"].isin(selected_brands)
    &
    df["price_usd"].between(
        price_range[0],
        price_range[1]
    )
].copy()

# ============================================================
# 8. HERO SECTION
# ============================================================

st.markdown("""
<div class="hero">

<div class="eyebrow">
THE WORLD OF BEAUTY, DECODED
</div>

<h1>The Beauty Edit.</h1>

<p>
Discover the trends, brands and numbers behind the beauty industry.
</p>

<div class="flowers">
✿ ❀ ✧ ✿
</div>

</div>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="section-label">YOUR BEAUTY INDUSTRY OVERVIEW</div>',
    unsafe_allow_html=True
)

st.subheader("A little beauty, a lot of data.")

st.caption(
    "Explore product performance, customer engagement "
    "and brand trends through data."
)

# ============================================================
# 9. KPI METRICS
# ============================================================

if filtered_df.empty:
    st.warning(
        "No products match your filters. Adjust the sidebar selections."
    )
    st.stop()

total_products = len(filtered_df)

total_brands = filtered_df["brand_name"].nunique()

average_rating = filtered_df["rating"].mean()

average_price = filtered_df["price_usd"].mean()

total_reviews = filtered_df["reviews"].sum()

st.markdown("### ✦ The numbers at a glance")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Products", f"{total_products:,}")

with col2:
    st.metric("Brands", f"{total_brands:,}")

with col3:
    st.metric(
        "Avg. Rating",
        f"{average_rating:.2f}" if pd.notna(average_rating) else "N/A"
    )

with col4:
    st.metric(
        "Avg. Price",
        f"${average_price:.2f}" if pd.notna(average_price) else "N/A"
    )

with col5:
    st.metric("Reviews", f"{total_reviews:,.0f}")

st.divider()

# ============================================================
# 10. CHART STYLE FUNCTION
# ============================================================

sns.set_theme(style="whitegrid")

def style_chart(fig, ax, title):

    ax.set_title(
        title,
        fontsize=14,
        fontweight="bold",
        color=PURPLE,
        pad=18
    )

    ax.set_facecolor("#FFFFFF")
    fig.patch.set_facecolor("#FFFFFF")

    ax.tick_params(
        colors=DARK_TEXT,
        labelsize=9
    )

    ax.xaxis.label.set_color(NAVY)
    ax.yaxis.label.set_color(NAVY)

    ax.grid(axis="y", alpha=0.18)

    sns.despine(ax=ax)

    fig.tight_layout()

# ============================================================
# 11. PRICE ANALYSIS
# ============================================================

st.markdown(
    '<div class="section-label">01 / PRODUCT PRICING</div>',
    unsafe_allow_html=True
)

st.header("The price perspective")

col1, col2 = st.columns(2)

with col1:

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.histplot(
        filtered_df["price_usd"].dropna(),
        bins=30,
        kde=True,
        color=MAGENTA,
        ax=ax
    )

    ax.set_xlabel("Price (USD)")
    ax.set_ylabel("Number of products")

    style_chart(fig, ax, "Product Price Distribution")

    st.pyplot(fig)
    plt.close(fig)

with col2:

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.boxplot(
        x=filtered_df["price_usd"].dropna(),
        color="#C9A4D7",
        ax=ax
    )

    ax.set_xlabel("Price (USD)")

    style_chart(fig, ax, "Price Range & Outliers")

    st.pyplot(fig)
    plt.close(fig)

st.divider()

# ============================================================
# 12. BRAND ANALYSIS
# ============================================================

st.markdown(
    '<div class="section-label">02 / BRAND DISCOVERY</div>',
    unsafe_allow_html=True
)

st.header("The brands behind the beauty")

brand_counts = (
    filtered_df["brand_name"]
    .value_counts()
    .head(10)
    .sort_values()
)

fig, ax = plt.subplots(figsize=(11, 6))

brand_counts.plot(
    kind="barh",
    color=CHART_COLORS[:len(brand_counts)],
    ax=ax
)

ax.set_xlabel("Number of products")
ax.set_ylabel("Brand")

style_chart(fig, ax, "Top 10 Brands by Product Count")

st.pyplot(fig)
plt.close(fig)

st.subheader("The highest rated brands")

brand_ratings = (
    filtered_df.groupby("brand_name")
    .agg(
        average_rating=("rating", "mean"),
        product_count=("product_id", "count")
    )
)

brand_ratings = (
    brand_ratings[
        brand_ratings["product_count"] >= 5
    ]
    .sort_values("average_rating", ascending=False)
    .head(10)
)

st.dataframe(
    brand_ratings.round(2),
    use_container_width=True
)

st.divider()

# ============================================================
# 13. CATEGORY ANALYSIS
# ============================================================

st.markdown(
    '<div class="section-label">03 / CATEGORY TRENDS</div>',
    unsafe_allow_html=True
)

st.header("Exploring the beauty categories")

col1, col2 = st.columns(2)

category_counts = (
    filtered_df["primary_category"]
    .value_counts()
    .head(10)
)

with col1:

    fig, ax = plt.subplots(figsize=(8, 6))

    category_counts.sort_values().plot(
        kind="barh",
        color="#8793B7",
        ax=ax
    )

    ax.set_xlabel("Number of products")
    ax.set_ylabel("Category")

    style_chart(fig, ax, "Most Popular Categories")

    st.pyplot(fig)
    plt.close(fig)

with col2:

    category_prices = (
        filtered_df.groupby("primary_category")["price_usd"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(8, 6))

    category_prices.plot(
        kind="barh",
        color=MAGENTA,
        ax=ax
    )

    ax.set_xlabel("Average price (USD)")
    ax.set_ylabel("Category")

    style_chart(fig, ax, "Average Price by Category")

    st.pyplot(fig)
    plt.close(fig)

st.divider()

# ============================================================
# 14. CUSTOMER ENGAGEMENT
# ============================================================

st.markdown(
    '<div class="section-label">04 / CUSTOMER EXPERIENCE</div>',
    unsafe_allow_html=True
)

st.header("What customers are saying")

col1, col2 = st.columns(2)

with col1:

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.histplot(
        filtered_df["reviews"].dropna(),
        bins=30,
        color=NAVY,
        ax=ax
    )

    ax.set_xlabel("Number of reviews")
    ax.set_ylabel("Number of products")

    style_chart(fig, ax, "Customer Review Distribution")

    st.pyplot(fig)
    plt.close(fig)

with col2:

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.histplot(
        filtered_df["rating"].dropna(),
        bins=20,
        color=ROSE,
        ax=ax
    )

    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of products")

    style_chart(fig, ax, "Product Rating Distribution")

    st.pyplot(fig)
    plt.close(fig)

st.divider()

# ============================================================
# 15. PRODUCT AVAILABILITY
# ============================================================

st.markdown(
    '<div class="section-label">05 / PRODUCT AVAILABILITY</div>',
    unsafe_allow_html=True
)

st.header("Available or out of stock?")

if "out_of_stock" in filtered_df.columns:

    stock_counts = (
        filtered_df["out_of_stock"]
        .value_counts()
        .reindex([0, 1], fill_value=0)
    )

    fig, ax = plt.subplots(figsize=(7, 5))

    ax.pie(
        stock_counts,
        labels=["Available", "Out of Stock"],
        autopct="%1.1f%%",
        startangle=90,
        colors=[NAVY, MAGENTA],
        textprops={"color": PURPLE, "fontsize": 11},
        wedgeprops={"edgecolor": "white", "linewidth": 2}
    )

    ax.set_title(
        "Product Stock Availability",
        color=PURPLE,
        fontweight="bold"
    )

    fig.patch.set_facecolor("#FFFFFF")

    st.pyplot(fig)
    plt.close(fig)

st.divider()

# ============================================================
# 16. CORRELATION ANALYSIS
# ============================================================

st.markdown(
    '<div class="section-label">06 / DATA RELATIONSHIPS</div>',
    unsafe_allow_html=True
)

st.header("Behind the numbers")

correlation_columns = [
    "price_usd",
    "rating",
    "reviews",
    "loves_count"
]

correlation_data = filtered_df[
    correlation_columns
].corr()

fig, ax = plt.subplots(figsize=(9, 6))

sns.heatmap(
    correlation_data,
    annot=True,
    cmap="PuRd",
    fmt=".2f",
    linewidths=0.8,
    ax=ax
)

style_chart(fig, ax, "Correlation Between Product Variables")

st.pyplot(fig)
plt.close(fig)

st.caption(
    "Correlation indicates association between variables, "
    "not necessarily causation."
)

st.divider()

# ============================================================
# 17. PRODUCT EXPLORER
# ============================================================

st.markdown(
    '<div class="section-label">07 / DISCOVER PRODUCTS</div>',
    unsafe_allow_html=True
)

st.header("A closer look at the products")

display_columns = [
    "product_name",
    "brand_name",
    "primary_category",
    "price_usd",
    "rating",
    "reviews"
]

available_columns = [
    column for column in display_columns
    if column in filtered_df.columns
]

st.dataframe(
    filtered_df[available_columns].sort_values(
        "rating",
        ascending=False,
        na_position="last"
    ),
    use_container_width=True,
    hide_index=True
)

# ============================================================
# 18. CLOSING SECTION
# ============================================================

st.markdown("""
<div class="insight-card">

<h3>✿ Beauty meets business intelligence.</h3>

<p>
From product pricing to customer engagement,
this project explores how data can uncover
meaningful patterns across the beauty industry.
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">

<p style="font-family:'Playfair Display',serif;
font-size:20px;">
The Beauty Edit ✿
</p>

<p>
Built with Python · Pandas · Seaborn · Matplotlib · Streamlit
</p>

</div>
""", unsafe_allow_html=True)
