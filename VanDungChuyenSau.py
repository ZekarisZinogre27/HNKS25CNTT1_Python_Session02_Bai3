print("--- HỆ THỐNG TIẾP ĐÓN VÀ PHÂN LUỒNG BỆNH NHÂN (CLI) ---")

# Nhận dữ liệu đầu vào từ Lễ tân
name_input = input("Nhập họ và tên bệnh nhân: ")
age_input = int(input("Nhập tuổi bệnh nhân: "))

# Kiểm tra lỗi
if name_input == "" or age_input < 0 or age_input > 150:
    print("Lỗi: Tên không hợp lệ hoặc tuổi nằm ngoài phạm vi con người (0-150)!")
    print("Chương trình kết thúc.")

# Nếu dữ liệu hoàn toàn hợp lệ thì tiến hành phân luồng và in phiếu
else:
    if age_input < 6:
        triage_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif age_input >= 80:
        triage_result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        triage_result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
    print("--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
    print("Họ và tên: ", name_input)
    print("Tuổi: ", age_input)
    print("Kết quả:  ", triage_result)