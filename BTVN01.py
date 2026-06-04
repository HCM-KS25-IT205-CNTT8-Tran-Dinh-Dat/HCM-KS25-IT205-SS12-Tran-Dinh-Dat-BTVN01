cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("\n===== SHOPEE CART MANAGEMENT =====")
    print("1. Xem giỏ hàng")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except:
        print("Lựa chọn không hợp lệ!")
        continue

    # CHỨC NĂNG 1
    if choice == 1:
        print("\n--------------------- CHI TIẾT GIỎ HÀNG ---------------------")

        print(
            f"{'STT':<5}"
            f"{'MÃ':<10}"
            f"{'TÊN SẢN PHẨM':<25}"
            f"{'SL':<8}"
            f"{'ĐƠN GIÁ':<15}"
            f"{'THÀNH TIỀN':<15}"
        )

        total_quantity = 0
        total_money = 0

        for index, item in enumerate(cart_items, start=1):
            amount = item["number"] * item["price"]

            print(
                f"{index:<5}"
                f"{item['id']:<10}"
                f"{item['name']:<25}"
                f"{item['number']:<8}"
                f"{item['price']:<15,}"
                f"{amount:<15,}"
            )

            total_quantity += item["number"]
            total_money += amount

        print("-" * 80)
        print("Tổng số lượng:", total_quantity)
        print("Tổng tiền:", f"{total_money:,} VND")

    # CHỨC NĂNG 2
    elif choice == 2:
        product_id = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")

        try:
            number = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))
        except:
            print("Số lượng hoặc đơn giá không hợp lệ!")
            continue

        if number <= 0 or price < 0:
            print("Số lượng hoặc đơn giá không hợp lệ!")
            continue

        found = False

        for item in cart_items:
            if item["id"] == product_id:
                item["number"] += number
                found = True
                print("Đã tăng số lượng sản phẩm.")
                break

        if not found:
            cart_items.append({
                "id": product_id,
                "name": product_name,
                "number": number,
                "price": price
            })
            print("Đã thêm sản phẩm mới.")

    # CHỨC NĂNG 3
    elif choice == 3:
        product_id = input("Nhập mã sản phẩm: ")

        found = False

        for item in cart_items:
            if item["id"] == product_id:
                found = True

                try:
                    new_number = int(input("Nhập số lượng mới: "))
                except:
                    print("Số lượng không hợp lệ!")
                    break

                if new_number <= 0:
                    print("Số lượng phải lớn hơn 0!")
                    break

                item["number"] = new_number
                print("Cập nhật thành công.")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    # CHỨC NĂNG 4
    elif choice == 4:
        product_id = input("Nhập mã sản phẩm cần xóa: ")

        found = False

        for item in cart_items:
            if item["id"] == product_id:
                cart_items.remove(item)
                found = True
                print("Xóa sản phẩm thành công.")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    # CHỨC NĂNG 5
    elif choice == 5:
        print("Thoát chương trình...")
        break
    else:
        print("Vui lòng nhập từ 1 đến 5.")