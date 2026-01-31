class Avto:
  def __init__(self, nomi, rangi, narxi, probegi, tezligi):
    self.nomi = nomi
    self.rangi = rangi
    self.narxi = narxi
    self.probegi = probegi
    self.tezligi = tezligi

  def update_probeg(self, yangi_probeg):
    self.probegi = yangi_probeg

  def update_narx(self, yangi_narx):
    self.narxi = yangi_narx


ferari = Avto("Ferrari", "Qizil", 250000, 15000, 340)
porsh = Avto("Porsche", "Oq", 180000, 30000, 310)

ferari.update_probeg(16000)
porsh.update_narx(170000)

print(ferari.nomi, ferari.rangi, ferari.narxi, ferari.probegi, ferari.tezligi)
print(porsh.nomi, porsh.rangi, porsh.narxi, porsh.probegi, porsh.tezligi)
