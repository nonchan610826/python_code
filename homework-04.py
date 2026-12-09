def cal(start, end):
    total_sum = 0
    total_prod = 1
    
    for i in range(start, end + 1):
        total_sum += i
        total_prod *= i
    return total_sum, total_prod

# メイン処理
start_val = int(input("起始值:"))
end_val = int(input("終止值:"))

# 関数を呼び出し、返された2つの値を受け取る
s, p = cal(start_val, end_val)

print(f"累加和為:{s}，乘積值為:{p}")
