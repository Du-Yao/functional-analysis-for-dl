# Functional Analysis for Deep Learning（泛函分析 × 深度学习）

系统学习泛函分析（从入门到精通）的个人学习档案库，重点结合 **大语言模型（LLM）结构与优化、视频生成、多模态** 等方向，配合 **Antigravity Remote Agents** 实现跨设备无缝续学。

## 目录结构

```text
functional-analysis-for-dl/
├── AGENTS.md                   # Remote Agents / 本地 Agent 自动读取的导师规则
├── PROGRESS.md                 # 全局学习进度、掌握情况、错题与复习清单
├── notes/                      # 按章沉淀的讲义与推导笔记（Markdown + LaTeX 公式）
│   └── ch01_metric_spaces.md
├── exercises/                  # 按章整理的习题、个人作答与批改记录（LaTeX）
│   └── ch01_exercises.tex
└── code/                       # Python 可视化与数值验证脚本
```

## 全书 9 章学习路线图

| 章节 | 核心数学主题 | 深度学习与 AI 对应场景 |
| :--- | :--- | :--- |
| **第 1 章** | 度量空间、完备性、压缩映射、紧性 | 损失函数几何、视频/图像感知度量、DEQ 深度均衡模型、ODE/Diffusion 求解收敛、流形假设 |
| **第 2 章** | 赋范空间、$L^p$ 空间、有界线性算子与算子范数 | Lipschitz 约束、梯度爆炸/消失、谱归一化、LLM 优化器（Muon/谱范数视角） |
| **第 3 章** | 内积空间、希尔伯特空间、正交投影、Riesz 表示 | 多模态对齐（CLIP）、LoRA 低秩投影、RoPE 旋转位置编码、视频频域分析、Attention 对偶视角 |
| **第 4 章** | 巴拿赫空间四大基本定理（Hahn-Banach 等） | 凸优化与对偶理论、Wasserstein GAN、生成模型可逆性与逆问题良定性 |
| **第 5 章** | 对偶空间、自反性、弱收敛与弱*收敛 | 参数空间 vs 梯度空间（镜像下降、Adam/Shampoo 几何）、生成模型概率分布弱收敛 |
| **第 6 章** | 算子谱理论、紧算子、Hilbert-Schmidt 算子 | 连续化 Self-Attention（积分算子）、NTK、大模型 Hessian 谱与 Edge of Stability |
| **第 7 章** | 再生核希尔伯特空间（RKHS）与逼近论 | 核视角下的 Attention、多模态跨空间对齐、神经网络万能逼近定理与 Barron 空间 |
| **第 8 章** | 广义函数、Sobolev 空间、算子半群 | 视频时空平滑先验、傅里叶神经算子（FNO）、Diffusion SDE / Fokker-Planck 演化方程 |
| **第 9 章** | Fréchet 变分微积分与 Wasserstein 几何 | 函数空间梯度下降、Score Matching 变分推导、Optimal Transport 与 Flow Matching 轨迹拉直 |

## 跨设备续学方式

在任意电脑的 Antigravity App / 网页端（`antigravity.google.com`）或手机端 **Antigravity Mobile** 打开已关联本仓库的 **Remote Project**：
- Remote Agent 会自动读取根目录的 `AGENTS.md`；
- 直接发一句「查看 `PROGRESS.md`，继续学习」或直接提交当前习题的解答即可无缝衔接。
