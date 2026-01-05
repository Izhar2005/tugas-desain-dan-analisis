items = [
    ("GPS Navigator", 10, 90),
    ("Radar Laut", 15, 120),
    ("Kompas Magnetik", 5, 50),
    ("Radio VHF", 8, 70),
    ("AIS", 12, 100),
    ("Life Jacket", 7, 60),
    ("Fire Extinguisher", 9, 65),
    ("EPIRB", 6, 80),
    ("Lampu Navigasi", 4, 40),
    ("Peta Laut Digital", 3, 30)
]

capacity = 50
n = len(items)

# Tabel DP
DP = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

for i in range(1, n + 1):
    weight = items[i-1][1]
    value = items[i-1][2]
    for w in range(capacity + 1):
        if weight <= w:
            DP[i][w] = max(DP[i-1][w], DP[i-1][w-weight] + value)
        else:
            DP[i][w] = DP[i-1][w]

# Nilai maksimum
max_value = DP[n][capacity]

# Menentukan item terpilih
selected_items = []
w = capacity
for i in range(n, 0, -1):
    if DP[i][w] != DP[i-1][w]:
        selected_items.append(items[i-1])
        w -= items[i-1][1]

selected_items.reverse()

print("Nilai Maksimum:", max_value)
print("Item Terpilih:")
total_weight = 0
for item in selected_items:
    print(item[0])
    total_weight += item[1]
print("Total Berat:", total_weight)