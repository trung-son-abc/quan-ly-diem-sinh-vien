import streamlit as st
import pandas as pd

# 1. CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# 2. TIÊU ĐỀ
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm và xếp loại sinh viên")

# 3. TẠO DỮ LIỆU
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 8.5, 7, 9.5, 8 ,7,7,8,6,9],
    "Giua_ky": [7.5, 8, 7, 8.5, 7,5,8,9,8,7],
    "Cuoi_ky": [8, 7.5, 8, 9, 8.5,8,9,9,8,6]
}

df = pd.DataFrame(data)

# 4. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 5. XẾP LOẠI
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 6. HIỂN THỊ BẢNG ĐIỂM
st.subheader("1. Bảng điểm sinh viên")

st.dataframe(
    df.rename(columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại"
    }),
    use_container_width=True
)

# 7. THỐNG KÊ
diem_tb = df["Tong_ket"].mean()

sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]

so_sv_dat = (df["Tong_ket"] >= 5).sum()

st.subheader("2. Thống kê kết quả học tập")

cot1, cot2, cot3 = st.columns(3)

cot1.metric("Điểm trung bình", round(diem_tb, 2))
cot2.metric("Số sinh viên đạt", int(so_sv_dat))
cot3.metric("Tổng số sinh viên", len(df))

st.write("Sinh viên có điểm cao nhất:",
         sv_cao["Ho_ten"],
         "-", sv_cao["Tong_ket"])

st.write("Sinh viên có điểm thấp nhất:",
         sv_thap["Ho_ten"],
         "-", sv_thap["Tong_ket"])

# 8. CHỌN SINH VIÊN
st.subheader("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 9. BIỂU ĐỒ
st.subheader("4. Biểu đồ điểm tổng kết")

chart_data = df.set_index("Ho_ten")["Tong_ket"]

st.bar_chart(chart_data)

# 10. THÔNG TIN NGƯỜI TẠO
st.markdown("---")
st.caption("Người tạo: Võ Hoàng Trung Sơn")
st.caption("MSSV: 051208009438")
