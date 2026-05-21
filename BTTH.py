total_employee = int(input(f"Nhập vào số lượng nhân viên:"))
for _ in range(total_employee):
    while True:
        name = input(f"Nhập tên nhân viên:")
        if name.strip() != "":
            break
        print(f"Tên nhân viên không được để trống. Vui lòng nhập lại.")
    while True:
        day_work = int(input(f"Nhập số ngày làm việc của nhân viên {name}:"))
        if day_work < 0 or day_work > 22:
            print(f"Số ngày làm việc của nhân viên {name} không hợp lệ. Vui lòng nhập lại.")
        else:
            break
    if day_work >=18:
        status = "Làm việc chăm chỉ"
    elif day_work > 10:
        status = "Làm việc bình thường"
    else:
        status = "Làm việc ít"
    if day_work == 0:
        status = "Nhân viên nghỉ toàn bộ tháng"
    print(f"{name}:", end="")
    for i in range(day_work):
        print("*")
    print(status)
    print()
