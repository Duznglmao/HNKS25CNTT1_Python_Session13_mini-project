"""
Input: Lựa chọn menu, thông tin xe nhập
Output: Bảng danh sách xe, thông tin xe tìm thấy, phí gửi xe hoặc các thông báo lỗi

Giải pháp:
Sử dụng vòng lặp while với match-case để điều hướng menu 
Kiểm tra tính hợp lệ của chuỗi số bằng isdigit() 
Dùng try...except ValueError xử lý nhập sai kiểu dữ liệu (chữ nhập vào số) 
Dùng biến cờ để kiểm tra trạng thái tồn tại của biển số xe 

Luồng chương trình:
Bước 1: Hiển thị menu, nhận lựa chọn từ người dùng và validate đầu vào 
Bước 2: 
Case 1: Nhập biển số, loại xe (1 hoặc 2), tự động cấp ID tăng dần và ghi nhận giờ vào
Case 2: Duyệt danh sách, hiển thị thông tin dạng bảng. Nếu trống in thông báo lỗi
Case 3: Nhập biển số, nếu tìm thấy in ra dictionary của xe. Không thấy báo lỗi ERR-04 
Case 4: Nhập biển số và giờ ra, kiểm tra logic giờ, tính phí, in thành công và xóa bằng pop()
Case 5: Thoát chương trình bằng lệnh break 
"""

LINE = "=" * 45
THIN_LINE = "-" * 75

parking_list = []
next_id = 1

while True:
    print(f"""
QUẢN LÝ BÃI XE SMART PARKING
1. Check-in (Đăng ký xe vào)
2. Báo cáo tôn kho (Hiển thị danh sách)
3. Tìm kiếm xe (Theo biển sô)
4. Check-out (Xử lý xe ra & Tính phí)
5. Thoát chương trình
""")
    
    user_choice_input = input("Nhập lựa chọn của bạn (1-5): ").strip()
    if not user_choice_input.isdigit():
        print("Lựa chọn của bạn không hợp lệ!")
        continue

    user_choice = int(user_choice_input)
    
    if user_choice not in [1, 2, 3, 4, 5]:
        print("Lựa chọn không hợp lệ!")
        continue
        
    match user_choice:
        case 1:
            try:
                plate = input("Nhập biển số xe: ").strip().upper()
                if not plate:
                    raise ValueError("Biển số không được để trống!")
                    
                is_duplicate = False
                for car in parking_list:
                    if car["plate"] == plate:
                        is_duplicate = True
                        break
                if is_duplicate:
                    raise ValueError("Biển số xe này đã tồn tại trong bãi!")

                while True:
                    type_input = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
                    if type_input in ["1", "2"]:
                        car_type = int(type_input)
                        break
                    print("Loại xe phải là 1 (Xe máy) hoặc 2 (Ô tô).")

                entry_time_input = input("Nhập giờ vào: ").strip()
                if not entry_time_input.isdigit():
                    raise ValueError("Giờ vào phải là số nguyên!")
                entry_time = int(entry_time_input)
                if entry_time < 0 or entry_time > 24:
                    raise ValueError("Giờ vào không hợp lệ (0-24)!")

                new_car = {
                    "id": next_id,
                    "plate": plate,
                    "type": car_type,
                    "entry_time": entry_time
                }
                parking_list.append(new_car)
                print(f"[Thành công]: Đã thêm xe ID {next_id} thành công!")
                next_id += 1

            except ValueError as e:
                print(f"[Lỗi]: {e}")

        case 2:
            if not parking_list:
                print("[Thông báo: Bãi xe hiện đang trông!]")
                continue

            print(f"{'ID':<5} | {'Biển số xe':<12} | {'Loại xe':<10} | {'Giờ vào':<8}")
            print(THIN_LINE)
            for car in parking_list:
                type_str = "Xe máy" if car["type"] == 1 else "Ô tô"
                print(f"{car['id']:<5} | {car['plate']:<12} | {type_str:<10} | {car['entry_time']:<8}")

        case 3:
            plate = input("Nhập biển số xe cần tìm: ").strip().upper()
            if not plate:
                print("[Lỗi]: Biển số không được để trống!")
                continue

            found_car = None
            for car in parking_list:
                if car["plate"] == plate:
                    found_car = car
                    break

            if found_car:
                print(f"Thông tin chi tiết: {found_car}")
            else:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống! (ERR-04)")

        case 4:
            try:
                plate = input("Nhập biển số xe cần ra: ").strip().upper()
                if not plate:
                    raise ValueError("Biển số không được để trống!")

                target_index = -1
                for index, car in enumerate(parking_list):
                    if car["plate"] == plate:
                        target_index = index
                        break

                if target_index == -1:
                    raise ValueError(f"Không tìm thấy biển số {plate} trong hệ thống!")

                car = parking_list[target_index]

                while True:
                    checkout_time_input = input("Nhập giờ ra: ").strip()
                    if not checkout_time_input.isdigit():
                        print("[Lỗi]: Giờ ra phải là số nguyên!")
                        continue
                    checkout_time = int(checkout_time_input)
                    if checkout_time < car["entry_time"]:
                        print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                        continue
                    break

                duration = checkout_time - car["entry_time"]
                fee = duration * 5000 if car["type"] == 1 else duration * 15000

                print(f"Tổng phí phải trả: {fee} VNĐ")
                print(f"[Thành công]: Đã xóa xe ID {car['id']} thành công!")
                parking_list.pop(target_index)

            except ValueError as e:
                print(f"[Lỗi]: {e}")

        case 5:
            print("Cảm ơn đã sử dụng chương trình!")
            break