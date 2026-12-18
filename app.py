import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# Cấu hình trang và tiêu đề
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

# 1. Tạo dữ liệu, tính điểm tổng kết và xếp loại
df = pd.DataFrame({
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 7.0, 9.5, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.4, 6.2, 9.2, 7.2, 6.0, 8.6, 7.2, 7.4, 9.6],
})

df["Tổng kết"] = (
    0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]
).round(2)


def xep_loai(diem):
  if diem >= 8.5:
    return "Giỏi"
  if diem >= 7.0:
    return "Khá"
  if diem >= 5.0:
    return "Trung bình"
  return "Yếu"


df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 2. Bảng điểm của 10 sinh viên
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 3. Thống kê cơ bản
diem_tb = round(df["Tổng kết"].mean(), 2)
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", diem_tb)
c2.metric("Điểm cao nhất", f"{sv_max['Họ tên']} ({sv_max['Tổng kết']})")
c3.metric("Điểm thấp nhất", f"{sv_min['Họ tên']} ({sv_min['Tổng kết']})")
c4.metric("Số sinh viên đạt (≥ 5.0)", f"{so_dat}/{len(df)}")

# 4. Danh sách xổ xuống chọn sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
sv_chon = st.selectbox("Chọn sinh viên", df["Họ tên"])
sv_row = df[df["Họ tên"] == sv_chon].iloc[0]

st.write(
    "Chuyên cần:",
    sv_row["Chuyên cần"],
    "| Giữa kỳ:",
    sv_row["Giữa kỳ"],
    "| Cuối kỳ:",
    sv_row["Cuối kỳ"],
    "| Điểm tổng kết:",
    sv_row["Tổng kết"],
    "| Xếp loại:",
    sv_row["Xếp loại"],
)

# 5. Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết")
df_ve = df.sort_values("Họ tên", ascending=False)

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df_ve["Họ tên"], df_ve["Tổng kết"], color="#4C8DF6")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
plt.tight_layout()
st.pyplot(fig)

# 6. Thông tin người tạo ở cuối trang (chữ nhỏ)
st.caption("Họ và tên: [Điền họ tên của bạn] - MSSV: [Điền MSSV của bạn]")
