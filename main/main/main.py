#1
kvadratlar = [son ** 2 for son in range(1, 11)]
print(kvadratlar)

#2
juft_sonlar = [son for son in range(1, 21) if son % 2 == 0]
print(juft_sonlar)

#3
toq_sonlar = [son for son in range(10, 31) if son % 2 != 0]
print(toq_sonlar)

#4
sozlar = ["apple", "banana", "pear"]
uzunliklar = [len(soz) for soz in sozlar]
print(uzunliklar)

#5
harflar = [harf for harf in "So'z"]
print(harflar)
