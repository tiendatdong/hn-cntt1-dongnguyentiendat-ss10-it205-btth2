manage_music = ["Baby", "Beautiful in white"]
while True:
    print("========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    print("=================================================")
    try:
        choose = int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("Lỗi, lựa chọn không hợp lệ")
        continue
    if choose == 1:
        while True:
            print("------- THÊM BÀI HÁT --------")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể")
            try:
                chose = int(input("Nhập lựa chọn: "))
            except ValueError:
                print("Lựa chọn không hợp lệ")
                continue
            if chose == 1:
                while True:
                    new1_music =  input("Nhập tên bài hát muốn thêm vào cuối: ").strip()
                    if new1_music.isdigit():
                        print("Tên bài hát không phải số")
                    elif new1_music == "":
                        print("Tên bài hát không để trống")
                    else:
                        manage_music.append(new1_music)
                        print(f"Đã thêm bài hát {new1_music} vào cuối danh sách thành công")
                        print("manage_music", manage_music)
                        break
                break
            if chose == 2:
                while True:
                    new2_music = input("Nhập tên bài hát muốn thêm vào vị trị bất kì: ")
                    if new2_music.isdigit():
                        print("Tên bài hát không phải số")
                    elif new2_music == "":
                        print("Tên bài hát không để trống")
                    else:
                        while True:
                            index_music = int(input("Nhập vị trí muốn thêm vào danh sách: "))
                            if index_music < 0 or index_music > len(manage_music):
                                print("Vị trí đơn hàng cần thêm không hợp lệ")
                            elif index_music == "":
                                print("Vị trí không được để trống")
                            else:
                                manage_music.insert(index_music, new2_music)
                                break
                        break
                    print("Đã thêm thành công")
                    print("manage_music", manage_music)
    if choose == 2:
        print("------ DANH SÁCH PHÁT -------")
        for i, manage_music in enumerate(manage_music, start = 1):
            print(i, manage_music)
    if choose == 3:
        while True:
            print("------- Xóa bài hát -------")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")
            try:
                chon = int(input("Nhập lựa chọn: "))
            except ValueError:
                print("Lựa chọn không hợp lệ")
                continue
            if chon == 1:
                while True:
                    del_music = input("Nhập tên bài hát muốn xóa: ").strip()
                    if del_music not in manage_music:
                        print("Tên bài hát này không tồn tại trong danh sách")
                    elif del_music == "":
                        print("Tên bài hát không được để trống")
                    elif del_music.isdigit():
                        print("Tên bài không phải số")
                    else:
                        manage_music.remove(del_music)
                        break
                print("Đã xóa thành công")
                print("manage_music", manage_music)
                break
            if chon == 2:
                while True:
                    del_index = int(input("Nhập vị trí muốn xóa: "))
                    if del_index < 0 and del_index > len(manage_music):
                        print("Vị trị cần xóa không hợp lệ")
                    elif del_index == "":
                        print("Vị trí không được để trống")
                    else:
                        del manage_music[del_index]
                        break
                print("Đã xóa thành công")
                print("manage_music", manage_music)
            break
    if choose == 4:
        while True:
            print("------- Sắp xếp và trích xuất danh sách -------")
            print("1. Sắp xếp danh sách phát theo bảng chữ cái (A-Z)")
            print("2. Hiển thị 3 bài hát đầu tiên")
            try:
                luachon = int(input("Nhập lựa chọn: "))
            except ValueError:
                print("Lựa chọn không hợp lệ")
                continue
            if luachon == 1:
                sort_music = sorted(manage_music)
                print("Đã sắp xếp thành công")
                print("manage_music", sort_music)
            elif luachon == 2:
                if len(manage_music) >= 0 and len(manage_music) <= 2:
                    for i, manage_music in enumerate(manage_music, start = 1):
                        print(i, manage_music)
                else:
                    break
