while True:
    so_luong = int(input("Nhập số lượng nhân viên: "))

    if so_luong <= 0:
        print("Số lượng nhân viên phải lớn hơn 0!")
        continue

    for i in range(1, so_luong + 1):
        print(f"\nNhân viên thứ {i}")

        ten_nhan_vien = input("Tên nhân viên: ")
        so_ngay_di_lam = int(input("Số ngày đi làm: "))

        if so_ngay_di_lam < 0:
            print("Số ngày đi làm không được âm!")
            continue

        print("\nThông tin nhân viên:")
        print("Tên:", ten_nhan_vien)
        print("Số ngày đi làm:", so_ngay_di_lam)

        if so_ngay_di_lam < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")

    tiep_tuc = input("\nTiếp tục chương trình? (y/n): ").lower()

    if tiep_tuc != "y":
        print("Kết thúc chương trình!")
        break