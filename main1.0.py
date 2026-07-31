import random

cpu_scores = {
    "9800": 5000,
    "i3": 1428,
    "i5": 3665,
    "i9": 4999,
    "i7":4615,
    "u7":4646,
    "u9":4953
}

gpu_scores = {
    "5090": 5000,
    "1060": 1428,
    "4080": 3665,
    "5080": 4999,
    "2080":2646,
    "580":256,
    "4090":4956
}

arm_scores = {
    "1tb": 5000,
    "32gb": 1428,
    "64gb": 3665,
    "512gb": 4999,
    "2tb":6528,
    "1gb":50,
    "8gb":198
}

dian_scores = {
    "华硕":625,
    "三星":464,
    "杂牌":0,
    "rog":958
}

print("\n")
print("")

cpu_choice = input("选处理器: ")
gpu_choice = input("选显卡: ")
arm_choice = input("选arm: ")
dian_choice = input("选品牌: ")

cpu_score=cpu_scores.get(cpu_choice,0)
gpu_score=gpu_scores.get(gpu_choice,0)
arm_score=arm_scores.get(arm_choice,0)
dian_score=dian_scores.get(dian_choice,0)

total_score=cpu_score+gpu_score+arm_score+dian_score

print("你的得分为:",total_score)

if dian_choice == "杂牌":
    num = random.randint(1,100)
    if num <= 40:
        print("你被炸死了")
        total_score = 0
