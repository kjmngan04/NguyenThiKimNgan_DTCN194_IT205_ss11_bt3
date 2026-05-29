product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    choice = input('''
        ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
        1. Hiển thị danh sách sản phẩm
        2. Thêm sản phẩm mới
        3. Cập nhật thông tin sản phẩm
        4. Xóa sản phẩm theo mã
        5. Thoát chương trình
        Lựa chọn của bạn :
        ''')

    match choice:
        case "1":
            if(product_list == []):
                print('Danh sách sản phẩm hiện đang trống.')
                continue
            for i, product in enumerate(product_list):
                print(f'{i + 1}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}')
                      
        case 2:
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip()
            price = input("Nhập giá sản phẩm: ")
            quantity = input("Nhập số lượng sản phẩm: ")

            # kiểm tra trùng mã
            existed = False
            for product in product_list:
                if product["product_id"] == product_id:
                    existed = True
                    break

            if existed:
                print("Mã sản phẩm bị trùng")
            else:
                if int(price) <= 0 or int(quantity) <= 0:
                    print("Giá/Số lượng không hợp lệ")
                else:
                    product_list.append({
                        "product_id": product_id,
                        "product_name": product_name,
                        "price": int(price),
                        "quantity": int(quantity)
                    })
                    print("Thêm sản phẩm thành công")
                    
        case 3:
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    new_name = input("Nhập tên sản phẩm mới: ").strip()
                    new_price = input("Nhập giá mới: ")
                    new_quantity = input("Nhập số lượng mới: ")

                    if int(new_price) <= 0 or int(new_quantity) <= 0:
                        print("Giá/Số lượng không hợp lệ")
                    else:
                        product["product_name"] = new_name
                        product["price"] = int(new_price)
                        product["quantity"] = int(new_quantity)
                        print("Cập nhật sản phẩm thành công")

                    break

            if not found:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")

        case 4:
            product_id = input("Nhập mã sản phẩm cần xoá: ").strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    product_list.remove(product)
                    found = True
                    print("Xoá sản phẩm thành công")
                    break

            if not found:
                print("Không tìm thấy mã sản phẩm cần xoá!")
            
        case "5":
            print('Thoát chương trình')
            break
        case _:
            print('Lựa chọn không hợp lệ')