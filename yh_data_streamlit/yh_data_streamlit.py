import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="YH Ansökningar 2020-2022",
    layout="wide"
)

st.markdown("""
    <style>
        .block-container {
            padding-top: 1rem;
            padding-bottom: 0rem;
        }
    </style>
    """, unsafe_allow_html=True)

st.markdown("""
    <style>
        /* Importera Bookman Old Style eller liknande serif font */
        @import url('https://fonts.googleapis.com/css2?family=Merriweather:wght@300;400;700&display=swap');
        
        /* Global styling */
        * {
            font-family: 'Bookman Old Style', 'Merriweather', Georgia, serif !important;
        }
        
        /* Bakgrund*/
        .stApp {
            background-color: #1a2332;
        }
        
        /* Ta bort vit header överst */
        header {
            background-color: #1a2332 !important;
        }
        
        header[data-testid="stHeader"] {
            background-color: #1a2332 !important;
        }
        
        /* Sidebar - mörkare blå */
        [data-testid="stSidebar"] {
            background-color: #0f1823;
        }
        
        [data-testid="stSidebar"] > div:first-child {
            background-color: #0f1823;
        }
        
        /* All text - krämvit */
        .stApp, p, span, div, label {
            color: #f5f5dc !important;
        }
        
        /* Rubriker - krämvit */
        h1, h2, h3, h4, h5, h6 {
            color: #f5f5dc !important;
            font-weight: bold !important;
        }
        
        /* Huvudrubrik extra styling */
        h1 {
            font-size: 3rem !important;
            text-align: center;
            margin-bottom: 1rem;
        }
        
        /* Ta bort padding */
        .block-container {
            padding-top: 1rem;
        }
        
        /* Metrics (KPI-boxarna) */
        [data-testid="stMetricValue"] {
            color: #f5f5dc !important;
            font-size: 2rem !important;
        }
        
        [data-testid="stMetricLabel"] {
            color: #f5f5dc !important;
        }
        
        /* Tabeller - mörk blå bakgrund */
        .stDataFrame {
            background-color: #1a2332 !important;
        }
        
        .stDataFrame td, .stDataFrame th {
            background-color: #1a2332 !important;
            color: #f5f5dc !important;
        }
        
        /* Inputfält - BLÅ BAKGRUND, KRÄMVIT TEXT */
        .stTextInput input {
            background-color: #2a3f5f !important;
            color: #f5f5dc !important;
            border: 1px solid #87CEEB !important;
        }
        
        /* Selectbox - BLÅ BAKGRUND, KRÄMVIT TEXT */
        .stSelectbox > div > div {
            background-color: #2a3f5f !important;
            color: #f5f5dc !important;
        }
        
        /* Multiselect container */
        .stMultiSelect > div > div {
            background-color: #2a3f5f !important;
            color: #f5f5dc !important;
            border: 1px solid #87CEEB !important;
        }
        
        /* Ta bort focus-ram */
        .stMultiSelect > div > div:focus-within {
            border: 1px solid #87CEEB !important;
            box-shadow: none !important;
        }
        
        /* Multiselect dropdown - BLÅ BAKGRUND */
        [data-baseweb="popover"] {
            background-color: #2a3f5f !important;
        }
        
        [data-baseweb="select"] > div {
            background-color: #2a3f5f !important;
            color: #f5f5dc !important;
            border: 1px solid #87CEEB !important;
        }
        
        /* Ta bort röd focus-border */
        [data-baseweb="select"] > div:focus-within {
            border: 1px solid #87CEEB !important;
            box-shadow: none !important;
        }
        
        /* Multiselect tags - VIT BAKGRUND, MÖRK BLÅ TEXT */
        .stMultiSelect [data-baseweb="tag"] {
            background-color: #FFFFFF !important;
            color: #1a2332 !important;
            font-weight: normal !important;
        }
        
        span[data-baseweb="tag"] {
            background-color: #FFFFFF !important;
            color: #1a2332 !important;
            font-weight: normal !important;
        }
        
        /* Text inuti tags - MÖRK BLÅ */
        [data-baseweb="tag"] span {
            color: #1a2332 !important;
        }
        
        /* X-knapp i tags - MÖRK BLÅ och synlig */
        [data-baseweb="tag"] span[role="button"] {
            color: #1a2332 !important;
            opacity: 1 !important;
        }
        
        [data-baseweb="tag"] svg {
            fill: #1a2332 !important;
        }
        
        /* Pil-knapparna - VITA */
        button[kind="secondary"] {
            color: #FFFFFF !important;
        }
        
        [data-baseweb="select"] button {
            color: #FFFFFF !important;
        }
        
        /* Dropdown arrow - VIT */
        .stMultiSelect svg, .stSelectbox svg {
            fill: #FFFFFF !important;
        }
        
        /* Men INTE X-knappen i tags */
        [data-baseweb="tag"] svg {
            fill: #1a2332 !important;
        }
        
        /* Dropdown options - BLÅ BAKGRUND, KRÄMVIT TEXT */
        [role="option"] {
            background-color: #2a3f5f !important;
            color: #f5f5dc !important;
        }
        
        /* Dropdown options hover - LJUS BLÅ */
        [role="option"]:hover {
            background-color: #87CEEB !important;
            color: #1a2332 !important;
        }
        
        /* Slider */
        .stSlider > div > div > div {
            background-color: #87CEEB !important;
        }
        
        .stSlider label {
            color: #f5f5dc !important;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            background-color: #2a3f5f;
        }
        
        .stTabs [data-baseweb="tab"] {
            color: #f5f5dc !important;
        }
        
        /* Info-boxar */
        .stInfo {
            background-color: #2a3f5f !important;
            color: #f5f5dc !important;
        }
        
        /* Sidebar labels - krämvit */
        [data-testid="stSidebar"] label {
            color: #f5f5dc !important;
        }
        
        /* Plotly bakgrund */
        .js-plotly-plot .plotly {
            background-color: #1a2332 !important;
        }
        
        .plot-container {
            background-color: #1a2332 !important;
        }
            
        /* Ta bort fetstil från dropdown options BARA i sidebar */
        [data-testid="stSidebar"] [role="option"] {
            font-weight: normal !important;
        }

        [data-testid="stSidebar"] [role="option"] span {
            font-weight: normal !important;
        }
    </style>
    """, unsafe_allow_html=True)

@st.cache_data
def load_data():
    df = pd.read_csv('../cleaned_yh_data.csv')
    return df

df = load_data()

BESLUT_COLORS = {
    'Beviljad': '#90EE90',
    'Avslag': '#FF6B6B',
    'Ej beviljad': '#87CEEB'
}

st.markdown("<h1 style='text-align: center; color: #1f77b4;'>YH Ansökningar 2020-2022</h1>", 
            unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>Yrkeshögskolans ansökningsomgångar</p>", 
            unsafe_allow_html=True)
st.markdown("---")

st.sidebar.header("Filtrering")
selected_year = st.sidebar.multiselect(
    "Välj år",
    options=df['År'].unique() if 'År' in df.columns else [],
    default=df['År'].unique() if 'År' in df.columns else []
)

selected_beslut = st.sidebar.multiselect(
    "Välj beslut",
    options=df['Beslut'].unique(),
    default=df['Beslut'].unique()
)

if selected_year:
    df_filtered = df[df['År'].isin(selected_year)]
else:
    df_filtered = df

df_filtered = df_filtered[df_filtered['Beslut'].isin(selected_beslut)]

selected_kommun = st.sidebar.multiselect(
    "Kommun",
    options=sorted(df['Kommun'].unique()),
    default=[]
)

if selected_kommun:
    df_filtered = df_filtered[df_filtered['Kommun'].isin(selected_kommun)]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Totalt antal ansökningar", len(df_filtered))

with col2:
    beviljade = len(df_filtered[df_filtered['Beslut'] == 'Beviljad'])
    st.metric("Beviljade", beviljade)

with col3:
    avslag = len(df_filtered[df_filtered['Beslut'].isin(['Avslag', 'Ej beviljad'])])
    st.metric("Avslag/Ej beviljad", avslag)

with col4:
    totala_platser = df_filtered['Beviljade platser totalt'].sum()
    st.metric("Totala beviljade platser", int(totala_platser))

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    fig = px.pie(df_filtered, names='Beslut', 
                title='Fördelning av beslut',
                color='Beslut',
                color_discrete_map=BESLUT_COLORS)
    fig.update_layout(
        plot_bgcolor='#1a2332',
        paper_bgcolor='#1a2332',
        font=dict(
            color='#f5f5dc',
            family='Bookman Old Style, Merriweather, Georgia, serif'
        ),
        title_font_color='#f5f5dc',
        title_font_size=28,
        legend=dict(
            bgcolor='#1a2332',
            font=dict(
                color='#f5f5dc',
                size=14 
            )
        )
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    top_areas = df_filtered['Utbildningsområde'].value_counts().head(10)
    fig = px.bar(x=top_areas.values, y=top_areas.index, 
                orientation='h',
                labels={'x': 'Antal', 'y': 'Utbildningsområde'},
                title='Topp 10 Utbildningsområde')
    fig.update_traces(marker_color='#87CEEB')
    fig.update_layout(
        plot_bgcolor='#1a2332',
        paper_bgcolor='#1a2332',
        font=dict(
            color='#f5f5dc',
            family='Bookman Old Style, Merriweather, Georgia, serif',
            size=14
        ),
        title_font_color='#f5f5dc',
        title_font_size=28,
        xaxis=dict(
            color='#f5f5dc',
            gridcolor='#2a3f5f',
            tickfont=dict(color='#f5f5dc', size=14)
        ),
        yaxis=dict(
            color='#f5f5dc',
            gridcolor='#2a3f5f',
            tickfont=dict(color='#f5f5dc', size=14)
        )
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Beviljade platser per kommun (Topp 15)")
kommun_platser = df_filtered.groupby('Kommun')['Beviljade platser totalt'].sum().sort_values(ascending=False).head(15)
fig = px.bar(x=kommun_platser.index, y=kommun_platser.values,
            labels={'x': 'Kommun', 'y': 'Beviljade platser'})
fig.update_traces(marker_color='#87CEEB')
fig.update_layout(
    plot_bgcolor='#1a2332',
    paper_bgcolor='#1a2332',
    font=dict(
        color='#f5f5dc',
        family='Bookman Old Style, Merriweather, Georgia, serif',
        size=14
    ),
    xaxis=dict(
        color='#f5f5dc',
        gridcolor='#2a3f5f',
        tickfont=dict(color='#f5f5dc', size=12)
    ),
    yaxis=dict(
        color='#f5f5dc',
        gridcolor='#2a3f5f',
        tickfont=dict(color='#f5f5dc', size=12)
    )
)
fig.update_xaxes(tickangle=45)
st.plotly_chart(fig, use_container_width=True)

# Line diagram
df_timeline = df.groupby('År').agg(
    {'Sökta platser totalt': 'sum', 
    'Beviljade platser totalt': 'sum'}
).reset_index()

df_timeline = df_timeline.rename(columns={
    'Sökta platser totalt': 'Efterfrågan (Sökta platser)',
    'Beviljade platser totalt': 'Utbud (Beviljade platser)'
})

df_melted = df_timeline.melt(
    id_vars='År', 
    value_vars=['Efterfrågan (Sökta platser)', 'Utbud (Beviljade platser)'],
    var_name='Typ av plats',
    value_name='Antal platser'
)

# Creates a line diagram with Plotly Express
fig_line = px.line(df_melted, 
                x='År', 
                y='Antal platser', 
                color='Typ av plats',
                title='Totalt antal sökta vs beviljade platser per år',
                markers=True, 
                color_discrete_map={
                    'Efterfrågan (Sökta platser)': '#FFB6C1',
                    'Utbud (Beviljade platser)': '#90EE90'     
                },
                labels={
                    "År": "Ansökningsår",
                    "Antal platser": "Totalt antal platser (Summerat)",
                    "Typ av plats": "Platstyp" 
                }
)

fig_line.update_layout(
    plot_bgcolor='#1a2332',
    paper_bgcolor='#1a2332',
    font=dict(
        color='#f5f5dc',
        family='Bookman Old Style, Merriweather, Georgia, serif',
        size=16
    ),
    title_font_color='#f5f5dc',
    title_font_size=28,
    
    xaxis=dict(
        title='Ansökningsår', 
        color='#f5f5dc',
        gridcolor='#2a3f5f',
        tickmode='linear',
        dtick=1, 
        tickfont=dict(size=14)
    ),
    
    yaxis=dict(
        title='Totalt antal platser (Summerat)', 
        color='#f5f5dc',
        gridcolor='#2a3f5f',
        tickformat=",", 
        tickfont=dict(size=14)
    ),
    
    legend=dict(
        title='Linjer',
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1,
        bgcolor='#1a2332',
        font=dict(color='#f5f5dc', size=14)
    )
)

st.plotly_chart(fig_line, use_container_width=True)

# Table with data
st.subheader("Översikt")
st.dataframe(df_filtered, use_container_width=True)