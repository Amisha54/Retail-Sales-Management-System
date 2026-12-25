
# -------------------- IMPORT LIBRARIES --------------------

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from interface.login import show_login
from product import import_products
from sales import import_sales


# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="Retail Sales Management System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",

    menu_items={
    "About": """

A smart platform for managing retail products, sales and inventory with interactive dashboards and business insights.

**Key Features:**

- Admin Login
- Product Management
- Sales Management
- Inventory and Stock Management
- Interactive Sales Dashboard
- Business Insights and Data Visualization
- CSV Data Import and Export

**Technologies Used:**

Python | Streamlit | MySQL | Pandas | Plotly
"""
}
)


# -------------------- SESSION STATE --------------------

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False


# ==========================================================
#                  ANALYTICS DASHBOARD
# ==========================================================

def show_dashboard():


    # -------------------- DARK THEME --------------------

    bg = "#111827"
    card = "#1F2937"
    text = "#FFFFFF"
    sidebar = "#111827"
    plot = "plotly_dark"


    
    # -------------------- CUSTOM CSS --------------------

    st.markdown("""
    <style>
    
    /* Main Background */
    .stApp {
        background: linear-gradient(
            135deg,
            #0B1120,
            #111C32,
            #0F172A
        );
        color: #F8FAFC;
    }

    /* Main Content Spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #0F172A,
            #172554
        );
        border-right: 1px solid #263B60;
    }

    section[data-testid="stSidebar"] * {
        color: #F8FAFC !important;
    }

    /* Dashboard Header */
    .header {
        background: linear-gradient(
            110deg,
            #1D4ED8,
            #0284C7,
            #06B6D4
        );
        padding: 32px;
        border-radius: 20px;
        margin-bottom: 30px;
        box-shadow: 0 12px 30px rgba(2, 132, 199, 0.20);
        border: 1px solid rgba(255,255,255,0.15);
    }

    .title {
        font-size: 38px;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: 0.5px;
    }

    .subtitle {
        font-size: 16px;
        color: #E0F2FE;
        margin-top: 8px;
    }

    /* KPI Cards */
    div[data-testid="stMetric"] {
        background: linear-gradient(
            145deg,
            #1E293B,
            #172554
        );
        padding: 22px 20px;
        border-radius: 18px;
        border: 1px solid #334B70;
        box-shadow: 0 8px 20px rgba(0,0,0,0.20);
        transition: 0.3s ease;
    }

    div[data-testid="stMetric"]:hover {
        border: 1px solid #38BDF8;
        transform: translateY(-4px);
        box-shadow: 0 10px 25px rgba(14,165,233,0.15);
    }

    div[data-testid="stMetricLabel"] p {
        color: #CBD5E1 !important;
        font-size: 14px !important;
        font-weight: 600 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #38BDF8 !important;
        font-size: 30px !important;
        font-weight: 800 !important;
    }

    /* Headings */
    h1, h2, h3, h4 {
        color: #F8FAFC !important;
        font-weight: 700 !important;
    }

    /* Text */
    .stMarkdown p {
        color: #E2E8F0;
    }

    /* Charts */
    div[data-testid="stPlotlyChart"] {
        background: #172338;
        border: 1px solid #263B60;
        border-radius: 16px;
        padding: 12px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.15);
    }

    /* Input Fields */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background-color: #1E293B;
        border: 1px solid #334155;
        border-radius: 10px;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {
        background: linear-gradient(
            90deg,
            #2563EB,
            #0891B2
        );
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 600;
        transition: 0.3s;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background: linear-gradient(
            90deg,
            #1D4ED8,
            #0E7490
        );
        color: white;
        border: none;
    }

    /* Data Table */
    div[data-testid="stDataFrame"] {
        border: 1px solid #334155;
        border-radius: 12px;
        overflow: hidden;
    }

    /* Divider */
    hr {
        border-color: #334155;
    }

    </style>
    """, unsafe_allow_html=True)

    # -------------------- LOAD DATA --------------------

    try:

        df = pd.read_csv(
            "Retail_Sales_Dataset 2023-2025.csv"
        )

        df["Date"] = pd.to_datetime(
            df["Date"],
            format="%d-%m-%Y"
        )

    except FileNotFoundError:

        st.error(
            "CSV file not found: Retail_Sales_Dataset 2023-2025.csv"
        )

        st.info(
            "Please keep the CSV file in the same folder as main.py."
        )

        return

    except Exception as e:

        st.error(f"Data Loading Error: {e}")
        return


    # -------------------- DATE COLUMNS --------------------

    df["Year"] = df["Date"].dt.year

    df["Month"] = df["Date"].dt.month_name()

    month_order = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    df["Month"] = pd.Categorical(
        df["Month"],
        categories=month_order,
        ordered=True
    )


    # -------------------- HEADER --------------------


    st.markdown(
        """
        <div class="header">
            <div class="title">
                📊 Retail Sales Dashboard
            </div>
            <div class="subtitle">
                Sales Performance | Business Insights | Analytics
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


    # -------------------- SIDEBAR FILTERS --------------------

    # Default Page
    page = "Sales Dashboard"

    # Management Dropdown
    with st.sidebar.expander("Management", expanded=False):

        page = st.radio(
            "Select Module",
            [
                "Sales Dashboard",
                "Product Management",
                "Sales Management"
            ],
            key="management_page"
        )

    # Page Navigation
    if page == "Product Management":
        import_products()
        return

    elif page == "Sales Management":
        import_sales()
        return

    # -------------------- FILTERS --------------------

    with st.sidebar.expander("☰ Filters", expanded=True):

        year = st.multiselect(
            "Select Year",
            sorted(df["Year"].unique()),
            default=sorted(df["Year"].unique())
        )

        st.divider()

        city = st.multiselect(
            "Select City",
            sorted(df["City"].unique()),
            default=sorted(df["City"].unique())
        )

        store = st.multiselect(
            "Select Store",
            sorted(df["Store"].unique()),
            default=sorted(df["Store"].unique())
        )

        st.divider()

        st.markdown("🛍️ SALES DETAILS")

        category = st.multiselect(
            "Select Category",
            sorted(df["Category"].unique()),
            default=sorted(df["Category"].unique())
        )

        payment = st.multiselect(
            "Payment Mode",
            sorted(df["Payment_Mode"].unique()),
            default=sorted(df["Payment_Mode"].unique())
        )

        customer = st.multiselect(
            "Customer Type",
            sorted(df["Customer_Type"].unique()),
            default=sorted(df["Customer_Type"].unique())
        )

    # -------------------- FILTER DATA --------------------

    filtered_df = df[
        (df["Year"].isin(year)) &
        (df["City"].isin(city)) &
        (df["Store"].isin(store)) &
        (df["Category"].isin(category)) &
        (df["Payment_Mode"].isin(payment)) &
        (df["Customer_Type"].isin(customer))
    ]

    # -------------------- LOGOUT BUTTON --------------------

    st.sidebar.divider()

    if st.sidebar.button(
        "🚪 Logout",
        use_container_width=True,
        key="dashboard_logout"
    ):
        st.session_state["logged_in"] = False
        st.session_state.pop("management_page", None)
        st.rerun()
    # -------------------- EMPTY DATA CHECK --------------------

    if filtered_df.empty:

        st.warning(
            "No sales data found for selected filters. "
            "Please select different filter options."
        )

        return


    # -------------------- KPI CALCULATIONS --------------------

    total_sales = filtered_df["Total_Sales"].sum()

    total_orders = len(filtered_df)

    total_quantity = filtered_df["Quantity"].sum()

    avg_sales = filtered_df["Total_Sales"].mean()

    top_category = (
        filtered_df.groupby("Category")["Total_Sales"]
        .sum()
        .idxmax()
    )


    # -------------------- KPI CARDS --------------------

    st.subheader("📌 Sales Overview")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "💰 Total Sales",
        f"₹ {total_sales:,.0f}"
    )

    c2.metric(
        "🛒 Orders",
        total_orders
    )

    c3.metric(
        "📦 Quantity",
        f"{total_quantity:,}"
    )

    c4.metric(
        "📈 Avg Sale",
        f"₹ {avg_sales:,.0f}"
    )

    c5.metric(
        "🏆 Top Category",
        top_category
    )


    # -------------------- MONTHLY SALES TREND --------------------

    st.subheader("📈 Monthly Sales Trend")

    monthly_sales = (
        filtered_df.groupby(
            ["Year", "Month"],
            observed=True
        )["Total_Sales"]
        .sum()
        .reset_index()
    )

    fig1 = px.line(
        monthly_sales,
        x="Month",
        y="Total_Sales",
        color="Year",
        markers=True,
        title="Monthly Sales Trend"
    )

    fig1.update_layout(
        template=plot,
        height=420,
        hovermode="x unified"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )


    # -------------------- CATEGORY-WISE SALES --------------------

    st.subheader("📊 Category and Payment Analysis")

    category_sales = (
        filtered_df.groupby("Category")["Total_Sales"]
        .sum()
        .reset_index()
    )

    payment_sales = (
        filtered_df.groupby("Payment_Mode")["Total_Sales"]
        .sum()
        .reset_index()
    )

    col1, col2 = st.columns(2)

    with col1:

        fig2 = px.bar(
            category_sales,
            x="Category",
            y="Total_Sales",
            color="Category",
            text_auto=True,
            title="Category-wise Sales"
        )

        fig2.update_layout(
            template=plot,
            height=420
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    with col2:

        fig3 = px.pie(
            payment_sales,
            names="Payment_Mode",
            values="Total_Sales",
            hole=0.55,
            title="Payment Mode Distribution"
        )

        fig3.update_layout(
            template=plot,
            height=420
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )


    # -------------------- CITY-WISE SALES --------------------

    st.subheader("🏙️ City-wise Sales")

    city_sales = (
        filtered_df.groupby("City")["Total_Sales"]
        .sum()
        .reset_index()
    )

    fig4 = px.bar(
        city_sales,
        x="City",
        y="Total_Sales",
        color="City",
        text_auto=True,
        title="City-wise Sales"
    )

    fig4.update_layout(
        template=plot,
        height=450,
        showlegend=False
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )


        # -------------------- TOP 10 PRODUCTS & STORE-WISE SALES --------------------

    col1, col2 = st.columns(2)

    # TOP 10 PRODUCTS
    with col1:
        st.subheader("🏆 Top 10 Products by Sales")

        top_10_products = (
            filtered_df.groupby("Product")["Total_Sales"]
            .sum()
            .reset_index()
            .sort_values(by="Total_Sales", ascending=False)
            .head(10)
        )

        fig_top = px.bar(
            top_10_products,
            x="Total_Sales",
            y="Product",
            orientation="h",
            color="Product",
            title="Top 10 Products"
        )

        fig_top.update_layout(
            template=plot,
            height=450,
            showlegend=False,
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            fig_top,
            use_container_width=True
        )

    # STORE-WISE SALES
    with col2:
        st.subheader("🏬 Store-wise Sales")

        store_sales = (
            filtered_df.groupby("Store")["Total_Sales"]
            .sum()
            .reset_index()
            .sort_values(by="Total_Sales", ascending=False)
        )

        fig_store = px.pie(
            store_sales,
            names="Store",
            values="Total_Sales",
            hole=0.55,
            title="Sales Distribution by Store"
        )

        fig_store.update_traces(
            textinfo="percent+label",
            textposition="inside"
        )

        fig_store.update_layout(
            template=plot,
            height=450
        )

        st.plotly_chart(
            fig_store,
            use_container_width=True
        )

    # -------------------- CUSTOMER TYPE ANALYSIS --------------------

    st.subheader("👥 Customer Type Analysis")

    customer_sales = (
        filtered_df.groupby("Customer_Type")["Total_Sales"]
        .sum()
        .reset_index()
    )

    fig6 = px.pie(
        customer_sales,
        names="Customer_Type",
        values="Total_Sales",
        hole=0.5,
        title="Sales by Customer Type"
    )

    fig6.update_layout(
        template=plot,
        height=420
    )

    st.plotly_chart(
        fig6,
        use_container_width=True
    )


    # -------------------- BUSINESS INSIGHTS --------------------

    st.subheader("📈 Key Business Insights")

    st.write("""
    • City-wise analysis identifies the top performing locations.

    • Category-wise sales analysis highlights the highest revenue generating categories.

    • Monthly sales trend shows sales performance and growth patterns.

    • Customer type analysis helps understand customer buying behavior.

    • Payment mode analysis shows preferred payment methods.

    • Top product analysis identifies products contributing maximum revenue.
    """)


    # -------------------- DOWNLOAD CSV FILE --------------------

    st.subheader("📥 Download Data")

    csv = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download CSV",
        data=csv,
        file_name="Retail_Sales_Dataset_2023_2025.csv",
        mime="text/csv"
    )

        # -------------------- FOOTER --------------------

    st.divider()

    st.markdown(
        """
        <center>

        **Retail Sales Analytics Dashboard**

        An interactive dashboard for analyzing sales trends,
        customer behavior, product performance and business insights.


        Technologies: Python | Pandas | Streamlit | Plotly | MySQL


        </center>
        """,
        unsafe_allow_html=True
    )

# ==========================================================
#                  APPLICATION NAVIGATION
# ==========================================================

if not st.session_state["logged_in"]:

    show_login()

else:

    show_dashboard()
