# Skapa en lista
lista = [3, 1, 4, 1, 5]

# 1. append() – lägger till ett element i slutet
lista.append(9)
print(lista)  # [3, 1, 4, 1, 5, 9]

# 2. remove() – tar bort första förekomsten av ett värde
lista.remove(1)
print(lista)  # [3, 4, 1, 5, 9]

# 3. insert() – lägger till ett element på en viss plats
lista.insert(2, 7)
print(lista)  # [3, 4, 7, 1, 5, 9]

# 4. pop() – tar bort och returnerar element på ett index (sista om inget index anges)
print(lista.pop())  # 9
print(lista)        # [3, 4, 7, 1, 5]

# 5. sort() – sorterar listan i stigande ordning
lista.sort()
print(lista)  # [1, 3, 4, 5, 7]

# 6. reverse() – vänder på listans ordning
lista.reverse()
print(lista)  # [7, 5, 4, 3, 1]

# 7. count() – räknar hur många gånger ett värde finns i listan
print(lista.count(3))  # 1

# 8. index() – returnerar index för första förekomsten av ett värde
print(lista.index(4))  # 2

# 9. extend() – lägger till flera element i slutet av listan
lista.extend([8, 2])
print(lista)  # [7, 5, 4, 3, 1, 8, 2]

# 10. clear() – tar bort alla element i listan
lista.clear()
print(lista)  # []
