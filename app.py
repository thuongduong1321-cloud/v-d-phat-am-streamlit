import streamlit as st
import pandas as pd
import random

# Link CSV từ Google Sheets
sheet_url = "https://docs.google.com/spreadsheets/d/1V_5EkMtSUzqmCEmWq2X7VxSd9TNGn2OQBQRNvO-DAKY/export?format=csv"

@st.cache_data
def load_data(url):
    return pd.read_csv(url)

def generate_exercise(df, selected_type):
    filtered_df = df[df['Loại âm'].str.lower() == selected_type.lower()]
    nhom_am_list = filtered_df['Nhóm âm'].unique()

    if len(nhom_am_list) < 2:
        return None, "Không đủ nhóm âm để tạo bài tập."

    nhom_am_chinh = random.choice(nhom_am_list)
    df_chinh = filtered_df[filtered_df['Nhóm âm'] == nhom_am_chinh]

    if len(df_chinh) < 3:
        return None, f"Không đủ từ trong nhóm âm {nhom_am_chinh} để tạo bài tập."

    tu_chinh = df_chinh.sample(3)
    nhom_am_khac = [am for am in nhom_am_list if am != nhom_am_chinh]
    df_khac = filtered_df[filtered_df['Nhóm âm'].isin(nhom_am_khac)]

    if df_khac.empty:
        return None, "Không tìm thấy từ khác nhóm âm để tạo bài tập."

    tu_khac = df_khac.sample(1)
    cau_hoi = pd.concat([tu_chinh, tu_khac]).sample(frac=1).reset_index(drop=True)

    return cau_hoi, None

st.title("🎧 Bài tập phát âm tiếng Anh tự động")

df = load_data(sheet_url)
loai_am_list = df['Loại âm'].dropna().unique()
selected_type = st.selectbox("Chọn loại âm muốn luyện:", loai_am_list)

if st.button("Tạo bài tập"):
    cau_hoi, error = generate_exercise(df, selected_type)
    if error:
        st.warning(error)
    else:
        st.subheader("🔍 Câu hỏi luyện phát âm")
        for i, row in enumerate(cau_hoi.itertuples(), 1):
            st.write(f"{chr(64+i)}. {row._1} ({row._2})")
        st.markdown(f"👉 3 từ có nhóm âm **{cau_hoi['Nhóm âm'].mode()[0]}**, 1 từ khác biệt.")
