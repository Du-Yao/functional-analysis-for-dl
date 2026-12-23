# 学习进度追踪（PROGRESS）

- **最后更新**：2026-12-23
- **当前所处位置**：第 1 章 §1.1–1.3 已讲授，等待提交并批改 **习题 1.1**
- **下一步计划**：批改习题 1.1（见 `exercises/ch01_exercises.md`） → 进入 **第 1 章 §1.4 序列收敛、柯西列与完备性**

---

## 章节进度清单

### 第 1 章：度量空间与完备性
- [x] §1.1–1.3 视角跃迁、度量空间定义、函数空间典型度量（$d_\infty$ vs $d_1/d_2$）与深度学习联系（笔记：`notes/ch01_metric_spaces.md`）
- [ ] **习题 1.1**（待作答与批改，见 `exercises/ch01_exercises.md`）
- [ ] §1.4 序列收敛、柯西列与完备性（为什么优化与极限需要完备空间）
- [ ] §1.5 巴拿赫不动点定理（压缩映射）× DEQ / ODE & Diffusion 求解
- [ ] §1.6 紧性（Compactness）与 Arzelà-Ascoli 定理 × 无穷维单位球不紧与流形假设

### 第 2 章：赋范空间与巴拿赫空间
- [ ] §2.1 范数、等价范数与无穷维的“惊奇”
- [ ] §2.2 $L^p$ / $\ell^p$ 空间、Hölder 与 Minkowski 不等式
- [ ] §2.3 有界线性算子与算子范数（Spectral Norm / Lipschitz / Muon 优化器）

### 第 3 章：内积空间与希尔伯特空间
- [ ] §3.1 内积、Cauchy-Schwarz 与平行四边形法则（CLIP / 多模态对齐）
- [ ] §3.2 正交投影与最佳逼近定理（最小二乘 / LoRA）
- [ ] §3.3 标准正交基、Parseval 等式与傅里叶级数（RoPE / 视频频域）
- [ ] §3.4 Riesz 表示定理（Attention Query-Key 对偶视角）

### 第 4 章：巴拿赫空间的四大基本定理
- [ ] §4.1 Hahn-Banach 定理（凸分离 / Wasserstein GAN 对偶）
- [ ] §4.2 一致有界性原理（Banach-Steinhaus）
- [ ] §4.3 开映射定理与闭图像定理（逆问题与可逆生成模型）

### 第 5 章：对偶空间与弱收敛
- [ ] §5.1 对偶空间、双对偶与自反性（参数空间 vs 梯度空间 / Mirror Descent）
- [ ] §5.2 弱收敛、弱*收敛与 Banach-Alaoglu 定理（概率分布弱收敛）

### 第 6 章：算子谱理论与紧算子
- [ ] §6.1 伴随算子、自伴算子与正规算子
- [ ] §6.2 紧算子与 Hilbert-Schmidt 算子（连续化 Self-Attention）
- [ ] §6.3 谱定理与特征值分解（NTK / Hessian 谱 / Edge of Stability）

### 第 7 章：再生核希尔伯特空间（RKHS）与逼近论
- [ ] §7.1 RKHS 与 Mercer 定理（Attention 核视角 / 多模态 MMD）
- [ ] §7.2 Stone-Weierstrass 与 Barron 空间（万能逼近定理）

### 第 8 章：广义函数、Sobolev 空间与演化方程
- [ ] §8.1 分布理论（广义函数）、弱导数与傅里叶变换（Plancherel 定理）
- [ ] §8.2 Sobolev 空间 $W^{k,p}$ / $H^s$（图像/视频平滑先验）
- [ ] §8.3 算子半群与连续时间动力学（Flow Matching / Diffusion SDE / FNO）

### 第 9 章：变分法、Fréchet 导数与无穷维优化
- [ ] §9.1 Fréchet 导数与 Gâteaux 导数（函数空间梯度下降 / Score Matching）
- [ ] §9.2 概率测度空间上的 Wasserstein 几何与 Otto 微积分（Optimal Transport / Rectified Flow）

---

## 掌握情况与薄弱点记录

- **已掌握核心概念**：（完成习题 1.1 后开始更新）
- **易错点 / 待巩固**：（暂无）
- **深度学习关联笔记索引**：
  - 像素 $L^2$ 模糊 vs LPIPS 感知伪度量 → `notes/ch01_metric_spaces.md`
  - CLIP 跨模态共享度量空间 → `notes/ch01_metric_spaces.md`
  - LLM 参数空间距离 vs 函数/分布空间伪度量 → `notes/ch01_metric_spaces.md`
