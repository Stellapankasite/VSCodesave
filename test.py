import random

# 猜数字小游戏
secret_num = random.randint(1, 10)
guess = int(input("猜一个 1-10 之间的数字："))

if guess == secret_num:
    print("🎉 恭喜你猜对啦！")
else:
    print(f"😅 猜错啦，正确答案是：{secret_num}")