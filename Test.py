class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        self.total_revenue = max(0, revenue)
        
    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"  
            
class ProductManager:
    def __init__(self):
        self.products = []
        
    def _find_product(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product  
        return None
    
    def _print_table_header(self):
        print("-" * 105)
        print(f"{'Mã SP':<10} {'Tên sản phẩm':<25} {'Giá bán':>15} {'SL bán':>8} {'Giảm giá':>15} {'Doanh thu':>15} {'Loại':>12}")
        print("-" * 105)

    def _print_product_row(self, p):
        print(f"{p.id:<10} {p.name:<25} {p.price:>15,.0f} {p.quantity_sold:>8} {p.discount:>15,.0f} {p.total_revenue:>15,.0f} {p.revenue_type:>12}")

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        self._print_table_header()
        for p in self.products:
            self._print_product_row(p)
        print("-" * 105)
    
    def add_product(self):
        print("\n--- THÊM SẢN PHẨM MỚI ---")
         
        while True:
            product_id = input("Mời nhập mã sản phẩm: ").strip()
            if not product_id:
                print("Mã sản phẩm không được để trống")
            elif self._find_product(product_id):
                print("Mã sản phẩm đã tồn tại")
            else:
                break
        
        while True:
            product_name = input("Mời nhập tên sản phẩm: ").strip()
            if not product_name:
                print("Tên sản phẩm không được để trống!")
            else:
                break
        
        product_price = input_float("Nhập giá bán: ", min_value=0)
        quantity_sold = input_int("Nhập số lượng đã bán: ", min_value=0, max_value= 10000)
        discount = input_float("Nhập giảm giá: ", min_value=0)
        
        product = Product(product_id, product_name, product_price, quantity_sold, discount)
        self.products.append(product)
        print("Thêm sản phẩm thành công!")
        
    def update_product(self):
        print("\n--- CẬP NHẬT SẢN PHẨM ---")
        
        product_id = input("Nhập mã sản phẩm: ").strip()
        product = self._find_product(product_id)
        
        if not product:
            print("Không tìm thấy mã sản phẩm cần cập nhật")
            return
        
        print(f"Đang cập nhật: {product.name}")
        product.price = input_float("Mời nhập giá mới: ", min_value= 0)
        product.quantity_sold = input_int("Mời nhập số lượng đã bán mới: ", min_value=0, max_value= 10000)
        product.discount = input_float("Mời nhập giảm giá mới: ", min_value=0)
        
        product.calculate_revenue()
        product.classify_revenue()
        
        print("Cập nhật thành công!")
        
    def delete_product(self):
        print("\n--- XÓA SẢN PHẨM ---")
        
        product_id = input("Nhập mã sản phẩm: ").strip()
        product = self._find_product(product_id)
        
        if not product:
            print("Không tìm thấy mã sản phẩm cần xóa")
            return
        
        while True:
            confirm = input(f"Bạn có chắc muốn xóa sản phẩm '{product.name}' không? (Y/N): ").strip()
            if confirm in ("Y", "y"):
                self.products.remove(product)
                print("Xóa sản phẩm thành công!")
                break
            elif confirm in ("N", "n"):
                print("Đã hủy thao tác xóa!")
                break
            else:
                print("Lựa chọn không hợp lệ! Vui lòng nhập Y hoặc N.")
        
    def search_product(self):
        print("\n--- TÌM KIẾM SẢN PHẨM ---")
        
        if not self.products:
            print("Danh sách hiện đang trống!")
            return
        
        keyword = input("Mời nhập tên sản phẩm cần tìm kiếm: ").strip().lower()
        
        results = [p for p in self.products if keyword in p.name.lower()]
        
        if not results:
            print("Không tìm thấy sản phẩm phù hợp!")
            return
        
        print(f"\nTìm thấy {len(results)} sản phẩm")
        self._print_table_header()
        for p in results:
            self._print_product_row(p)
        print("-" * 105)
    
    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return

        low = 0
        medium = 0
        good = 0
        high = 0

        for p in self.products:
            if p.revenue_type == "Thấp":
                low += 1
            elif p.revenue_type == "Trung bình":
                medium += 1
            elif p.revenue_type == "Khá":
                good += 1
            else:
                high += 1

        print(f"Thấp: {low}")
        print(f"Trung bình: {medium}")
        print(f"Khá: {good}")
        print(f"Cao: {high}")
            
def input_float(prompt, min_value=None):
    while True:
        try:
            value = float(input(prompt))
            if min_value is not None and value < min_value:
                print(f"Giá trị phải >= {min_value}!")
            else:
                return value
        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập số.")


def input_int(prompt, min_value=None, max_value=None):
    while True:
        try:
            value = int(input(prompt))
            if min_value is not None and value < min_value:
                print(f"Giá trị phải >= {min_value}!")
            elif max_value is not None and value > max_value:
                print(f"Giá trị phải <= {max_value}!")
            else:
                return value
        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập số nguyên.")
            
def display_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thống kê doanh thu")
    print("7. Thoát")
    print("=====================================")


def main():
    manager = ProductManager()

    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            manager.show_all()
        elif choice == "2":
            manager.add_product()
        elif choice == "3":
            manager.update_product()
        elif choice == "4":
            manager.delete_product()
        elif choice == "5":
            manager.search_product()
        elif choice == "6":
            manager.statistics()
        elif choice == "7":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 7.")


if __name__ == "__main__":
    main()