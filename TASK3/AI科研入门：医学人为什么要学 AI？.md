# AI科研入门：医学人为什么要学 AI？

## 前言

如果你是一名医学背景的学生，刚进入实验室，面对周围师兄师姐口中的：

- Python
- 机器学习（Machine Learning）
- 大模型（LLM）
- ChatGPT
- DeepSeek
- API
- RAG
- Agent

可能会觉得：

> “这些听起来像计算机专业的东西，我一个学医的真的需要学吗？”

事实上，你不需要成为程序员，也不需要像计算机专业学生一样学习复杂算法。

对于医学科研工作者来说，AI 更像是一位能力极强的科研助手。

学会使用 AI，不是为了取代医生，而是为了让自己拥有更高的科研效率。

## AI 能帮助我们做什么？

很多同学会认为：

> AI 就是 ChatGPT 聊天。

实际上，AI 在医学科研中的作用远远不止如此。

可以简单理解：

> AI = 超级搜索引擎 + 超级程序员 + 超级秘书 + 超级绘图师 + 超级写作助手

### 文献阅读

过去：

下载论文 → 一页一页阅读 → 做笔记

现在：

PDF → ChatGPT → 总结研究背景、方法、结果

例如：

```
请帮我总结这篇论文的：

1. 研究目的
2. 数据来源
3. 模型方法
4. 主要结果
5. 创新点
```

原来需要两小时读完的论文，现在十分钟即可掌握核心内容。

------

### 数据分析

过去：

不会 Python → 找师兄帮忙，B站找教程，CSDN问思路

现在：

举个例子，可以直接询问 AI：

```
你是一位智慧医疗领域资深Python工程师，

请帮我完成：

1. 缺失值处理
2. IQR异常值检测
3. StandardScaler标准化
4. 保存预处理结果
```

AI 会自动生成代码。

这也是我们后面完成心力衰竭预测项目的方法。

------

### 机器学习建模

以前：

学习机器学习需要几个月。

现在：

AI 可以帮助你完成：

- Logistic Regression
- Random Forest
- XGBoost
- MLP神经网络

甚至自动生成：

- ROC曲线
- AUC
- 特征重要性分析

大大降低了机器学习的门槛。

------

### 科研绘图

以前：

Visio、PPT画流程图

现在：

ChatGpt、notebookLM可以帮助生成：

- 技术路线图
- 工作流程图
- AI概念图
- Graphical Abstract

例如：

心力衰竭预测模型工作流程图：

```mermaid
flowchart TD
    A[数据预处理] --> B[特征工程]
    B --> C[机器学习建模]
    C --> D[模型评价]
    D --> E[死亡风险预测]
```

几分钟即可完成。

------

### （5）论文写作

AI 可以辅助完成：

- Introduction
- Methods
- Results
- Discussion
- Conclusion
- References

甚至可以自动生成：

- LaTeX
- BibTeX
- SCI格式参考文献

但需要记住：

> AI 是助手，不是作者。

科研诚信永远比写作速度更重要。

## 不会编程，真的能做 AI 科研吗？

答案是：

> 完全可以。

因为医学科研和计算机专业的目标不同。

计算机专业：

关注算法原理。

医学科研：

关注解决临床问题。

举一个例子。

当医生使用 CT 机时，并不需要知道：

- X 射线如何产生
- 电路如何设计
- 图像如何重建

但这并不影响医生使用 CT。

同样：

你不需要精通 Python 底层原理，也能够完成机器学习研究。

实际上，大部分医学人工智能研究人员：

> 80% 的时间在处理数据和解释结果，而不是写算法。

因此，不要被“编程”两个字吓住。

**记住：**

先学会使用，再逐渐理解。

比先学懂一切再开始，更符合科研实际。

## 本书案例：心力衰竭死亡风险预测

为了让大家快速上手，本书将围绕一个完整项目展开：

**基于机器学习的心力衰竭患者死亡风险预测**

数据集：

Heart Failure Clinical Records Dataset

共：

- 299例患者
- 11个临床特征

包括：

- 年龄（Age）
- 射血分数（Ejection Fraction）
- 血清肌酐（Serum Creatinine）
- 血清钠（Serum Sodium）
- 是否贫血
- 是否糖尿病
- 是否吸烟

目标：

预测患者是否发生死亡事件（DEATH_EVENT）。

通过这个项目，你将学会：

**Python基础**

**数据分析**

**机器学习**

**深度学习**

**模型评价**

**AI辅助编程**

**SCI论文写作**

**科研绘图**

这也是目前智慧医疗科研中最常见的一条技术路线。

## AI 会取代医生吗？

这是一个经常被讨论的问题。

答案是：

> 不会。

AI 擅长：

- 计算
- 模式识别
- 数据分析

医生擅长：

- 临床经验
- 医患沟通
- 综合判断
- 人文关怀

未来更可能出现的情况是：

> 会使用 AI 的医生，取代不会使用 AI 的医生。

同样，

会使用 AI 的科研人员，也会拥有更高的科研效率。

## AI 会取代科研人员吗？

答案依然是：

> 不会。

AI 可以帮助你：

- 阅读论文
- 写代码
- 绘图
- 写文章

但 AI 无法替代：

**科学问题的提出**

**实验设计**

**临床意义解释**

**创新思维**

**科研诚信**

因此，

真正重要的不是：

> “AI 会不会取代我？”

而是：

> “我如何学会利用 AI，提高自己的科研能力？”

## 本章小结

通过本章，希望大家能够明白：

**AI 不是计算机专业学生的专属工具；**

**医学背景学生同样可以开展 AI 科研；**

**不需要精通编程，也能够完成机器学习项目；**

**AI 的目标是帮助医生，而不是取代医生；**

本书将以心力衰竭预测项目为主线，带领大家一步一步完成属于自己的第一个 AI 科研项目。

# 工具准备：一天搭建科研环境

## 前言

很多医学背景的同学刚接触 AI 科研时，最大的困难不是算法，也不是论文，而是：

> 环境配不好。

常见场景包括：

- Python 安装完不能运行；
- Jupyter Notebook 打不开；
- pip 安装报错；
- TensorFlow 无法导入；
- 库版本冲突；
- 运行代码出现一堆看不懂的错误。

于是刚开始学习，就被环境问题劝退。

实际上，对于医学科研新人来说：

> **环境配置只需要会一次。**

配置完成后，大部分时间都在：

- 数据分析；
- 机器学习建模；
- 论文写作；
- AI辅助科研。

因此，本章的目标只有一个：

> 用一天时间，把后面做科研需要的环境全部搭建好。

## 我们需要哪些工具？

先认识一下后面会经常使用的工具。

| 工具             | 作用           | 是否必须 |
| ---------------- | -------------- | -------- |
| Python           | 编程语言       | √        |
| Anaconda         | Python环境管理 | √        |
| Jupyter Notebook | 数据分析平台   | √        |
| VS Code          | 代码编辑器     | √        |
| ChatGPT / Claude | AI编程助手     | √        |
| GitHub           | 代码托管       | ○        |
| PyCharm          | IDE开发工具    | ○        |
| Docker           | 环境部署       | ×        |

对于医学科研新人：

> **Anaconda + Jupyter Notebook + VS Code + ChatGPT**

已经足够完成大部分机器学习项目。

## 为什么推荐 Anaconda？

很多教程会直接安装 Python。

但是更推荐：

> 安装 Anaconda。

因为它相当于：

> Python + 包管理器 + Jupyter Notebook + 科研环境

一步到位。

**为什么不推荐直接安装 Python？**

因为后面会遇到：

- sklearn版本冲突；
- TensorFlow安装失败；
- xgboost找不到；
- numpy版本不兼容。

而 Anaconda 可以帮助我们管理环境。

可以理解为：

> 一个电脑 = 多个独立实验室。

每个项目拥有自己的环境，互不影响。

## 安装 Anaconda

官网：

```text
https://www.anaconda.com/download
```

推荐：

```text
Python 3.11
Windows 64-bit
```

安装时：

一路 Next 即可。

不建议修改默认配置。

安装完成后，在开始菜单搜索：

```text
Anaconda Prompt
```

如果能够打开，说明安装成功。

## 创建科研环境

打开：

```bash
Anaconda Prompt
```

创建环境：

```bash
conda create -n medai python=3.11
```

其中：

```text
medai
```

是环境名称。

激活环境：

```bash
conda activate medai
```

出现：

```text
(medai)
```

说明已经进入环境。

查看 Python 版本：

```bash
python --version
```

输出：

```text
Python 3.11.x
```

表示正常。

## 安装 Jupyter Notebook

安装：

```bash
pip install notebook
```

启动：

```bash
jupyter notebook
```

浏览器会自动打开。

点击：

```text
New → Python3
```

即可开始编写代码。

**为什么推荐 Notebook？**

因为 Notebook 特别适合：

- 数据分析；
- 机器学习；
- 科研绘图；
- 写实验记录。

每一个 Cell 都可以单独运行。

例如：

```python
a = 10
b = 20

print(a+b)
```

输出：

```python
30
```

非常适合医学科研。

##  安装 VS Code

官网：

```text
https://code.visualstudio.com/
```

安装完成后，推荐安装以下插件：

**Python**

微软官方插件。

用于：

- Python代码运行；
- 自动补全；
- 调试。

**Jupyter**

支持 Notebook。

可以直接运行文件格式为：

```python
.ipynb
```

**Chinese**

汉化插件。

适合新手。

**Pylance**

智能补全。

类似：

> ChatGPT Lite。

## 安装常用科学计算库

后面心衰预测项目需要：

**numpy**

数学计算。

安装：

```bash
pip install numpy
```

**pandas**

处理表格数据。

安装：

```bash
pip install pandas
```

**matplotlib**

绘图。

安装：

```bash
pip install matplotlib
```

**seaborn**

热力图。

安装：

```bash
pip install seaborn
```

**scikit-learn**

机器学习核心库。

安装：

```bash
pip install scikit-learn
```

**xgboost**

XGBoost模型。

安装：

```bash
pip install xgboost
```

**joblib**

模型保存。

安装：

```bash
pip install joblib
```

------

一次安装：

```bash
pip install numpy pandas matplotlib seaborn scikit-learn xgboost joblib
```

## requirements.txt 是什么？

可以理解为：

> 环境说明书。

别人拿到文件后：

只需要：

```bash
pip install -r requirements.txt
```

即可恢复整个环境。

例如：

```text
numpy==2.3.1
pandas==2.3.1
matplotlib==3.10.3
seaborn==0.13.2
scikit-learn==1.7.0
xgboost==3.0.2
joblib==1.5.1
```

后面做项目时都会保存：

```text
requirements.txt
```

方便复现。

## 第一次运行 Python

创建：

```python
hello.py
```

输入：

```python
print("Hello Medical AI")
```

运行：

```bash
python hello.py
```

输出：

```python
Hello Medical AI
```

说明环境已经配置成功。

## 学会使用 ChatGPT 辅助编程

对于医学背景同学：

最重要的不是会写代码。

而是会提问，讲明白自己的需求：

例如不要问：

```text
帮我写代码
```

而应该：

```text
你是一位智慧医疗领域资深Python工程师，

请帮我：

1.读取heart_failure.csv；

2.检查缺失值；

3.IQR异常值处理；

4.StandardScaler标准化；

5.保存heart_failure_preprocessed.csv；

代码使用Jupyter Notebook格式，
添加详细中文注释。
```

这样得到的代码质量会高很多。

## 遇到报错怎么办？

不要慌。

90%的错误：

ChatGPT 都能帮助解决。

例如这样提问：

```text
你是一位资深Python工程师，

下面是我的报错信息：

（粘贴完整报错）

请：

1.分析错误原因；

2.指出错误出现在哪一部分；

3.告诉我应该修改哪里；

4.不要直接重写代码。
```

**ModuleNotFoundError**

例如我们在心衰项目中遇到过：![ModuleNotFoundError](./%E6%9C%89%E5%85%B3%E6%88%AA%E5%9B%BE/%E6%9C%89%E5%85%B3ModuleNotFoundError.PNG)



原因：

```text
没有安装库
```

解决：

```bash
pip install xgboost
```

**TensorFlow DLL load failed**

原因：

```text
TensorFlow与CPU不兼容
```

解决：

使用：

```python
MLPClassifier
```

替代 TensorFlow。

**NameError**

原因：

变量未定义。

解决：

检查：

```python
model
X_train
Sequential
```

是否存在。

## 项目文件夹应该如何组织？

推荐：

```text
HeartFailureProject
│
├── data
│     heart_failure_clinical_records_dataset.csv
│     heart_failure_preprocessed.csv
│
├── notebooks
│     Data_Preprocessing.ipynb
│     Feature_Engineering.ipynb
│     Model_Training.ipynb
│
├── figures
│     heatmap.png
│     roc_curve.png
│     feature_importance.png
│
├── models
│     best_model.pkl
│
├── paper
│     paper.tex
│     references.bib
│
├── requirements.txt
│
└── README.md
```

这样管理起来非常清晰。

## 本章小结

通过本章，你已经完成：

安装 Anaconda；

创建 Python 环境；

安装 Jupyter Notebook；

安装 VS Code；

配置机器学习库；

学会使用 requirements.txt；

学会向 ChatGPT 提问；

学会处理常见报错；

建立规范的科研项目结构。

到这里，你已经拥有开展 AI 科研的基础环境。

# AI辅助编程：学会向 AI 提问

## 前言

很多刚进入实验室的学弟学妹都会有一个误区：

> 学 AI 科研 = 学编程。

实际上，进入大模型时代以后：

> **学会提问，比学会写代码更重要。**

因为：

- ChatGPT 会写代码；
- Claude 会分析代码；
- Gemini 会解释代码；

真正决定代码质量的，不是 AI，而是：

> 你是否会向 AI 提出正确的问题。

这一章不会教大家复杂的 Python 语法，而是教会大家：

> 如何把 AI 变成自己的专属科研助手。

## 为什么同样的问题，AI 给出的代码差别很大？

很多人会这样问：

```text
帮我写代码
```

得到的结果通常是：

- 不完整；
- 没有注释；
- 无法运行；
- 不符合需求。

因为：

> AI 不知道你是谁，也不知道你想干什么。

就像去医院看病。

如果患者只说：

> 医生，我不舒服。

医生很难判断问题。

但如果说：

> 男，65岁，高血压病史，胸痛3小时。

医生就能快速定位问题。

AI 也是一样。

问题越具体，回答质量越高。

## Prompt 是什么？

Prompt（提示词）可以理解成：

> 你给 AI 下达的任务说明书。

一个高质量 Prompt 通常包含：

**身份**

告诉 AI：

```text
你是谁
```

例如：

```text
你是一位智慧医疗领域资深Python工程师
```

**任务**

告诉 AI：

```text
需要完成什么
```

例如：

```text
读取CSV文件

检查缺失值

异常值处理

保存结果
```

**输出格式**

告诉 AI：

```text
如何输出
```

例如：

```text
输出完整Jupyter Notebook代码

包含详细中文注释
```

**限制条件**

告诉 AI：

```text
不能做什么
```

例如：

```text
使用相对路径

不要省略代码

不要输出解释文字
```

而其中我认为最重要的一句话，就是先给 AI 一个身份

这是提高代码质量最有效的方法。

例如：

不要问：

```text
帮我写代码
```

而应该：

```text
你是一位智慧医疗领域资深Python工程师，请帮我……
```

或者：

```text
你是一位严谨的学术学家，请帮我……
```

或者：

```text
你是一位机器学习专家，请帮我……
```

或者：

```text
你是一位SCI论文写作专家，请帮我……
```

这样 AI 会自动调整输出风格。

## 四步 Prompt 模板

推荐使用：

```text
身份 + 任务 + 要求 + 输出格式
```

例如：

```text
你是一位智慧医疗领域资深Python工程师。

任务：

完成心力衰竭数据预处理。

要求：

1. 检查缺失值；

2. IQR异常值检测；

3. StandardScaler标准化；

4. 保存heart_failure_preprocessed.csv；

输出格式：

完整Jupyter Notebook代码，

添加详细中文注释。
```

这就是一个标准 Prompt。

![数据预处理的prompt](./%E6%9C%89%E5%85%B3%E6%88%AA%E5%9B%BE/prompt%E6%9C%89%E5%85%B3.PNG)

## 我们是如何完成心衰预测项目的？

事实上，我们整个项目几乎都是通过 Prompt 完成的。

**数据预处理**

Prompt举例：

```text
你是一位智慧医疗领域资深Python工程师。

完成：

1. 缺失值检测；

2. IQR异常值处理；

3. StandardScaler标准化；

4. 保存heart_failure_preprocessed.csv。

输出完整ipynb代码。
```

**特征工程**

Prompt举例：

```text
你是一位智慧医疗领域资深Python工程师。

完成：

1. 热力图分析；

2. Random Forest特征重要性分析；

3. T检验；

4. 输出医学解释。

输出完整Notebook代码。
```

**模型训练**

Prompt举例：

```text
你是一位智慧医疗领域资深Python工程师。

分别训练：

Logistic Regression

Random Forest

XGBoost

MLP

输出：

Accuracy

Precision

Recall

F1

ROC曲线

AUC

生成性能对比表。
```

**论文写作**

Prompt举例：

```text
你是一位严谨的学术学家。

请模仿：

Machine learning can predict survival of patients with heart failure from serum creatinine and ejection fraction alone

撰写SCI论文，

输出LaTeX代码。
```

## AI Debug（调试）才是最重要的能力

真正的科研中：

> 80%的时间在 Debug。

不要害怕报错。

报错其实是正常现象。

例如：

**ModuleNotFoundError**

错误：

```python
ModuleNotFoundError:
No module named 'xgboost'
```

不要问：

```text
为什么运行不了？
```

而应该：

```text
你是一位资深Python工程师。

以下是完整报错：

（粘贴报错）

请：

1.分析原因；

2.指出错误位置；

3.告诉我应该修改哪里；

4.不要直接重写代码。
```

**TensorFlow DLL Error**

错误：

```python
DLL load failed
```

正确提问：

```text
你是一位深度学习工程师。

以下是完整报错：

（粘贴错误）

请分析：

是否为TensorFlow版本问题、

CPU不支持AVX、

还是DLL缺失？

告诉我应该修改哪里。
```

**NameError**

错误：

```python
NameError:
Sequential is not defined
```

正确提问：

```text
请分析：

这是缺少定义、

还是导入错误？

告诉我需要修改哪部分，

不要直接修改代码。
```

##  一定要贴完整报错

错误示范：

```text
代码运行不了了
```

正确示范：

```text
---------------------------------------------------------------------------

ModuleNotFoundError

No module named 'xgboost'

Cell In[44], line 21

from xgboost import XGBClassifier
```

为什么？

因为：

> AI 和医生一样，需要完整病历。

只给一句：

> 我不舒服。

医生也无法诊断。

## 学会让 AI 只修改某一部分

不要：

```text
重新生成全部代码
```

因为：

容易导致前面代码全部变化。

正确方式：

```text
谨记你是智慧医疗领域资深Python工程师，

请只修改 Cell10.3，

不要修改其它 Cell。
```

或者：

```text
请指出需要修改的位置，

不要直接重写代码。
```

这是大型项目开发最常用的方法。![修改代码](./%E6%9C%89%E5%85%B3%E6%88%AA%E5%9B%BE/%E4%BF%AE%E6%94%B9%E4%BB%A3%E7%A0%81%E6%9C%89%E5%85%B3.PNG)

## 学术写作 Prompt

论文写作推荐的prompt（举例）:

```text
你是一位严谨的学术学家。

请按照SCI论文格式撰写：

Introduction

Methods

Results

Discussion

使用LaTeX格式，

模仿Nature Medicine风格。
```

------

引用文献：

```text
请逐段检查，

只添加\cite{}，

不要修改任何原句。
```

------

检查参考文献：

```text
请校核references.bib，

检查：

DOI

卷期页码

BibTeX格式。
```

## AI 绘图 Prompt

生成工作流程图(举例)：

```text
生成一张科技医疗风格流程图：

数据预处理

↓

特征工程

↓

模型训练

↓

模型评价

↓

死亡风险预测

深蓝色科技风，

白色背景，

3D效果。
```

------

生成 Graphical Abstract：

```text
生成SCI论文Graphical Abstract，

包含：

数据输入

机器学习模型

ROC曲线

死亡风险预测

蓝绿色医疗风。
```

## ChatGPT、Claude、Gemini 如何分工？

推荐：

**ChatGPT**

适合：

- Python代码；
- 数据分析；
- LaTeX论文；
- Debug；
- Prompt优化。

**Claude**

适合：

- 长文本；
- SCI论文润色；
- 方法学描述；
- 论文降重。

**Gemini**

适合：

- 图片理解；
- PPT；
- Google生态。

------

最推荐组合：

```text
ChatGPT + Claude
```

基本能够完成整个科研流程。

## AI 不会替代思考

一定要记住：

> AI 可以帮你写代码，但不能帮你做科研。

真正重要的是：

**科学问题**

**临床意义**

**实验设计**

**结果解释**

**创新点**

AI 是助手。

而不是作者。

## 本章小结

学完这一章，你应该掌握：

什么是 Prompt；

如何让 AI 扮演不同角色；

四步 Prompt 模板；

如何利用 AI 完成整个心衰预测项目；

如何高效 Debug；

如何局部修改代码；

如何让 AI 辅助论文写作；

ChatGPT、Claude、Gemini 的分工；

AI 时代最重要的能力：

> **提出正确的问题。**

# 实战案例：心力衰竭死亡风险预测（核心）

## 写在前面

这一章是整本指南中最重要的一章。

因为前面所有内容——

- Python环境搭建
- AI辅助编程
- Prompt技巧
- 机器学习概念
- 工具使用方法

都会在这一章“真正用起来”。

我们将完成一个完整的医学AI科研项目：

> **心力衰竭患者死亡风险预测模型**

你可以把这一章理解为：

> 一次完整的“科研实战演练”。

## 项目我们要解决什么问题？

医学上有一个非常现实的问题：

> 心力衰竭患者，谁更容易发生死亡？

医生通常依赖经验判断，例如：

- 年龄是否很大？
- 射血分数是否很低？
- 肾功能是否异常？

但问题是：

> 人类经验无法同时处理多个变量的复杂关系。

例如：

- 年龄 + 肾功能 + 钠离子 + 是否糖尿病
- 它们之间可能存在复杂交互关系

因此我们需要：

> 用机器学习建立一个“风险预测模型”。

## 数据是什么样的？

我们使用的数据集：

> Heart Failure Clinical Records Dataset

包含：

- 299名患者
- 13个临床特征

**特征包括：**

| 特征                     | 含义       |
| ------------------------ | ---------- |
| age                      | 年龄       |
| anaemia                  | 是否贫血   |
| creatinine_phosphokinase | 心肌酶     |
| diabetes                 | 是否糖尿病 |
| ejection_fraction        | 射血分数   |
| high_blood_pressure      | 高血压     |
| platelets                | 血小板     |
| serum_creatinine         | 肾功能指标 |
| serum_sodium             | 血钠       |
| sex                      | 性别       |
| smoking                  | 是否吸烟   |
| time                     | 随访时间   |
| DEATH_EVENT              | 目标变量   |

**目标变量：**

> DEATH_EVENT（是否死亡）

## 整体科研流程（非常重要）

整个项目流程如下：

```mermaid
flowchart TD
    A[Step 1 数据读取] --> B[Step 2 数据预处理]
    B --> C[Step 3 特征工程]
    C --> D[Step 4 模型训练]
    D --> E[Step 5 模型评估]
    E --> F[Step 6 模型对比]
    F --> G[Step 7 新患者预测]
    G --> H[Step 8 科研论文输出]

```

可以理解为：

> 一条完整的医学AI科研流水线。

## 读取数据（最基础）

```python
import pandas as pd

data = pd.read_csv("./data/heart_failure_clinical_records_dataset.csv")

data.head()
```

你会看到一个标准表格数据。

## 数据预处理（科研最关键）

这一部分决定：

> 模型能不能用。

### 缺失值检查

```python
data.isnull().sum()
```

一般结果：

> 没有缺失值

### 异常值处理（IQR方法）

理解为：

> 去掉“明显不正常的极端值”

```python
Q1 = data.quantile(0.25)
Q3 = data.quantile(0.75)
IQR = Q3 - Q1

data_clean = data[~((data < (Q1 - 1.5 * IQR)) | 
                    (data > (Q3 + 1.5 * IQR))).any(axis=1)]
```

### 标准化

为什么要标准化？

因为：

- 年龄：几十
- 血小板：几万
- 钠：几百

量纲不一样。

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
```

## 划分训练集和测试集

```python
from sklearn.model_selection import train_test_split

X = data.drop("DEATH_EVENT", axis=1)
y = data["DEATH_EVENT"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

理解：

> 80%用于学习，20%用于考试。

## 训练四种模型（核心）

我们训练四个模型：

### Logistic Regression

```python
from sklearn.linear_model import LogisticRegression

lr = LogisticRegression()
lr.fit(X_train, y_train)
```

### Random Forest

```python
from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier()
rf.fit(X_train, y_train)
```

### XGBoost

```python
from xgboost import XGBClassifier

xgb = XGBClassifier()
xgb.fit(X_train, y_train)
```

### MLP神经网络

```python
from sklearn.neural_network import MLPClassifier

mlp = MLPClassifier(hidden_layer_sizes=(32,16))
mlp.fit(X_train, y_train)
```

## 模型评价

我们使用：

- Accuracy
- Precision
- Recall
- F1
- AUC

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
```

##  模型对比（非常关键）

你会得到类似这样的结果：

| 模型    | AUC  |
| ------- | ---- |
| LR      | 0.73 |
| RF      | 0.80 |
| XGBoost | 0.77 |
| MLP     | 0.72 |

------

结论：

> 集成学习模型通常表现更好。

## 新患者预测（临床意义）

这是医学AI最重要的一步：

> 用模型预测真实患者风险。

例如：

```python
new_patient = [[65, 0, 582, 0, 20, 1, 265000, 1.9, 130, 1, 0]]

risk = rf.predict_proba(new_patient)[0][1]

print(risk)
```

输出：

```text
0.78
```

解释：

> 该患者死亡风险为78%

## 医学解释（非常重要）

AI不是只给数字，而是要解释：

例如：

**高风险因素：**

- 年龄大
- 射血分数低
- 肾功能差
- 钠离子低

------

医学意义：

> AI本质是在辅助医生判断风险，而不是替代医生。

## 为什么这个项目是经典医学AI案例？

因为它满足：

**小数据（适合医学）**

 **结构化表格数据**

**可解释性强**

 **可发表论文**

**可扩展到真实临床**

##  这个项目你真正学会了什么？

完成这个项目后，你已经掌握：

**技术层面**

- Python数据分析
- sklearn机器学习
- XGBoost
- MLP神经网络
- 模型评估

**科研层面**

- 数据预处理
- 特征工程
- 模型对比
- 结果解释
- SCI论文基础结构

**AI能力**

- Prompt设计
- AI辅助编程
- AI辅助调试
- AI辅助写作

## 本章总结

这一章的核心只有一句话：

> **你已经用AI完成了一个完整的医学机器学习科研项目。**

# AI辅助科研绘图

## AI生图 vs 代码生成图

在医学科研中，**“AI生成图片”**与**“代码生成图”**是完全不同的两类工具，必须严格区分。

### AI生图（Image Generation）

- 代表工具：DALL·E、Midjourney、Stable Diffusion，NotebookLM
- 输入：自然语言描述（Prompt）
- 输出：**不可计算的视觉图像**

**特点：**
- 更偏“艺术表达”
- 可能出现医学逻辑错误（幻觉）
- 适合封面图、概念图

> 例如：心衰预测系统工作流程图（科技风）

---

### 代码生成图（Scientific Plot）

- 代表工具：Python（matplotlib / seaborn / sklearn）
- 输入：真实数据
- 输出：**可复现的科学图表**

**特点：**
- 基于真实数据
- 可重复、可验证
- 适合科研论文图表

> 例如：ROC曲线、特征重要性图

---

### 核心区别总结

- AI生图：**“看起来像科学”**
- 代码生成图：**“本身就是科学”**

---

##  AI绘图工具介绍

在本项目中常用AI绘图工具包括：

### DALL·E（OpenAI）

- 擅长生成科研概念图
- 支持医学场景描述
- 可生成流程图、结构图

**适用场景：**
- 心衰预测模型流程图
- 医学示意图
- 科研封面图

---

###  Midjourney

- 强视觉表现能力
- 科技风格极强
- 适合论文封面

---

###  NotebookLM（Google）

- 擅长基于文档生成结构图
- 可辅助总结研究流程
- 适合科研整理

---

###  Python绘图工具（对比基准）

- matplotlib
- seaborn
- sklearn.metrics

用于：

- ROC曲线

- 混淆矩阵

- 特征重要性图


## AI生图提示词设计技巧（结合心衰项目）

在本项目“心力衰竭死亡风险预测”中，流程图Prompt设计应遵循以下结构：

---

### 标准Prompt结构

一个高质量AI生图Prompt通常包含：

- 主题（Heart Failure Prediction System）
- 数据流（Data → Model → Prediction）
- 风格（Medical / Tech / 3D）
- 配色（Blue / Cyan / White）
- 组件（Database / AI Model / Output）

---

###  示例Prompt（核心案例）

> 你可以用于生成本项目流程图：

- “A futuristic medical AI workflow diagram for heart failure mortality prediction, including data preprocessing, feature engineering, machine learning models (Logistic Regression, Random Forest, XGBoost, MLP), evaluation metrics (ROC, AUC), blue and cyan color scheme, 3D style, hospital and AI icons, clean white background, high resolution, scientific visualization”

###  Prompt优化技巧

- 加入**“clinical / medical / hospital”**
- 加入**“workflow / pipeline”**
- 明确模型名称（XGBoost等）
- 指定风格（3D / cyber / sci-fi）

---

###  常见错误

- 描述过于模糊（如“make it beautiful”）
- 没有结构信息
- 没有医学语义

## 如何缓解AI生图幻觉问题

AI生图最大问题之一是：**“看起来正确但实际上错误”**

---

###  幻觉表现

- 模型名称错误拼写
- 医学流程顺序错误
- 数据流逻辑错误
- 虚构医学设备

---

###  解决方法（关键）

**方法1：结构锁定**

- 先写流程
- 再生成图

例如：

- 数据输入
- 数据预处理
- 模型训练
- 模型评估

**方法2：禁止自由发挥**

Prompt中加入：

> “strict workflow, no hallucinated components”

**方法3：用代码图校验AI图**

必须进行交叉验证：

- ROC曲线（代码生成）
- 流程图（AI生成）

###  医学科研安全原则

- AI图 ≠ 真实科研结果
- 代码图 ≠ 可视化装饰
- 必须双重验证

---

##  本项目AI绘图成果展示

在本研究中，AI绘图主要用于以下三类成果：

---

### 心衰预测模型工作流程图

包含内容：

- 数据输入（13→11特征）

- 数据清洗

- 特征工程

- 多模型训练

- ROC/AUC评估与死亡风险预测

  

![流程图生成](./%E6%9C%89%E5%85%B3%E6%88%AA%E5%9B%BE/Flowchart%20of%20the%20Workflow%20for%20the%20Heart%20Failure%20Prediction%20Model.png)

###  模型性能可视化图

![](./%E6%9C%89%E5%85%B3%E6%88%AA%E5%9B%BE/roc_curve.png)

来源：

- Logistic Regression
- Random Forest
- XGBoost
- MLP

---

###  特征重要性图 

- ![特征重要](./%E6%9C%89%E5%85%B3%E6%88%AA%E5%9B%BE/feature_importance.png)

###  本项目核心成果总结

- AI生成“结构图”
- Python生成“科学图”
- 二者结合形成完整科研闭环

---

##  本章小结

本章系统说明了：

- **AI生图 vs 科学绘图的本质区别**
- **医疗科研中AI绘图工具链**
- **如何设计高质量Prompt**
- **如何避免AI图像幻觉**
- **本项目真实绘图体系**

最终形成结论：

> **医学科研中，AI负责“想象结构”，代码负责“验证现实”**

#  医疗大模型初体验

---

##  什么是医疗大模型？

在前面的章节中，我们已经完成了**心力衰竭死亡风险预测模型**的构建，从数据清洗、特征工程到机器学习建模。

但你可能会发现一个问题：

> **传统机器学习模型虽然有效，但每一步都需要人工参与。**

而**医疗大模型（Medical Large Language Model, Med-LLM）**的出现，正在改变这一点。

---

### 大模型是什么

你可以把大模型理解为：

> 一个“读过全世界医学书 + 会写代码 + 会分析病历 + 会总结论文”的超级助手。

它可以做到：

- 看懂病历
- 提取医学实体
- 写科研代码
- 解释模型结果
- 辅助论文写作

---

###  医疗大模型 vs 传统机器学习

| 对比项   | 传统机器学习   | 医疗大模型     |
| -------- | -------------- | -------------- |
| 输入     | 结构化表格数据 | 病历/文本/图像 |
| 操作     | 人工特征工程   | 自动理解       |
| 输出     | 预测结果       | 预测 + 解释    |
| 使用难度 | 较高           | 更低           |

---

##  本项目中的大模型应用场景

结合我们之前完成的**心衰预测项目**，大模型可以扩展为以下三个方向：

---

###  病历理解（Clinical Understanding）

输入：

- 心力衰竭临床记录（文本）

输出：

- 年龄
- 射血分数
- 血清肌酐
- 高血压状态

👉 自动转化为结构化数据

---

###  医学实体抽取

例如输入：

> “患者65岁男性，射血分数下降至35%，伴有糖尿病史”

输出：

```json
{
  "age": 65,
  "gender": "男",
  "ejection_fraction": 35,
  "disease_history": ["糖尿病"]
}
```

###  辅助科研分析

大模型可以帮助你：

- 解释 ROC 曲线
- 分析 XGBoost 为什么更好
- 总结实验结果
- 自动写论文 Methods

------

##  一个完整的医疗大模型工作流程

结合本书项目，可以构建如下流程：

------

### 输入数据

- 电子病历（EMR）
- 临床文本
- 检查报告

------

### 大模型处理

- 文本理解
- 医学实体抽取
- 结构化转换

------

### ：机器学习模型

- Logistic Regression
- Random Forest
- XGBoost
- MLP

------

### 风险预测

输出：

- 死亡概率
- 风险等级（低 / 中 / 高）

------

### 医学解释

- 哪些指标最重要
- 为什么模型做出该判断

------

## 医疗大模型的核心能力

医疗大模型通常具备四大能力：

------

### 理解能力（Understanding）

- 读懂病历
- 理解医学术语

------

### 推理能力（Reasoning）

- 预测疾病风险
- 分析因果关系

------

### 生成能力（Generation）

- 写病历总结
- 写论文
- 写代码

------

### 解释能力（Interpretability）

- 解释模型结果
- 说明风险来源

------

## 与本项目的结合方式（重点）

本项目其实可以升级为：

> **“大模型 + 机器学习混合医疗系统”**

------

### 当前项目

- 心衰数据清洗
- IQR异常值处理
- 标准化
- XGBoost模型
- ROC/AUC评估

------

### 升级方向

加入：

- 病历自动解析（LLM）
- 自动特征提取
- 自动生成报告

------

### 6.5.3 最终系统形态

```
病历输入 → 大模型理解 → 特征结构化 → ML模型预测 → 医学解释输出
```

------

## 一个简单的大模型体验示例

假设输入：

> “患者72岁女性，患有高血压和糖尿病，射血分数下降至30%”

------

### 大模型输出可能为：

- 高风险心力衰竭患者
- 建议重点监测肾功能与心功能
- 预测死亡风险较高

------

##  本章小结

本章我们完成了：

- **理解医疗大模型的基本概念**
- **了解其与机器学习的区别**
- **学习其在心衰项目中的扩展方式**
- **构建“AI + ML”的完整医疗智能流程**

------

> **一句话总结：**
>
> 传统机器学习解决“预测问题”，医疗大模型解决“理解 + 预测 + 解释”的问题。

# 附录A 常见报错大全（医疗大模型 + 机器学习实战）

---

##  Python环境类报错

###  ModuleNotFoundError: No module named 'xxx'

**原因：**

- 未安装对应库（如 xgboost、tensorflow）

**解决方法：**

```bash
pip install xgboost
pip install tensorflow
```

### pip install 失败 / 网络错误

**原因：**

- 国内网络限制
- 源不可用

**解决方法：**

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple package_name
```

## 机器学习类报错

### 数据维度不匹配（ValueError）

**现象：**

- X_train 和 y_train 长度不一致

**原因：**

- 数据切分错误
- 特征与标签未同步

**解决方法：**

- 检查 train_test_split

------

###  模型不收敛（ConvergenceWarning）

**原因：**

- Logistic Regression 未标准化
- 学习率不合适

**解决方法：**

```
from sklearn.preprocessing import StandardScaler
```

------

### XGBoost训练失败

**原因：**

- 未安装xgboost
- 版本冲突

------

## 深度学习类报错

### TensorFlow DLL load failed

**原因：**

- 缺少Visual C++运行库
- CPU不支持AVX

**解决方法：**

- 安装 VC++ Redistributable
- 或使用 CPU 兼容版本 TensorFlow

------

### Sequential未定义

**原因：**

- 忘记导入Keras

**解决方法：**

```
from tensorflow.keras.models import Sequential
```

------

### CUDA GPU错误

**原因：**

- GPU驱动不匹配
- CUDA版本不兼容

------

##  数据处理类报错

### NaN值导致模型失败

**原因：**

- 数据未清洗

**解决方法：**

```bash
df.fillna(df.mean(), inplace=True)
```

------

### IQR异常值处理错误

**原因：**

- Q1/Q3计算错误

------

##  医疗数据常见问题

###  时间变量误用（time leakage）

**问题：**

- follow-up time 被当作特征

**解决方法：**

- 必须删除时间变量



###  类别不平衡

**现象：**

- DEATH_EVENT=1样本过少

**解决方法：**

```bash
from imblearn.over_sampling import SMOTE
```

# 附录B Prompt 模板库

------

## 医学实体抽取Prompt

```
请从以下病例文本中提取医学实体，输出JSON格式：
字段包括：年龄、性别、症状、既往史、诊断、治疗
要求：不允许推测，只能提取明确内容
```

------

## 心衰预测建模Prompt

```
请基于心力衰竭临床数据设计机器学习建模方案，包括：
- 数据预处理
- 特征工程
- 模型选择（LR/RF/XGBoost/MLP）
- 评估指标（AUC/F1/Recall）
```

------

## 论文写作Prompt

```
请基于以下实验结果撰写医学论文Results部分：
要求：
- 学术风格
- 英文
- 包含对比分析
```

------

## 模型解释Prompt

```
请解释以下机器学习模型在心衰预测中的结果：
要求：
- 用医学语言解释
- 不使用过于技术化术语
```

------

## ROC分析Prompt

```
请分析ROC曲线结果，并解释AUC值在医学中的意义
```

------

## AI生图Prompt（流程图）

```
A medical AI workflow diagram for heart failure prediction,
including data preprocessing, feature engineering, ML models,
evaluation metrics, blue and cyan theme, 3D scientific style
```

------

##  Prompt使用原则（非常重要）

- 必须**结构化输入**
- 必须提供**上下文**
- 必须限定**输出格式**
- 避免“随便写一下”

------

## 本附录总结

**核心价值**

本附录帮助你解决两件事：

- **解决科研中90%的报错问题**
- **快速构建高质量AI Prompt能力**

------

> **一句话总结：**
>
> 科研效率 = 工具能力 × Prompt能力 × 数据理解能力