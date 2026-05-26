new_employee_count = 0

while new_employee_count <= 0:
    new_employee_count = int(input("hãy nhập số lượng nhân sự mới tháng này: "))

    if new_employee_count <= 0:
        print("ERROR! phải lớn hơn 0")
        print("vui lòng nhập lại")

print("\n ghi nhận thành công.")
print("số lượng nhân sự mới:", new_employee_count)

# Giải pháp 1 — Dùng while True(chọn)
# Dễ đọc
# Gần với tư duy tự nhiên:
# "Chừng nào số còn <= 0 thì tiếp tục nhập"
# Phù hợp cho người mới học Python
# Logic rõ ràng, dễ debug
# Giải pháp 2 — Dùng điều kiện trực tiếp
