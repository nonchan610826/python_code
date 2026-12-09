def c_to_f(celsius):
    fahrenheit = celsius * 1.8 + 32
    return fahrenheit

c = float(input("請輸入攝氏溫度:"))
f = c_to_f(c)

print(f"華氏溫度為: {f:.1f}度")
