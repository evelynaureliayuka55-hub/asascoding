#{LIST}
nama_siswa = ["andi","budi","citra"]
nilai = [80,75,90]
print(nama_siswa[0])

#{APPEND}
buah = ["apel","pisang"]
buah.append("jeruk")
print(buah)

#{INSERT}
buah = ["apel","pisang"]
buah.insert(1,"mangga")
print(buah)


#{EXTEND}
buah1 = ["apel","pisang"]
buah2 = ["jeruk","anggur"]
buah1.extend(buah2)
print(buah1)


#{REMOVE}
buah = ["apel","pisang,jeruk"]
buah.remove("pisang")
print(buah)

#{POP}
buah = ["apel","pisang,","jeruk"]
buah.pop()
print(buah)


#{CLEAR}
buah = ["apel","pisang"]
buah.clear()
print(buah)