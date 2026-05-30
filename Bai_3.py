product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15,
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10,
    },
]

while True:
    choice = int(input("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
                       
Mời nhập lựa chọn: 
"""))

    match choice:
        case 1:
            if product_list == []:
                print("\nDanh sách hiện tại đang trống")
            else:
                print("\nDanh sách sản phẩm hiện tại\n")
                for i, product in enumerate(product_list, start=1):
                    print(
                        f"{i}. Mã SP: {product["product_id"]} | Tên: {product["product_name"]} | Giá: {product["price"]} | Số lượng: {product["quantity"]}"
                    )

        case 2:
            while True:
                product_id = input("\nNhập mã sản phẩm: ")
                if product_id.strip() == "":
                    print("\nKhông để trống mã sản phẩm")
                    continue
                is_duplicate = False
                for product in product_list:
                    if product_id == product["product_id"]:
                        is_duplicate = True
                        break
                if is_duplicate:
                    print("\nMã sản phẩm bị trùng")
                    continue
                break

            while True:
                product_name = input("\nNhập tên sản phẩm: ")
                if product_name.strip() == "":
                    print("\nKhông để trống tên sản phẩm")
                    continue
                is_duplicate = False
                for product in product_list:
                    if product_name == product["product_name"]:
                        is_duplicate = True
                        break
                if is_duplicate:
                    print("\nTên sản phẩm bị trùng")
                    continue
                break

            while True:
                price = int(input("\nNhập giá sản phẩm: "))
                if price < 0:
                    print("\nGiá sản phẩm không hợp lệ")
                    continue
                break

            while True:
                quantity = int(input("\nNhập số lượng sản phẩm: "))
                if quantity < 0:
                    print("\nSố lượng sản phẩm không hợp lệ")
                    continue
                break

            product_list.append(
                {
                    "product_id": product_id.upper(),
                    "product_name": product_name.capitalize(),
                    "price": price,
                    "quantity": quantity,
                }
            )
            print("\nThêm sản phẩm thành công")

        case 3:
            while True:
                product_id = input("\nNhập mã sản phẩm cần cập nhật: ")
                if product_id.strip() == "":
                    print("\nKhông để trống mã sản phẩm")
                    continue
                is_duplicate = False
                for product in product_list:
                    if product_id.upper() == product["product_id"]:
                        is_duplicate = True
                        break
                if not is_duplicate:
                    print("\nKhông tìm thấy sản phẩm cần cập nhật")
                    continue
                break

            while True:
                product_name = input("\nNhập tên sản phẩm cần cập nhật: ")
                if product_name.strip() == "":
                    print("\nKhông để trống tên sản phẩm")
                else:
                    break

            while True:
                price = int(input("\nNhập giá sản phẩm cần cập nhật: "))
                if price < 0:
                    print("\nGiá sản phẩm không hợp lệ")
                    continue
                break

            while True:
                quantity = int(input("\nNhập số lượng sản phẩm cần cập nhật: "))
                if quantity < 0:
                    print("\nSố lượng sản phẩm không hợp lệ")
                    continue
                break

            for product in product_list:
                if product_id.upper() == product["product_id"]:
                    product.update(
                        {
                            "product_name": product_name.capitalize(),
                            "price": price,
                            "quantity": quantity,
                        }
                    )

                    print("\nCập nhật sản phẩm thành công")

        case 4:
            while True:
                product_id = input("\nNhập mã sản phẩm cần xóa: ")
                if product_id.strip() == "":
                    print("\nKhông để trống mã sản phẩm")
                    continue
                is_duplicate = False
                for product in product_list:
                    if product_id.upper() == product["product_id"]:
                        product_list.remove(product)
                        is_duplicate = True
                        print("\nXóa sản phẩm thành công")
                        break
                if not is_duplicate:
                    print("\nKhông tìm thấy sản phẩm cần xóa")
                    continue
                break
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
