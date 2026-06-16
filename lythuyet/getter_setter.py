class Bank:
    def __init__(self,owner,balance):
        self.__owner = owner
        self.__balance = balance
        
    def display_account(self):
        print(f"Chủ tài khoản {self.__owner}")
        print(f"Số dư tài khoản {self.__balance}")
    
    # Getter để lấy dữ liệu
    # Setter cập nhật dữ liệu
    # Phương thức nạp tiền
    def deposit(self,amount):
        if amount <= 0:
            print("Số tiền nạp phải lớn hơn 0")
            return
        self.__balance += amount
    def withdraw (self,amount):
        if amount > self.__balance:
            print("Số dư tài khoản không đủ")
            return
        self.__balance -= amount
    
    # Phương thức cập nhật thông tin tài khoản
    # @property
    # def update_account(self, new_name):
    #      self.__owner = new_name
    
    # Phương thức hiển thị số dư
    @property
    def display_balance(self):
        return self.__balance
        
    # Trong python cho phép truy cập phương thức như thuộc tính
account = Bank("Nguyễn Tấn Dũng",5000000)
account.update_account = "Lê Minh Thu"
print("Thông tin tài khoản :",account.__dict__)

print("Số dư tài khoản",account.display_balance)

        