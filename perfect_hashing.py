import random

class PerfectHashIDs:
    def __init__(self):
        self.table = [None] * 20
        self.ids = [101, 107,113, 127, 131, 149, 157, 163, 173, 181, 193, 211, 223, 227, 239, 251, 263, 269, 277, 283]

        self.m = 20
        self.p = 2147483647
        self.level1a = random.randint(1, self.p-1)
        self.level1b = random.randint(0, self.p-1) 

        self.level2a = [None]*20
        self.level2b = [None]*20

    def h(self, k, a, b, m):
            return (( (a * k + b) % self.p ) % m)

    def hash(self):
        for id in self.ids:
            slot = self.h(id, self.level1a, self.level1b, self.m)
            if self.table[slot] is None:
                self.table[slot] = [id]
            else:
                ids_to_add = []
                for x in self.table[slot]:
                    if x is not None: ids_to_add.append(x)
                ids_to_add.append(id)
                
                new_size = ( len(ids_to_add) )**2
                new_slot = [None] * new_size

                retry = True
                while retry:
                    retry = False
                    new_slot = [None] * new_size
                    self.level2a[slot] = random.randint(1, self.p-1) 
                    self.level2b[slot] = random.randint(0, self.p-1) 
                    for i in ids_to_add:
                        slot2 = self.h(i,self.level2a[slot], self.level2b[slot], new_size)
                        if new_slot[slot2] is None:
                            new_slot[slot2] = i
                        else:
                            retry = True
                            break
                self.table[slot] = new_slot

    def lookup(self, k):
        ha = self.h(k, self.level1a, self.level1b, self.m)
        slot = self.table[ha]
        if slot is None:
            return False
        if len(slot) == 1:
            return slot[0] == k
        return slot[self.h(k, self.level2a[ha], self.level2b[ha], len(slot))] == k



table = PerfectHashIDs()
table.hash()
for slot in table.table:
    print(slot)