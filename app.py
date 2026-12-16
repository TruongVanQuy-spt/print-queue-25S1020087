GIA_TRANG = 1600
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True


def xem_hang_doi():
    tong_trang = 0
    for i, lenh in enumerate(hang_doi, start=1):
        print(f"{i}. {lenh['ma_sv']} - {lenh['so_trang']} trang")
        tong_trang += lenh["so_trang"]
    return tong_trang


def in_tiep():
    global giay_con
    if len(hang_doi) == 0 or giay_con < hang_doi[0]["so_trang"]:
        return -1
    lenh_dau = hang_doi.pop(0)
    giay_con -= lenh_dau["so_trang"]
    return lenh_dau["so_trang"] * GIA_TRANG


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
    print("Gửi SV01 (10 trang):", gui_lenh_in("25S1020087", 10))
    print("Gửi SV02 (15 trang):", gui_lenh_in("25S1020088", 15))
    print("Tổng trang chờ:", xem_hang_doi())
    print("In tiếp (tiền):", in_tiep(), "- Giấy còn:", giay_con)