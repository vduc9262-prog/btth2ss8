while True:
    print("\n--- MENU ---")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        shop = input("Nhập tên shop: ").strip()
        if shop == "":
            print("Tên shop không được bỏ trống")
            continue

        product = input("Nhập tên sản phẩm: ").strip().title()
        description = input("Nhập mô tả sản phẩm: ").strip()
        if description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        category = input("Nhập danh mục sản phẩm: ").strip().lower()
        keywords = input("Nhập danh sách từ khóa : ").split(",")

        new_keywords = []

        for k in keywords:
            k = k.strip()   # xóa khoảng trắng đầu cuối
            
            if k != "":      # nếu không rỗng thì thêm vào list
                new_keywords.append(k)

        keywords = new_keywords

        print("\n--- Báo cáo ---")
        print("Tên shop:", shop)
        print("Tên sản phẩm:", product)
        print("Mô tả:", description)
        print("Độ dài mô tả:", len(description))
        print("Danh mục:", category)
        print("Danh sách từ khóa:", keywords)
        print("Số lượng từ khóa:", len(keywords))
        print("Mô tả chữ thường:", description.lower())
        print("Mô tả chữ hoa:", description.upper())

    elif choice == "2":
        shop = input("Nhập tên shop: ")
        if shop.strip() == "":
            print("Tên shop không được bỏ trống")
            continue
        normalized = shop.strip().lower().replace(" ", "-")
        if not normalized.startswith("shop-"):

            # startswith dùng để 

            # Tác dụng: Kiểm tra xem chuỗi có bắt đầu bằng một chuỗi ký tự nào đó hay không.

            normalized = "shop-" + normalized
        print("Tên shop ban đầu:", shop)
        print("Tên shop chuẩn hóa:", normalized)

    elif choice == "3":
        code = input("Nhập mã giảm giá: ")
        if code == "":
            print("Mã giảm giá không được rỗng")
        elif " " in code:
            print("Mã giảm giá không được chứa khoảng trắng")
        elif len(code) < 6 or len(code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        elif not code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
        elif code != code.upper():
            print("Mã giảm giá phải viết hoa toàn bộ")
        elif not code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")
        else:
            print("Mã giảm giá hợp lệ")

    elif choice == "4":
        description = input("Nhập mô tả sản phẩm: ")
        find_kw = input("Từ khóa cần tìm: ")
        replace_kw = input("Từ khóa thay thế: ")

        count = description.count(find_kw)
        if count > 0:
            new_desc = description.replace(find_kw, replace_kw)
            print("Số lần xuất hiện của từ khóa:", count)
            print("Mô tả sau khi thay thế:", new_desc)
        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại.")



# isalnum() dùng để 

#  Kiểm tra xem chuỗi có phải toàn bộ là chữ cái và chữ số hay không.
