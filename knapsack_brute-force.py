# 各品物の容量
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]

# 各品物の値段
values = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

# ナップサックの容量
capacity = 45

n = len(weights)

best_value = 0
best_weight = 0
best_mask = 0

# 全ての組み合わせ（2^18通り）
for mask in range(2 ** n):

    total_weight = 0
    total_value = 0

    for i in range(n):
        # i番目の品物を選ぶ場合
        if mask & (1 << i):
            total_weight += weights[i]
            total_value += values[i]

    # 容量以内なら価値を比較
    if total_weight <= capacity:
        if total_value > best_value:
            best_value = total_value
            best_weight = total_weight
            best_mask = mask

print("最適な組み合わせ")
print("総容量:", best_weight)
print("総価値:", best_value)

print("\n選択した品物")
for i in range(n):
    if best_mask & (1 << i):
        print("品物", i + 1,
              "(容量=", weights[i],
              "値段=", values[i], ")")