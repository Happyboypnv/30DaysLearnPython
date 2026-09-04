import numpy as np
def downcast(arr):
    dung_luong_cu = arr.nbytes
    c_min = np.min(arr)
    c_max = np.max(arr)
    if c_min >= np.iinfo(np.int8).min and c_max <= np.iinfo(np.int8).max:
        arr_moi = arr.astype(np.int8)
        kieu_moi = "int8"
    elif c_min >= np.iinfo(np.int16).min and c_max <= np.iinfo(np.int16).max:
        arr_moi = arr.astype(np.int16)
        kieu_moi = "int16"
    elif c_min >= np.iinfo(np.int32).min and c_max <= np.iinfo(np.int32).max:
        arr_moi = arr.astype(np.int32)
        kieu_moi = "int32"
    else:
        arr_moi = arr # Giữ nguyên nếu số quá lớn
        kieu_moi = "int64 (Giữ nguyên)"
    dung_luong_moi = arr_moi.nbytes
    tiet_kiem = 100 * (dung_luong_cu - dung_luong_moi) / dung_luong_cu

    print(f"Đã ép về kiểu: {kieu_moi}")
    print(f"Dung lượng giảm từ {dung_luong_cu} bytes xuống {dung_luong_moi} bytes.")
    print(f"Tiết kiệm được: {tiet_kiem}% RAM\n")

    return arr_moi
# --- CHẠY THỬ NGHIỆM ---
# Giả sử bạn load một cột "Tuổi khách hàng" gồm 1 triệu dòng, mặc định hệ thống dùng int64
cot_tuoi = np.random.randint(10, 80000000, size=1000000, dtype=np.int64)

# Gọi hàm ép kiểu
cot_tuoi_toi_uu = downcast(cot_tuoi)
