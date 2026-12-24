#!/usr/bin/env python3
"""
第 1 章 §1.4 数值演示：
1. 展示斜坡函数列 f_n ∈ C[0, 1] 逼近阶跃函数时，
   在 d_1、d_2 下是柯西列，但在 d_∞ 下不是柯西列（相邻 m=2n 时 d_∞ 恒为 0.5）。
2. 展示调和级数部分和 x_n = sum_{k=1}^n 1/k 满足相邻步差 -> 0，但不是柯西列。

纯 Python 标准库实现，零外部依赖，可直接运行：
    python3 code/ch01_completeness_demo.py
"""

import math


def f_ramp(t: float, n: int) -> float:
    """单侧斜坡连续函数 f_n ∈ C[0, 1]，在 [0.5, 0.5 + 1/n] 上从 0 线性上升到 1。"""
    if t <= 0.5:
        return 0.0
    if t >= 0.5 + 1.0 / n:
        return 1.0
    return n * (t - 0.5)


def metrics_ramp_pair(n: int, m: int) -> tuple[float, float, float]:
    """
    解析计算 m > n 时 f_n 与 f_m 的三种距离 (d_1, d_2, d_inf)：
    - 在 [0.5, 0.5 + 1/m] 上：f_m(t) - f_n(t) = (m - n)(t - 0.5)，峰值在 t = 0.5 + 1/m，高度 1 - n/m
    - 在 [0.5 + 1/m, 0.5 + 1/n] 上：f_m(t) - f_n(t) = 1 - n(t - 0.5)，从 1 - n/m 线性降回 0
    整体构成一个底宽 1/n、高 (1 - n/m) 的三角形！
    """
    if n > m:
        n, m = m, n
    if n == m:
        return 0.0, 0.0, 0.0

    height = 1.0 - n / m
    base = 1.0 / n
    # 三角形面积 = 1/2 * base * height
    d1 = 0.5 * base * height
    # 两个线性段平方积分之和 = 1/3 * base * height^2
    d2 = math.sqrt((1.0 / 3.0) * base * (height ** 2))
    # 峰值在 t = 0.5 + 1/m 处取得
    d_inf = height
    return d1, d2, d_inf


def main() -> None:
    print("=" * 74)
    print("实验 1：斜坡函数列 f_n ∈ C[0, 1]（对比 m = 2n 时的 d_1, d_2, d_inf）")
    print("=" * 74)
    print(f"{'n':>8} | {'m = 2n':>8} | {'d_1(f_n, f_m)':>14} | {'d_2(f_n, f_m)':>14} | {'d_inf(f_n, f_m)':>15}")
    print("-" * 74)
    for n in [2, 4, 8, 16, 64, 256, 1024, 4096]:
        m = 2 * n
        d1, d2, d_inf = metrics_ramp_pair(n, m)
        print(f"{n:>8} | {m:>8} | {d1:>14.6f} | {d2:>14.6f} | {d_inf:>15.6f}")

    print("\n结论：")
    print("  • d_1(f_n, f_2n) = 1/(4n) -> 0，d_2(f_n, f_2n) = 1/sqrt(12n) -> 0：它是 d_1/d_2 柯西列，")
    print("    但极限是 t=0.5 处的阶跃函数（不在 C[0,1] 中），暴露了 (C[0,1], d_1/d_2) 的“洞”！")
    print("  • d_inf(f_n, f_2n) 恒等于 0.500000：在一致度量下根本不是柯西列，")
    print("    这与 (C[0,1], d_inf) 完备完全自洽！")

    print("\n" + "=" * 74)
    print("实验 2：调和级数部分和 x_n = sum_{k=1}^n 1/k（相邻步差 -> 0，但非柯西列）")
    print("=" * 74)
    print(f"{'n':>8} | {'x_n':>10} | {'|x_{n+1} - x_n|':>16} | {'|x_{2n} - x_n|':>15}")
    print("-" * 74)
    # 预计算部分和至 2048
    max_k = 2048
    h = [0.0] * (max_k + 1)
    for k in range(1, max_k + 1):
        h[k] = h[k - 1] + 1.0 / k
    for n in [2, 8, 32, 128, 512, 1024]:
        step = h[n + 1] - h[n]
        block = h[2 * n] - h[n]
        print(f"{n:>8} | {h[n]:>10.5f} | {step:>16.6f} | {block:>15.6f}")
    print("\n结论：单步变化 1/(n+1) -> 0，但跨区间累积差 |x_{2n} - x_n| -> ln(2) ≈ 0.693147 > 0！")


if __name__ == "__main__":
    main()
