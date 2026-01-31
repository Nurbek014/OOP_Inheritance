class Phone:
  def __init__(self, brand, model, narx, yili):
    self.brand = brand
    self.model = model
    self.narx = narx
    self.yili = yili

  def update_price(self, yangi_narx):
    self.narx = yangi_narx


phone1 = Phone("Samsung", "Galaxy A32", 300, 2021)
phone1.update_price(280)

print(phone1.brand, phone1.model, phone1.narx, phone1.yili)
