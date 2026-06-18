# 医疗大模型研究组：新人中期挑战大作业

本仓库包含三个挑战任务的全部提交物，展示了医学AI科研入门的完整流程。

---

##  仓库结构

├── TASK1/                    # 挑战一：医学实体抽取
│   ├── data/                 # 病例数据
│   └── work.py               # Python脚本
│
├── TASK2/                    # 挑战二：心衰预测与LaTeX论文
│   ├── data/                 # 心力衰竭数据集以及处理后的数据集
│   ├── image/                # 图表文件
│   ├── model/                # 训练好的模型
│   ├── work.ipynb            # Jupyter Notebook代码
│   ├── main.tex              # LaTeX源文件
│   ├── references.bib        # BibTeX引用
│   ├── requirements.txt      # 依赖清单
│   └── 心衰患者生存预测_论文.pdf  # 生成的PDF论文
│
├── TASK3/                    # 挑战三：新人避坑指南
│   ├── 有关截图/             # 此次任务生成的图片资源
│   ├── AI科研入门：医学人为什么要学AI？.md    # Markdown源文档
│   └── AI科研入门：医学人为什么要学AI？.pdf    # PDF文档
│
├── AI_Chat_Records.md        # AI对话记录汇总
└── README.md                 # 本文件



---

## 🎯 任务说明

### 挑战一：基于大模型的中文病例实体抽取
- **位置**: `TASK1/`
- **核心文件**: `work.py`
- **功能**: 通过调用大模型API从PDF病例中提取患者基本信息、症状、诊断、治疗方案等实体，并保存为JSON格式

### 挑战二：心衰患者生存预测与LaTeX论文
- **位置**: `TASK2/`
- **核心文件**: 
  - `work.ipynb` - 数据分析与建模代码
  - `main.tex` - LaTeX论文源文件
  - `心衰患者生存预测_论文.pdf` - 编译后的PDF论文
- **功能**: 完成心力衰竭临床数据的分析、建模和论文撰写

### 挑战三：经验沉淀与新人避坑指南
- **位置**: `TASK3/`
- **核心文件**: 
  - `AI科研入门：医学人为什么要学AI？.md` - Markdown指南
  - `AI科研入门：医学人为什么要学AI？.pdf` - PDF版本
- **功能**: 为医学背景新人提供AI科研入门指南

---

## 核心运行方法

### 环境配置
```bash
# 安装依赖（以TASK2为例）
pip install -r TASK2/requirements.txt
```

### 挑战一运行
```bash
cd TASK1/
python work.py
```

### 挑战二运行
```bash
# 打开Jupyter Notebook
jupyter notebook TASK2/work.ipynb

# 编译LaTeX论文
cd TASK2/
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

---

## 📋 主要提交物清单

| 任务  | 提交物           | 位置                                         |
| ----- | ---------------- | -------------------------------------------- |
| TASK1 | Python脚本       | `TASK1/work.py`                              |
| TASK1 | 数据文件夹       | `TASK1/data/`                                |
| TASK2 | Jupyter Notebook | `TASK2/work.ipynb`                           |
| TASK2 | LaTeX源文件      | `TASK2/main.tex`                             |
| TASK2 | PDF论文          | `TASK2/心衰患者生存预测_论文.pdf`            |
| TASK2 | 依赖清单         | `TASK2/requirements.txt`                     |
| TASK3 | Markdown文档     | `TASK3/AI科研入门：医学人为什么要学AI？.md`  |
| TASK3 | PDF文档          | `TASK3/AI科研入门：医学人为什么要学AI？.pdf` |
| -     | AI对话记录       | `AI_Chat_Records.md`                         |

---

## AI协作说明

本项目所有代码、论文和文档均在ChatGPT的协助下下完成。详细的AI对话记录请参见 `AI_Chat_Records.md`。

---

*提交人：[陈雨凡]*  
*提交日期：2026年6月*