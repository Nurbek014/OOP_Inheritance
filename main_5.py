class Employee:
  def __init__(self, ismi, familiyasi, ish_sanasi, lavozimi, maoshi, bonusi=0):
    self.ismi = ismi
    self.familiyasi = familiyasi
    self.ish_sanasi = ish_sanasi
    self.lavozimi = lavozimi
    self.maoshi = maoshi
    self.bonusi = bonusi

  def set_bonus(self):
    if self.maoshi < 10_000_000:
        self.bonusi = int(self.maoshi * 0.25)

  def info(self):
    print(self.ismi, self.familiyasi, self.ish_sanasi, self.lavozimi, self.maoshi, self.bonusi)


hodim1 = Employee("Alibek", "Valiyev", "2023-01-01", "Dasturchi", 8_000_000)
hodim1.set_bonus()
hodim1.info()
