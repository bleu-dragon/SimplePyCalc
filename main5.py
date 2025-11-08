# عدد اول رو بگیر
print("=== Simple Calculator ===")

while True:
    num1 = input("First number: ")
    # بررسی دقیق‌تر: فقط عدد، نقطه و علامت منفی
    temp = num1.replace('.', '', 1).replace('-', '', 1)
    if temp == '' or temp.isdigit():
        total = float(num1)
        break
    else:
        print("Error: Please enter a valid number (like 5, -3, 3.14)")

# حلقه اصلی محاسبات
while True:
    op = input("\nOperation (+ - * /) or = to finish: ").strip()
    
    # پایان محاسبه
    if op == '=':
        print(f"\nResult = {total}")
        break
    
    # بررسی عملیات معتبر
    if op not in ['+', '-', '*', '/']:
        print("Error: Use only +, -, *, / or =")
        continue
    
    # گرفتن عدد بعدی
    while True:
        num2_input = input("Next number: ").strip()
        temp = num2_input.replace('.', '', 1).replace('-', '', 1)
        if temp == '' or temp.isdigit():
            num2 = float(num2_input)
            break
        else:
            print("Error: Enter a valid number!")
    
    # انجام عملیات
    if op == '+':
        total = total + num2
    elif op == '-':
        total = total - num2
    elif op == '*':
        total = total * num2
    elif op == '/':
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            total = total / num2
    
    # نمایش نتیجه لحظه‌ای (اختیاری)
    print(f"Current result: {total}")