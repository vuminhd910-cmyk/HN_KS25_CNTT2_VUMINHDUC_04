list_product = [
     {"id":"HD001", "name":"Bàn phím cơ Corsair", "price":1800000, "quantity":2, "voucher":200000, "total":3740000, "type":"Lớn"}   
]

def caculate_product(price, quantity, voucher):
    total =((price * quantity) - voucher) * 1.1  
    return total 

def type_product(total):
     if total < 1000000: 
          return "Nhỏ"
     if total >= 1000000 and total < 5000000:
          return "Vừa"
     if total >= 5000000 and total < 15000000:
          return "Lớn"
     if total >= 15000000 : 
          return "Cao cấp"
     
def display_product(list):
     if len(list) == "":
          print("Danh sách rỗng")
          return
     for product in list: 
          print(f"{product["id"]:<10} | {product["name"]:<10} | {product["price"]:<10} | {product["quantity"]:<10} | {product["voucher"]:<10} | {product["total"]:<10} | {product["type"]:<10}")
          print("-----------------------------------------------------------------------------------------------------")

def add_product(list):
    new_id = input("nhập mã sản phẩm mới: ").strip().upper()
    if new_id == "":
         print("Mã sản phẩm không được để trống")
         return
    found_id = False
    for product in list:
         if product["id"] == new_id:
              found_id = True
              print("Mã sản phẩm đã tồn tại")
              return 
    new_name = input("Nhập tên sản phẩm mới: ").strip()
    if new_name == "":
         print("Mã sản phẩm không được để trống")
         return 
    new_price = input("Nhập giá của sản phẩm mới: ").strip()
    new_price = int(new_price)  
    if new_price < 0: 
         print("Giá sản phẩm phải lớn hơn hoặc bằng 0")
         return 
    new_quantity = input("Nhập vào số lượng mới của sản phẩm: ").strip()
    new_quantity = int(new_quantity) 
    if new_quantity <= 0 : 
         print("Số lượng sản phẩm phải lớn hơn 0")
         return 
    vat_product = new_price * new_quantity
    new_voucher = input("Nhập số tiền giảm giá của sản phẩm: ").strip()
    new_voucher = int(new_voucher) 
    if new_voucher > vat_product:
         print("Lỗi: số tiền giảm giá không được vượt qua giá trị trước thuế của sản phẩm")

    total_product = caculate_product(new_price, new_quantity, new_voucher) 
    type_new_product = type_product(total_product)

    new_product = {
         "id": new_id,
         "name":  new_name,
         "price": new_name,
         "quantity": new_quantity,
         "voucher": new_voucher,
         "total": total_product,
         "type": type_new_product
    }
    
    list.append(new_product)
    print("Thêm sản phẩm thành công") 

def update_product(list): 
    new_id = input("nhập mã sản phẩm muốn cập nhật: ").strip().upper()
    if new_id == "":
         print("Mã sản phẩm không được để trống")
         return
    found_id = None 
    for product in list:
         if product["id"] == new_id:
              found_id = product
              break 
    if found_id is None: 
        print("Mã sản phẩm không tồn tại")
        return    
    new_name = input("Nhập tên sản phẩm mới: ").strip()
    if new_name == "":
         print("Mã sản phẩm không được để trống")
         return 
    new_price = input("Nhập giá của sản phẩm mới: ").strip()
    new_price = float(new_price) 
    if new_price < 0: 
         print("Giá sản phẩm phải lớn hơn hoặc bằng 0")
         return 
    new_quantity = input("Nhập vào số lượng mới của sản phẩm: ").strip()
    new_quantity = float(new_quantity) 
    if new_quantity <=0 : 
         print("Số lượng sản phẩm phải lớn hơn 0")
         return 
    vat_product = new_price * new_quantity
    new_voucher = input("Nhập số tiền giảm giá của sản phẩm: ").strip()
    new_voucher = float(new_voucher)
    if new_voucher > vat_product:
         print("Lỗi: số tiền giảm giá không được vượt qua giá trị trước thuế của sản phẩm")
         return 
    total_product = caculate_product(new_price, new_quantity, new_voucher) 
    type_new_product = type_product(total_product) 

    found_id["id"] = new_id
    found_id["name"] = new_name
    found_id["price"] = new_price 
    found_id["quantity"] = new_quantity
    found_id["voucher"] = new_voucher
    found_id["total"] = total_product
    found_id["type"] = type_new_product

    print("Cập nhật thành công")

def delete_product(list): 
    new_id = input("nhập mã sản phẩm muốn hủy: ").strip().upper()
    if new_id == "":
         print("Mã sản phẩm không được để trống")
         return
    found_id = None 
    for product in list:
         if product["id"] == new_id:
              found_id = product
              break 
    if found_id is None: 
        print("Mã sản phẩm không tồn tại")
        return  
    confirm_delete = input("Bạn có muốn hủy sản phẩm này không(y/n): ").strip()
    if confirm_delete == "y": 
       list.remove(found_id)
       print("Xóa sản phẩm thành công") 
    elif confirm_delete == "n":
       print("Hủy bỏ thao tác")


# Đây là chức năng 7 của bài vì chạy tự động nên không để logic trong menu 
def count_type(list):
    premium = 0
    large = 0
    medium = 0
    small = 0

    for product in list: 
        if product["type"] == "Cao cấp":
             premium +=1
        if product["type"] == "Lớn":
             large +=1
        if product["type"] == "Vừa":
             medium +=1
        if product["type"] == "Nhỏ":
             small +=1
    print("Cao cấp", premium)
    print("Lớn", large)
    print("Vừa", medium)
    print("nhỏ", small)          

def main():
    while True: 
        print("""
        1. Hiển thị danh sách hóa đơn
        2. Lập hóa đơn mới tại quầy 
        3. Cập nhật thông tin hóa đơn
        4. Hủy hóa đơn lỗi 
        5. Tìm kiếm hóa đơn 
        6. Thống kê phân loại doanh thu 
        7. phân loại hóa đơn tự động 
        8. thoát chương trình
            
    """)
        
        choice_input = input("Nhập lựa chọn của ban (từ 1 - 5): ").strip() 
        if not choice_input.isdigit():
            print("Lựa chọn không hợp lệ")
            break 
        choice = int(choice_input) 

        match choice: 
            case 8:
                print("Thoát chương trình ( hẹn gặp lại)")
                break  
            case 1: 
                print("---Hiển Thị Danh Sách---")
                display_product(list_product)
            case 2: 
               print("---Thêm Hóa Đơn---")  
               add_product(list_product)  
            case 3: 
               print("---Cập nhật hóa đơn--- ")
               update_product(list_product) 
            case 4: 
                  print("---Hủy hóa đơn---")
                  delete_product(list_product)
                   
            case 5: 
                  print("tìm kiếm hóa đơn") 
                   
            case 6:
                  print("---Thống Kê Phân Loại---")
                  count_type(list_product)  
            case _:
                  print("lựa chọn không hợp lệ vui lòng nhập lại") 
if __name__ == "__main__":
         main()   