"""
(1) Phân tích và thiết kế giải pháp

1. Phân tích Input/Output các hàm

- validate_gender(gender_input)
  + Input: String giới tính người dùng nhập.
  + Output: Boolean (True/False).
  + Chức năng: Chuẩn hóa bằng strip() và lower(), kiểm tra chỉ chấp nhận "nam" hoặc "nu".

- find_patient_index(patient_list, patient_id)
  + Input:
      * patient_list: List chứa toàn bộ bệnh nhân.
      * patient_id: String mã bệnh nhân cần tìm.
  + Output:
      * int: vị trí index nếu tìm thấy.
      * -1 nếu không tồn tại.
  + Chức năng: Tìm kiếm bệnh nhân theo mã sau khi chuẩn hóa bằng strip() và upper().

- display_patients(patient_list)
  + Input: Danh sách bệnh nhân.
  + Output: Không trả về giá trị (None).
  + Chức năng: Hiển thị toàn bộ bệnh nhân.

- add_patient(patient_list)
  + Input: Danh sách bệnh nhân.
  + Output: Không trả về giá trị (None).
  + Chức năng: Nhập mới, kiểm tra dữ liệu, chuẩn hóa chuỗi và thêm bệnh nhân.

- update_diagnosis(patient_list)
  + Input: Danh sách bệnh nhân.
  + Output: Không trả về giá trị (None).
  + Chức năng: Tìm bệnh nhân theo mã và cập nhật chẩn đoán.

- search_by_disease(patient_list)
  + Input: Danh sách bệnh nhân.
  + Output: Không trả về giá trị (None).
  + Chức năng: Tìm kiếm theo từ khóa tên bệnh và thống kê số lượng.

2. Đề xuất giải pháp

- String được dùng để lưu mã bệnh nhân, tên bệnh nhân, giới tính và chẩn đoán.
- Các phương thức xử lý chuỗi:
    + strip() loại bỏ khoảng trắng dư thừa.
    + upper() chuẩn hóa mã bệnh nhân.
    + title() chuẩn hóa tên bệnh nhân.
    + capitalize() chuẩn hóa tên bệnh.
    + lower() hỗ trợ so sánh không phân biệt hoa thường.

- patient_list là một List chứa nhiều List con.
- Khi truyền patient_list vào hàm, Python truyền tham chiếu đến đối tượng List.
- Vì List là mutable nên các thao tác append() hoặc cập nhật phần tử bên trong hàm sẽ làm thay đổi dữ liệu gốc.
- Điều này giúp các chức năng thêm mới và cập nhật dữ liệu hoạt động trực tiếp trên danh sách bệnh nhân mà không cần return lại danh sách.
"""

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def validate_gender(gender_input):
    """Kiểm tra giới tính hợp lệ."""
    gender = gender_input.strip().lower()
    return gender in ["nam", "nu"]


def find_patient_index(patient_list, patient_id):
    """Tìm vị trí bệnh nhân theo mã."""
    patient_id = patient_id.strip().upper()

    for index, patient in enumerate(patient_list):
        if patient[0] == patient_id:
            return index

    return -1


def display_patients(patient_list):
    """Hiển thị danh sách bệnh nhân."""
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    for index, patient in enumerate(patient_list, start=1):
        print(
            f"{index}. Mã: {patient[0]} | "
            f"Tên: {patient[1]} | "
            f"Giới tính: {patient[2]} | "
            f"Bệnh: {patient[3]}"
        )


def add_patient(patient_list):
    """Tiếp nhận bệnh nhân mới."""
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ").strip().title()

    if len(patient_name) == 0:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender_input = input("Nhập giới tính Nam/Nu: ")

        if validate_gender(gender_input):
            gender = gender_input.strip().capitalize()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    patient = [
        patient_id,
        patient_name,
        gender,
        diagnosis
    ]

    patient_list.append(patient)

    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    """Cập nhật chẩn đoán bệnh."""
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    patient_index = find_patient_index(patient_list, patient_id)

    if patient_index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    patient = patient_list[patient_index]

    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    new_diagnosis = input(
        "Nhập chẩn đoán mới: "
    ).strip().capitalize()

    if len(new_diagnosis) == 0:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[patient_index][3] = new_diagnosis

    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    """Tìm kiếm bệnh nhân theo tên bệnh."""
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip()

    if len(keyword) == 0:
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("Kết quả tìm kiếm:")

    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            count += 1

            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print()
    print(
        f"Có tổng cộng {count} bệnh nhân mắc bệnh "
        f"liên quan đến '{keyword}'."
    )


while True:
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
""")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    match choice:
        case "1":
            display_patients(patients)

        case "2":
            add_patient(patients)

        case "3":
            update_diagnosis(patients)

        case "4":
            search_by_disease(patients)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!"
            )