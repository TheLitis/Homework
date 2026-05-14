################################### Вариант 1 ##################
from fractions import Fraction
from itertools import product, combinations, permutations
import math

#______________________  1) Фано: минимальная длина для слова МОРОЗКО
word = "МОРОЗКО"
fixed = {"К": "10", "Т": "011", "М": "000"}
freq = {"М": 1, "О": 3, "Р": 1, "З": 1, "К": 1}

cands = []
for l in range(1, 7):
    for bits in product("01", repeat=l):
        s = "".join(bits)
        if all(not (s.startswith(code) or code.startswith(s)) for code in fixed.values()):
            cands.append(s)

best = None
for trio in combinations(cands, 3):
    if any(trio[i].startswith(trio[j]) or trio[j].startswith(trio[i]) for i in range(3) for j in range(i + 1, 3)):
        continue
    lens = sorted(len(x) for x in trio)
    total = 3 * freq["М"] + lens[0] * freq["О"] + lens[1] * freq["Р"] + lens[2] * freq["З"] + 2 * freq["К"]
    if best is None or total < best:
        best = total

print("1)", best)  


#______________________  2) Системы счисления
def parse_mixed(num: str, base: int) -> Fraction:
    intp, fracp = num.split(",")
    value = Fraction(int(intp, base), 1)
    for i, ch in enumerate(fracp, 1):
        value += Fraction(int(ch, base), base**i)
    return value

def to_base16(fr: Fraction) -> str:
    digits = "0123456789ABCDEF"
    integer = fr.numerator // fr.denominator
    frac = fr - integer

    int_str = "0" if integer == 0 else ""
    n = integer
    while n > 0:
        int_str = digits[n % 16] + int_str
        n //= 16

    if frac == 0:
        return int_str

    frac_str = ""
    for _ in range(10):
        frac *= 16
        d = frac.numerator // frac.denominator
        frac_str += digits[d]
        frac -= d
        if frac == 0:
            break
    return f"{int_str},{frac_str}"

s = parse_mixed("10111,11", 2) + parse_mixed("32,5", 8)
print("2)", to_base16(s))  


#______________________  3) Объём изображений
colors = 65635
bits = math.ceil(math.log2(colors))
img_bytes = 1080 * 900 * bits // 8
total_bytes = 10 * 1024**3
print("3)", total_bytes // img_bytes)  


#______________________ 4) Таблица истинности: перебор соответствия столбцов
# F = ((x or y) -> z) or (y == w) or z
# где A -> B == (not A) or B

def F(v):
    x, y, z, w = v["x"], v["y"], v["z"], v["w"]
    return ((not (x or y)) or z) or (y == w) or z

rows = [
    {"c1": 0, "c2": 1, "c4": 0},
    {"c1": 0, "c3": 0, "c4": 1},
    {"c2": 1, "c3": 1, "c4": 0},
]

for perm in permutations("wxyz"):
    ok = True
    for r in rows:
        vals = {}
        for col, var in zip(["c1", "c2", "c3", "c4"], perm):
            if col in r:
                vals[var] = r[col]
        missing = [v for v in "wxyz" if v not in vals]
        good = False
        for bits in product([0, 1], repeat=len(missing)):
            test = vals.copy()
            test.update(dict(zip(missing, bits)))
            if F(test):
                good = True
                break
        if not good:
            ok = False
            break
    if ok:
        print("4)", "".join(perm))  
        break


#______________________  5) IP-адресация
ip = [129, 87, 65, 133]
mask = [255, 255, 255, 192]
node = ip[3] & (255 - mask[3])
print("5)", node)  


#______________________  6) RSA
# (11*d) mod 24 = 11, ищем минимальное d < 40
for d in range(1, 40):
    if (d * 11) % 24 == 11:
        print("6)", d)  
        break


#______________________  7) Кодирование идентификаторов
alphabet_size = 10 + 52 + 458
bits_per_symbol = math.ceil(math.log2(alphabet_size))  # 10
bytes_per_id = (276 * 1024) // 862
max_len = (bytes_per_id * 8) // bits_per_symbol
print("7)", max_len)  


#_______________________ 8) Черепаха
points = set()
for x in range(0, 18):
    for y in range(-20, 1):
        points.add((x, y))
for x in range(22, 33):
    for y in range(-13, 5):
        points.add((x, y))
print("8)", len(points))  


#______________________ 9) Дополнительный код числа -54
n = 54
ans = format((1 << 8) - n, "08b")
print("9)", ans)  


################################### Вариант 2 ##################

from fractions import Fraction
from itertools import product, permutations
import math

#______________________  1) Фано: проверка ответа 22
lengths = {"Л": 1, "А": 2, "П": 3, "Р": 3, "Е": 4, "Ь": 4}
word = "ПАРАЛЛЕЛЬ"
total = sum(lengths[ch] for ch in word)
print("1)", total)  


#______________________  2) Системы счисления
def parse_mixed(num: str, base: int) -> Fraction:
    intp, fracp = num.split(",")
    value = Fraction(int(intp, base), 1)
    for i, ch in enumerate(fracp, 1):
        value += Fraction(int(ch, base), base**i)
    return value

def to_base16(fr: Fraction) -> str:
    digits = "0123456789ABCDEF"
    integer = fr.numerator // fr.denominator
    frac = fr - integer

    int_str = "0" if integer == 0 else ""
    n = integer
    while n > 0:
        int_str = digits[n % 16] + int_str
        n //= 16

    if frac == 0:
        return int_str

    frac_str = ""
    for _ in range(10):
        frac *= 16
        d = frac.numerator // frac.denominator
        frac_str += digits[d]
        frac -= d
        if frac == 0:
            break
    return f"{int_str},{frac_str}"

s = parse_mixed("10010,10", 2) + parse_mixed("12,3", 8)
print("2)", to_base16(s))  


#______________________  3) Звук
time_s = 3 * 60 + 44
size1 = time_s * 2 * 11000 * 16 // 8
size2 = time_s * 2 * 32000 * 8 // 8
print("3)", abs(size2 - size1) // 1024)  


#______________________  4) Таблица истинности
# F = not(w -> (x == y)) and (z -> x)
# A -> B = (not A) or B
def F(v):
    w, x, y, z = v["w"], v["x"], v["y"], v["z"]
    return (not((not w) or (x == y))) and ((not z) or x)

rows = [
    {"c1": 0, "c2": 1},
    {"c1": 1, "c3": 1, "c4": 0},
    {"c2": 1, "c3": 1, "c4": 0},
]

for perm in permutations("wxyz"):
    ok = True
    for r in rows:
        vals = {}
        for col, var in zip(["c1", "c2", "c3", "c4"], perm):
            if col in r:
                vals[var] = r[col]
        missing = [v for v in "wxyz" if v not in vals]
        good = False
        for bits in product([0, 1], repeat=len(missing)):
            test = vals.copy()
            test.update(dict(zip(missing, bits)))
            if F(test) == 1:
                good = True
                break
        if not good:
            ok = False
            break
    if ok:
        print("4)", "".join(perm))  
        break


#______________________  5) IP-адресация
ip = [146, 180, 173, 153]
mask = [255, 192, 0, 0]
node = [ip[i] & (255 - mask[i]) for i in range(4)]
print("5)", ".".join(map(str, node)))  # 0.52.173.153
# Если нужен числовой вид:
num = node[0] * 256**3 + node[1] * 256**2 + node[2] * 256 + node[3]
print("   numeric:", num)  


#______________________  6) RSA
# (11*d) mod 24 = 11, ищем минимальное d < 40
for d in range(1, 40):
    if (d * 11) % 24 == 11:
        print("6)", d) 
        break


#______________________  8) Черепаха
points = set()
for x in range(0, 18):
    for y in range(0, 26):
        points.add((x, y))
for x in range(9, 21):
    for y in range(12, 32):
        points.add((x, y))
print("8)", len(points))  


#______________________  9) Дополнительный код числа -91
n = 91
ans = format((1 << 8) - n, "08b")
print("9)", ans)  