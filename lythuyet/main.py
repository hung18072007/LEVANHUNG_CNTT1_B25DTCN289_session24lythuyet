""" 
    LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG ? OOP_ Object oriented programming
    Đối tượng sẽ gồm 2 thành phần chính
        + Dữ liệu : thuộc tính của đối tượng
        + Hành vi : phương thức của đối tượng
        
        Lập trình
        
        VD : Đối tượng chiếc xe
        + Dữ liệu : hãng xe, loại xe, tốc độ di truyền
        + Hành vi : di chuyển, khởi động, dừng lại
        
        
        CLASS: BẢN THIẾT KẾ , KHUNG ĐỂ KHỞI TẠO ĐỐI TƯỢNG
        INSTANCE : ĐỐI TƯỢNG ĐƯỢC TẠO RA TỪ BẢN THIẾT KẾ
        
        CÁC TÍNH CHẤT CỦA LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG
        1.TÍNH ĐÓNG GÓI(bao đóng)
            + ĐỂ VIỆC TRUY CẬP ĐÚNG VÀO CÁC THUỘC TÍNH
        2.TÍNH KẾ THỪA
            +LỚP CON KHI KẾ THỪA LỚP CHA THÌ SẼ CÓ CÁC THUỘC TÍNH VÀ PHƯƠNG THỨC CỦA LỚP CHA
        3.TÍNH ĐA HÌNH
            + CÙNG MỘT PHƯƠNG THỨC NHƯNG TRIỂN KHAI BÊN TRONG LÀ KHÁC NHAU
        4.TÍNH TRỪU TƯỢNG
            + QUAN TÂM ĐẾN CHỨC NĂNG THAY VÌ XEM BÊN TRONG CHỨC NĂNG CÓ GÌ
    Những bài trước đây các em dùng lập trình hướng thủ tục , hướng hàm
    
    
""" 
#  Ví dụ lập trình hướng hàm tạo các dữ liệu chiếc xe
def create_vehical( branh ,model, speed):
    return{
        "brand" : branh,
        "model" : model,
        "speed" : speed
    }
    
# Lập trình hướng hàm để tạo hành vi của chiếc xe
def run():
    print(f"Chiếc xe {create_vehical("toyotal","vios",120)["model"]} bắt đầu di chuyển")
    
run()

# Chuyển sang lập trình hướng đối tượng

class Vehical:
    # __init__(self) : bắt buộc phải ghi như thế hàm tạo constructor
    # Khi đởi
    def __init__(self,brand,model,speed):
        self.brand = brand
        self.model = model
        self.speed = speed
    # Khởi tạo các hành vi
    # Tạo phương thức khời động xe
    def start(self):
        print(f"Chiếc xe {self.model} đã khởi động thành công")
    # Tạo phương thức hiển thị thông tin chiếc xe
    def display_info(self):
        print(f"Hãng xe : {self.brand}")
        print(f"Loại xe : {self.model}")
        print(f"Tốc độ  : {self.speed}")
car = Vehical("toyota","vios",120)
print("Thông tin chiếc xe",car.__dict__)
#  Truy cập vào các phương thức của đối tượng
car.start()
car.display_info()