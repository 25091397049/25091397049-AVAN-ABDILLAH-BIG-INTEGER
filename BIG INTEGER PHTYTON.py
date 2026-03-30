class Node:
    def __init__(self, digit):
        self.digit = digit
        self.next = None


class BigInteger:
    def __init__(self, number_str):
        self.head = None
        # Simpan dari belakang (agar mudah operasi)
        for digit in number_str[::-1]:
            self.insert(int(digit))

    def insert(self, digit):
        new_node = Node(digit)
        if not self.head:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def display(self):
        temp = self.head
        digits = []
        while temp:
            digits.append(str(temp.digit))
            temp = temp.next
        return ''.join(digits[::-1])


# =============================
# Operasi Penjumlahan
# =============================
def add_bigint(a, b):
    p = a.head
    q = b.head
    carry = 0
    result = BigInteger("0")
    result.head = None

    while p or q or carry:
        x = p.digit if p else 0
        y = q.digit if q else 0

        total = x + y + carry
        carry = total // 10

        if not result.head:
            result.head = Node(total % 10)
            temp = result.head
        else:
            temp.next = Node(total % 10)
            temp = temp.next

        if p:
            p = p.next
        if q:
            q = q.next

    return result


# =============================
# Operasi Pengurangan
# (a >= b)
# =============================
def subtract_bigint(a, b):
    p = a.head
    q = b.head
    borrow = 0
    result = BigInteger("0")
    result.head = None

    while p:
        x = p.digit - borrow
        y = q.digit if q else 0

        if x < y:
            x += 10
            borrow = 1
        else:
            borrow = 0

        sub = x - y

        if not result.head:
            result.head = Node(sub)
            temp = result.head
        else:
            temp.next = Node(sub)
            temp = temp.next

        p = p.next
        if q:
            q = q.next

    return result


# =============================
# Contoh Penggunaan
# =============================
a = BigInteger("9876543210123456789")
b = BigInteger("1234567890123456789")

print("Angka A :", a.display())
print("Angka B :", b.display())

hasil_tambah = add_bigint(a, b)
print("Hasil Penjumlahan :", hasil_tambah.display())

hasil_kurang = subtract_bigint(a, b)
print("Hasil Pengurangan :", hasil_kurang.display())