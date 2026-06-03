ds_nhac = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC =====")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát hiện tại")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")

    try:
        lua_chon = int(input("Vui lòng chọn chức năng (1-5): "))
    except:
        print("Lựa chọn không hợp lệ")
        continue

    match lua_chon:

        case 1:
            print("\n--- MENU THÊM BÀI HÁT ---")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí bất kỳ")

            try:
                cach_them = int(input("Chọn cách thêm (1-2): "))
            except:
                print("Lựa chọn không hợp lệ")
                continue

            if cach_them != 1 and cach_them != 2:
                print("Lựa chọn không hợp lệ")
                continue

            ten_bai = input("Nhập tên bài hát: ").strip()

            if ten_bai == "":
                print("Tên bài hát không được để trống")
                continue

            if cach_them == 1:
                ds_nhac.append(ten_bai)
                print("Đã thêm bài hát thành công")

            elif cach_them == 2:
                try:
                    vi_tri = int(input(f"Nhập vị trí từ 0 đến {len(ds_nhac)}: "))
                except:
                    print("Vị trí không hợp lệ")
                    continue

                if vi_tri < 0 or vi_tri > len(ds_nhac):
                    print("Vị trí không hợp lệ")
                else:
                    ds_nhac.insert(vi_tri, ten_bai)
                    print("Đã chèn bài hát thành công")

        case 2:
            if len(ds_nhac) == 0:
                print("Danh sách phát đang trống")
                continue

            print("\n=== DANH SÁCH PHÁT ===")

            for i in range(len(ds_nhac)):
                print(f"{i + 1}. {ds_nhac[i]}")

        case 3:
            if len(ds_nhac) == 0:
                print("Danh sách phát đang trống")
                continue

            print("\n--- MENU XÓA BÀI HÁT ---")
            print("1. Xóa theo tên")
            print("2. Xóa theo vị trí")

            try:
                cach_xoa = int(input("Chọn cách xóa (1-2): "))
            except:
                print("Lựa chọn không hợp lệ")
                continue

            match cach_xoa:

                case 1:
                    ten_xoa = input("Nhập tên bài hát cần xóa: ").strip()

                    bai_can_xoa = None

                    for bai in ds_nhac:
                        if bai.lower() == ten_xoa.lower():
                            bai_can_xoa = bai
                            break

                    if bai_can_xoa:
                        ds_nhac.remove(bai_can_xoa)
                        print("Đã xóa bài hát")
                    else:
                        print("Không tìm thấy bài hát")

                case 2:
                    try:
                        stt = int(input("Nhập số thứ tự cần xóa: "))
                    except:
                        print("Dữ liệu không hợp lệ")
                        continue

                    if stt < 1 or stt > len(ds_nhac):
                        print("Vị trí không hợp lệ")
                    else:
                        bai_xoa = ds_nhac.pop(stt - 1)
                        print(f"Đã xóa {bai_xoa}")

                case _:
                    print("Lựa chọn không hợp lệ")

        case 4:
            if len(ds_nhac) == 0:
                print("Danh sách phát đang trống")
                continue

            print("\n--- MENU SẮP XẾP VÀ TRÍCH XUẤT ---")
            print("1. Sắp xếp A-Z")
            print("2. Nghe thử 3 bài đầu")

            try:
                tinh_nang = int(input("Chọn tính năng: "))
            except:
                print("Lựa chọn không hợp lệ")
                continue

            match tinh_nang:

                case 1:
                    ds_nhac.sort()
                    print("Đã sắp xếp danh sách")

                case 2:
                    print("\n3 bài hát đầu tiên:")

                    ds_nghe_thu = ds_nhac[:3]

                    for i in range(len(ds_nghe_thu)):
                        print(f"{i + 1}. {ds_nghe_thu[i]}")

                case _:
                    print("Lựa chọn không hợp lệ")

        case 5:
            break

        case _:
            print("Vui lòng nhập từ 1 đến 5")