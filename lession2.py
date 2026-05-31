# Dictionary employee gồm những key nào?
# employee_id,full_name,department,status
# Vì sao dòng sau gây lỗi?
# employee_id = employee[0] vì dictionary lưu dữ liệu theo key - value
# Dictionary có truy cập phần tử bằng index giống list không? không
# Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào? employee_id = employee["employee_id"] 
# Key đúng để lấy họ tên nhân viên là gì? full_name = employee["full_name"]
# Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
# employee["employee_status"] = "official" vì lệnh này không cập nhật key "status"
# Muốn cập nhật trạng thái nhân viên, cần dùng key nào? employee["status"] = "official"
# Vì sao dòng sau gây lỗi?
# employee.append("base_salary", 15000000) vì không có append()
# Dictionary có phương thức append() không? Không
# Muốn thêm lương cơ bản base_salary = 15000000, cần viết lệnh như thế nào?
# employee["base_salary"] = 15000000

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa thông tin phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)