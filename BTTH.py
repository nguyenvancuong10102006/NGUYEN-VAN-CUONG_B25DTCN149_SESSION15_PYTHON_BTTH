# Biến toàn cục
inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    """
    Hàm nhập thêm hàng vào kho.
    Tham số:
        amount (int): số lượng sản phẩm muốn nhập.
    """
    global inventory_stock
    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    """
    Kiểm tra tồn kho trước khi bán hàng.
    Trả về True nếu đủ hàng, False nếu không đủ.
    """
    global inventory_stock
    if quantity <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return False
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True

def calculate_final_price(quantity, price):
    """
    Hàm tính toán tổng tiền đơn hàng.
    Tham số:
        quantity (int): số lượng sản phẩm mua
        price (float): đơn giá mỗi sản phẩm
    Trả về:
        final_total (float): tổng tiền cuối cùng sau giảm giá và thuế
    """
    if price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return None

    subtotal = quantity * price
    discount = 0.0
    if subtotal >= 1000:
        discount = subtotal * 0.1
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"Tạm tính: ${subtotal:.1f}")
    if discount > 0:
        print(f"Giảm giá (10%): ${discount:.1f}")
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")

    return final_total

def print_report():
    """
    Hàm in báo cáo tổng quan tình hình kinh doanh.
    Hiển thị tồn kho và tổng doanh thu hiện tại.
    """
    global inventory_stock, total_revenue
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

def main():
    global inventory_stock, total_revenue
    while True:
        print("========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("--- NHẬP HÀNG ---")
            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                add_stock(amount)
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")

        elif choice == "2":
            print("--- BÁN HÀNG ---")
            try:
                quantity = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))
                if process_sale(quantity):
                    final_total = calculate_final_price(quantity, price)
                    if final_total is not None:
                        inventory_stock -= quantity
                        total_revenue += final_total
                        print("Đã bán thành công!")
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")

        elif choice == "3":
            print_report()

        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống. Dữ liệu đã được lưu. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-4.")
if __name__ == "__main__":
    main()