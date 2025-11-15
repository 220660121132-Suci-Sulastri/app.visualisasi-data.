import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Visualisasi TPT Indonesia 2025", layout="wide")

st.title("📊 Visualisasi Tingkat Pengangguran Terbuka (TPT) Indonesia – 2025")

st.write("""
Upload dataset TPT per provinsi (format seperti data BPS 2025 yang kamu miliki),
maka grafik akan tampil otomatis.
""")

uploaded = st.file_uploader("Upload file CSV", type=["csv"])

if uploaded is not None:
    df = pd.read_csv(uploaded)
    df.columns = df.columns.str.strip()

    df = df[df.iloc[:, 0].str.upper() != "INDONESIA"]

    prov_col = df.columns[0]
    feb_col = df.columns[1]
    agu_col = df.columns[2]

    st.subheader("📘 Preview Dataset")
    st.dataframe(df, use_container_width=True)

    bulan = st.selectbox("Pilih Periode:", ["Februari 2025", "Agustus 2025"])

    if bulan == "Februari 2025":
        df_show = df[[prov_col, feb_col]].rename(columns={prov_col: "Provinsi", feb_col: "TPT"})
    else:
        df_show = df[[prov_col, agu_col]].rename(columns={prov_col: "Provinsi", agu_col: "TPT"})

    st.subheader(f"📊 Grafik TPT Provinsi – {bulan}")
    fig = px.bar(
        df_show,
        x="Provinsi",
        y="TPT",
        color="TPT",
        title=f"Tingkat Pengangguran Terbuka {bulan}",
        color_continuous_scale="Bluered_r"
    )
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Silakan upload dataset CSV terlebih dahulu.")
