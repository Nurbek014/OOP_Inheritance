class Restoran:
  def __init__(self, ish_vaqti, menyu):
    self.ish_vaqti = ish_vaqti
    self.menyu = menyu

  def add_food(self, ovqat):
    self.menyu.append(ovqat)

  def get_work_time(self):
    return self.ish_vaqti


restoran = Restoran("09:00 - 23:00", ["Osh", "Lag'mon", "Shashlik"])

restoran.add_food("Somsa")

print(restoran.get_work_time(), restoran.menyu)
