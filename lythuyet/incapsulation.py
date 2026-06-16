""" 
    TÍNH ĐÓNG GÓI
        + GIÚP TRUY CẬP ĐÚNG VÀO DỮ LIỆU
        3 BỔ TỪ TRUY CẬP
            + public
            + protected : _
            + private   : __

        GETTER:Lấy dữ liệu
        SETTER:Cập nhật dữ liệu
"""

class Phone:
    def __init__(self,name,price):
        self.name = name
        self.__price = price
        
phone_1 = Phone("iphone15",18000000)
phone_1._Phone__price = -5
print(f"Thông tin chiếc điện thoại",phone_1.__dict__)