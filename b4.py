print("=== SÀNG LỌC TIỀN PHẪU THUẬT ===")

age = int(input("Tuổi: "))
# input(): nhập dữ liệu từ bàn phím (luôn trả về dạng chuỗi)
# int(): ép kiểu từ chuỗi sang số nguyên
# LƯU Ý QUAN TRỌNG:
# Nếu người dùng nhập chữ (vd: "abc") thì chương trình sẽ bị lỗi ValueError và dừng ngay

bp = int(input("Huyết áp tâm thu: "))
# nhập huyết áp và ép sang số nguyên

sugar = int(input("Đường huyết: "))
# nhập đường huyết và ép sang số nguyên

# kiểm tra số âm
if age < 0 or bp < 0 or sugar < 0:
    # KIẾN THỨC QUAN TRỌNG:
    # or = chỉ cần 1 điều kiện đúng là cả biểu thức đúng
    # dùng để phát hiện dữ liệu không hợp lệ (y khoa không có giá trị âm)
    print("Dữ liệu nhập vào không hợp lệ")
    exit()
    # exit(): dừng chương trình ngay lập tức để tránh xử lý sai dữ liệu

# kiểm tra điều kiện y khoa
if age < 75:
    # KIẾN THỨC QUAN TRỌNG:
    # Đây là cấu trúc điều kiện phân nhánh (if-else)
    # dùng để mô phỏng quy trình ra quyết định trong thực tế (decision tree)

    if 90 <= bp <= 140:
        # KIẾN THỨC MỚI:
        # So sánh theo khoảng trong Python
        # 90 <= bp <= 140 tương đương:
        # bp >= 90 AND bp <= 140
        # cách viết ngắn gọn và rất hay dùng

        if sugar < 150:
            # KIẾN THỨC QUAN TRỌNG:
            # Nested if (if lồng nhau)
            # nghĩa là điều kiện sau chỉ được kiểm tra nếu điều kiện trước đúng
            # mô phỏng quy trình lọc nhiều bước trong y khoa

            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        else:
            # sugar >= 150
            print("TỪ CHỐI PHẪU THUẬT")
    else:
        # huyết áp không nằm trong khoảng an toàn
        print("TỪ CHỐI PHẪU THUẬT")
else:
    # age >= 75
    # KIẾN THỨC QUAN TRỌNG:
    # đây là điều kiện loại trực tiếp (hard rule)
    # nếu tuổi quá cao thì không cần kiểm tra các chỉ số khác
    print("TỪ CHỐI PHẪU THUẬT")