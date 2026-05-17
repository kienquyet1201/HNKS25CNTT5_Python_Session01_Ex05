name_patient = input('Mời bạn nhập họ và tên bệnh nhân: ');
medical = int(input('Mời bạn nhập mã bệnh nhân: '));
clinic = input('Mời bạn nhập Khoa/Phòng khám: ');
weight = float(input("Nhập cân nặng bệnh nhân: "));
temp = float(input('Mời bạn nhập nhiệt độ cơ thể: '));
heart_rate = int(input('Mời bạn nhập nhịp tim: '));


medical_code = "BN" + str(medical);
print("---KẾT QUẢ CHUẨN ĐOÁN DỮ LIỆU---");
print(f"Bệnh Nhân: {name_patient} - Mã BN: {medical_code} - Chuyển tới: {clinic}");
print(f"Nhiệt độ cơ thể: {temp} độ C");
print(f"Nhịp tim: {heart_rate} nhịp/phút");

print("CẢNH BẢO Kiểu dữ liệu cân nặng đang lưu là: ", type(weight));
print("CẢNH BẢO Kiểu dữ liệu mã bệnh nhân đang lưu là: ", type(medical));
print("CẢNH BẢO Kiểu dữ liệu Khoa/Phòng khám đang lưu là: ", type(clinic));
print("CẢNH BẢO Kiểu dữ liệu nhiệt độ cơ thể đang lưu là: ", type(temp));
print("CẢNH BẢO Kiểu dữ liệu nhịp tim đang lưu là: ", type(heart_rate));