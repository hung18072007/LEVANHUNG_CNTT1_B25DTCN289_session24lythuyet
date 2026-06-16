""" 
    STATIC_METHOD : Là những phương thức khi dùng không cần dùng dữ liệu của đối tượng
    @staticmethod
"""

class Product:
    def __init__(self,name,price,stock):
        self.name = name
        self.price = price
        self.stock = stock
    
    def display_info(self):
        print(f"Tên sản phẩm: {self.name}")
        print(f"Gía sản phẩm: {self.price}")
        print(f"Số lượng sản phẩm : {self.stock}")
        
    @staticmethod
    def say_hello():
        print("Chào bạn đến với cửa hàng")

new_product = Product("iphone15",18000000,5)
print("Thông tin điện thoại",new_product.__dict__)
new_product.say_hello()