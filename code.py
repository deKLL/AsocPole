# 17. cvicenie
# student: Denys Klymiv
# datum: 25.11.2025

import random
import time
import math

def rozhadz(post):
    lst = list(post)
    vysl = []
    while lst:
        ix = random.randrange(len(lst))
        vysl.append(lst.pop(ix))
    return vysl

def test(n):
    start = time.time()
    rozhadz(range(n))
    return round(time.time() - start, 3)


def log2(cislo, eps=0.001):
    od, do = 0, cislo
    x = (od + do) / 2
    while abs(2 ** x - cislo) > eps:
        if 2 ** x > cislo:
            do = x
        else:
            od = x
        x = (od + do) / 2
    return x

for e in [0.1, 0.01, 0.001, 0.0001, 0.00001]:
    print(e, log2(1000, e))

def vloz(zoznam, hodnota):
    zac, kon = 0, len(zoznam) - 1
    while zac <= kon:
        stred = (zac + kon) // 2
        if zoznam[stred] == hodnota:
            return
        if zoznam[stred] < hodnota:
            zac = stred + 1
        else:
            kon = stred - 1
    zoznam.insert(zac, hodnota)

# class AsocPole:
#     def __init__(self):
#         self.tab = []
#
#     def __contains__(self, kluc):
#         for k, h in self.tab:
#             if k == kluc:
#                 return True
#         return False
#
#     def __getitem__(self, kluc):
#         for k, h in self.tab:
#             if k == kluc:
#                 return h
#         raise KeyError
#
#     def __setitem__(self, kluc, hodnota):
#         for i, (k, h) in enumerate(self.tab):
#             if k == kluc:
#                 self.tab[i] = (kluc, hodnota)
#                 return
#         self.tab.append((kluc, hodnota))
#
# a = AsocPole()
#
# with open("skladatelia.txt", encoding="utf-8") as f:
#     for riadok in f:
#         meno, rok = riadok.strip().split(";")
#         rok = int(rok)
#         if rok in a:
#             a[rok].add(meno)
#         else:
#             a[rok] = {meno}
#
# rok, mnozina = max(a.tab, key=lambda x: len(x[1]))
# print(rok)
####################################
# class AsocPole:
#     def __init__(self):
#         self.tab = []
#
#     def __contains__(self, kluc):
#         for k, h in self.tab:
#             if k == kluc:
#                 return True
#         return False
#
#     def __getitem__(self, kluc):
#         for k, h in self.tab:
#             if k == kluc:
#                 return h
#         raise KeyError
#
#     def __setitem__(self, kluc, hodnota):
#         for i, (k, h) in enumerate(self.tab):
#             if k == kluc:
#                 self.tab[i] = (kluc, hodnota)
#                 return
#         self.tab.append((kluc, hodnota))
#
#     def __delitem__(self, kluc):
#         for i, (k, h) in enumerate(self.tab):
#             if k == kluc:
#                 self.tab.pop(i)
#                 return
#         raise KeyError
########################################
class AsocPole:
    def __init__(self):
        self.tab = [None] * 11
        self.num = 0

    def _find(self, kluc):
        ix = hash(kluc) % len(self.tab)
        av = None
        while True:
            prvok = self.tab[ix]
            if prvok is None:
                if av is None:
                    av = ix
                return False, av
            if prvok[0] == kluc:
                return True, ix
            ix = (ix + 1) % len(self.tab)

    def __contains__(self, kluc):
        return self._find(kluc)[0]

    def __getitem__(self, kluc):
        nasiel, ix = self._find(kluc)
        if nasiel:
            return self.tab[ix][1]
        raise KeyError

    def __setitem__(self, kluc, hodnota):
        nasiel, ix = self._find(kluc)
        if nasiel:
            self.tab[ix] = (kluc, hodnota)
            return
        self.tab[ix] = (kluc, hodnota)
        self.num += 1
        if self.num > len(self.tab) * 0.66:
            self._resize(len(self.tab) * 2)

    def _resize(self, nova_dlzka):
        old_tab = self.tab
        self.tab = [None] * nova_dlzka
        self.num = 0
        for prvok in old_tab:
            if prvok is not None:
                k, h = prvok
                self[k] = h

    def items(self):
        for prvok in self.tab:
            if prvok is not None:
                yield prvok

a = AsocPole()

with open("twain.txt", encoding="utf-8") as f:
    for riadok in f:
        for slovo in riadok.lower().split():
            if slovo in a:
                a[slovo] += 1
            else:
                a[slovo] = 1

top10 = sorted(a.items(), key=lambda x: x[1], reverse=True)[:10]

print("TOP 10 najčastejších slov:")
for slovo, pocet in top10:
    print(slovo, pocet)

load_factor = a.num / len(a.tab)
print("\nLoad factor:", round(load_factor, 3))
print("Veľkosť tabuľky:", len(a.tab))
print("Počet zaplnených prvkov:", a.num)
