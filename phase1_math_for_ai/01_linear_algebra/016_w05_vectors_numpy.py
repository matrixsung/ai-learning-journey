"""[016] 向量与矩阵（NumPy 起步）
顺序：第 016 个（按这个号从小到大做）｜对应：第 5 周任务卡
目标：创建向量/矩阵，做加法与标量乘法。
规则：自己手敲，不复制粘贴。
完成后：git add / commit，提交信息写清你做了什么。
"""

# TODO: 在下面实现
import numpy as np

def main():
    a = np.array([1,2,3,4])
    b = np.array([4,5,6,7])
    c = a + b
    k = 3
    d = k*a
    print("a + b =", c)
    print("3 * a =", d)


if __name__ == "__main__":
    main()
