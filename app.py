from pathlib import Path
import pandas as pd
import streamlit as st

st.title("penjualan kantin")
st.caption("aplikasi untuk memantau penjualan kantin secara real time")

# membaca dataset dan hitung omzet penjualan
data = pd.read_csv(
    Path(__file__).with_name("penjualan_kantin.csv"),
    parse_dates=["tanggal"]
)
data["omzet"] = data["harga_satuan"] * data["jumlah"]

# filter di sidebar
periode = st.sidebar.date_input(
    "pilih periode tanggal",
    value=(data["tanggal"].min(), data["tanggal"].max())
)

if len(periode) != 2:
    st.info("silahkan pilih periode dan tanggal yang valid")
    st.stop()

data = data[data.tanggal.dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("tidak ada data penjualan pada periode ini")
    st.stop()

# dua matrik utama : omzet dan jumlah penjualan
kolom1, kolom2 = st.columns(2)
omzet = f"Rp {data['omzet'].sum():,.0f}".replace(",", ".")

kolom1.metric("omzet penjualan", omzet)
kolom2.metric("jumlah penjualan", f"{data['jumlah'].sum()} unit")

# grafik dan tabel penjualan
st.subheader("omzet per hari")
omzet_harian = data.groupby(data["tanggal"].dt.date)["omzet"].sum()
st.bar_chart(omzet_harian)
st.dataframe(data, hide_index=True)