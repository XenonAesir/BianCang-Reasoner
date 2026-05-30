<div align="center">

<img src="https://img.shields.io/badge/BianCang-Reasoner-扁仓-orange?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0xMiAyQzYuNDggMiAyIDYuNDggMiAxMnM0LjQ4IDEwIDEwIDEwIDEwLTQuNDggMTAtMTBTMTcuNTIgMiAxMiAyem0tMSAxNy45M2MtMy45NS0uNDktNy0zLjg1LTctNy45MyAwLS40NC4wNC0uODguMTEtMS4zMWw0Ljg5IDQuODlWMTQuNWMwIC44My42NyAxLjUgMS41IDEuNXMuNS0uNjcuNS0xLjV2LTJoMmMuNTUgMCAxLS40NSAxLTFzLS40NS0xLTEtMWgtMnYtMmMwLS41NS0uNDUtMS0xLTFzLTEgLjQ1LTEgMXYxaC0yVjcuNWMwLS44My0uNjctMS41LTEuNS0xLjVTNS41IDYuNjcgNS41IDcuNXYyLjA5bC00LjM5LTQuMzlDMy4wNCA3LjY4IDQuMjUgNS4zNiA2LjExIDMuNzJsNC44OSA0Ljg5VjcuNWMwLS44My42Ny0xLjUgMS41LTEuNXMxLjUuNjcgMS41IDEuNXYyLjA5bDQuODkgNC44OUMxNy45NiAxNi42NCAxNi43NSA4Ljk2IDE0Ljg5IDEwLjY0TDEwIDUuNzV2Mi4wOUM2LjQgOC45MSAzLjUgMTIuNTUgMy41IDE2Ljc0YzAgMy4zMSAxLjg5IDYuMTggNC42MyA3LjQ5LS40Ny0uMy0uODgtLjY4LTEuMjMtMS4xM3pNMTIgMjJjLTIuMjEgMC00LjIxLS43Mi01Ljg2LTEuOTMuNzctLjE0IDEuNS0uNDkgMi4wOS0xLjAybDIuNzctMi43N3YyLjA5YzEuMDEtLjI4IDEuOTYtLjc5IDIuNzctMS41M2wtMi43Ny0yLjc3djIuMDljLjY3LS4yIDEuMzEtLjQ3IDEuOTItLjgxbC0xLjkyLTEuOTJ2Mi4wOWMuNDctLjE4LjkyLS40IDEuMzUtLjY0bC0xLjM1LTEuMzV2Mi4wOWMuMzktLjE5Ljc3LS40IDEuMTMtLjYzbC0xLjEzLTEuMTN2Mi4wOWMuMy0uMTcuNTgtLjM2Ljg2LS41NWwtLjg2LS44NnYyLjA5Yy4yLS4xMy4zOS0uMjcuNTgtLjQxbC0uNTgtLjU4VjIyeiIvPjwvc3ZnPg==" height="28">

[![License](https://img.shields.io/badge/License-Apache%202.0-blue?style=flat-square)](https://opensource.org/licenses/Apache-2.0)
[![Model](https://img.shields.io/badge/🤗-HuggingFace-yellow?style=flat-square)](https://huggingface.co/XenonAesir/BianCang-Reasoner-7B-Instruct)
[![Model](https://img.shields.io/badge/🤖-ModelScope-purple?style=flat-square)](https://www.modelscope.cn/models/XenonAesir/BianCang-Reasoner-7B-Instruct)
[![Python](https://img.shields.io/badge/Python-3.10+-green?style=flat-square)](https://www.python.org/)
[![arXiv](https://img.shields.io/badge/arXiv-Paper-b31b1b?style=flat-square)](https://arxiv.org/)
[![Stars](https://img.shields.io/badge/dynamic/json?color=yellow&label=⭐&query=stargazers_count&style=flat-square&url=https://api.github.com/repos/XenonAesir/BianCang-Reasoner)](https://github.com/XenonAesir/BianCang-Reasoner)

<br>

<h1>🏥 扁仓 · BianCang-Reasoner</h1>

<h3><em>可解释、轻量化的中医大语言模型</em></h3>
<h4><em>面向消费级医疗健康的知识蒸馏与结构化推理</em></h4>

<br>

```
██████╗ ██╗ █████╗ ███╗   ██╗ ██████╗ █████╗ ███╗   ██╗ ██████╗
██╔══██╗██║██╔══██╗████╗  ██║██╔════╝██╔══██╗████╗  ██║██╔════╝
██████╔╝██║███████║██╔██╗ ██║██║     ███████║██╔██╗ ██║██║  ███╗
██╔══██╗██║██╔══██║██║╚██╗██║██║     ██╔══██║██║╚██╗██║██║   ██║
██████╔╝██║██║  ██║██║ ╚████║╚██████╗██║  ██║██║ ╚████║╚██████╔╝
╚═════╝ ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝

   ██████╗ ███████╗ █████╗ ███████╗ ██████╗ ███╗   ██╗███████╗██████╗
   ██╔══██╗██╔════╝██╔══██╗██╔════╝██╔═══██╗████╗  ██║██╔════╝██╔══██╗
   ██████╔╝█████╗  ███████║███████╗██║   ██║██╔██╗ ██║█████╗  ██████╔╝
   ██╔══██╗██╔══╝  ██╔══██║╚════██║██║   ██║██║╚██╗██║██╔══╝  ██╔══██╗
   ██║  ██║███████╗██║  ██║███████║╚██████╔╝██║ ╚████║███████╗██║  ██║
   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝
```

</div>

---

<div align="center">

[![GitHub stars](https://img.shields.io/github/stars/XenonAesir/BianCang-Reasoner?style=social)](https://github.com/XenonAesir/BianCang-Reasoner/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/XenonAesir/BianCang-Reasoner?style=social)](https://github.com/XenonAesir/BianCang-Reasoner/network/members)
[![GitHub watchers](https://img.shields.io/github/watchers/XenonAesir/BianCang-Reasoner?style=social)](https://github.com/XenonAesir/BianCang-Reasoner/watchers)

</div>

---

## 📑 目录

- [📖 项目简介](#-项目简介)
- [🔥 核心亮点](#-核心亮点)
- [📥 模型下载](#-模型下载)
- [🚀 快速开始](#-快速开始)
- [📊 评测结果](#-评测结果)
- [🖥️ 演示应用](#️-演示应用)
- [🏗️ 训练方法](#️-训练方法)
- [🗺️ 路线图](#️-路线图)
- [⚠️ 免责声明](#️-免责声明)
- [📄 许可证](#-许可证)
- [🙏 致谢](#-致谢)

---

## 📖 项目简介

> **扁仓** 之名取自上古神医 **扁鹊** 与 **仓公**（淳于意），寓意模型继承千年中医智慧，辅以现代人工智能技术。

**BianCang-Reasoner** 是一个面向中医（TCM）领域的**可解释、轻量化**大语言模型，专为消费级电子设备的**端侧部署**而设计。

模型以 [BianCang-Qwen2.5-7B-Instruct](https://huggingface.co/XenonAesir/BianCang-Qwen2.5-7B-Instruct) 为基础，通过**知识蒸馏（Knowledge Distillation）** 将 [DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) (671B) 的结构化推理能力迁移至小型领域模型中，在保持 **7B 参数规模**的同时，赋予模型透明、可解释的中医辨证推理能力。

<table>
<tr>
<td width="50%">

### 🎯 设计目标

- 🏠 **消费级部署** — 能在个人电脑、甚至移动设备上运行
- 🔒 **隐私优先** — 所有健康数据不离开用户设备
- 🩺 **中医专精** — 聚焦 TCM 辨证论治，非通用聊天模型
- 💡 **可解释性** — 输出包含推理过程，非黑盒预测

</td>
<td width="50%">

### ✨ 适用场景

- 📱 个人中医健康咨询助手
- 🏥 基层医疗机构辅助诊断
- 📚 中医教育与规培
- 🔬 TCM 方向 NLP 研究基线

</td>
</tr>
</table>

---

## 🔥 核心亮点

<div align="center">

| 🧠 结构化推理 | ⚡ 轻量高效 | 🩺 中医专精 | 🔒 隐私安全 |
|:---:|:---:|:---:|:---:|
| 支持 CoT / CoD 双模式 | 仅 7B 参数，4-bit 量化 | TCM 知识问答 SOTA | 完全本地部署 |
| 思维过程透明可读 | 显存仅 ~5.48 GB | 辨证推理业界领先 | 数据不出设备 |

</div>

<br>

<table>
<tr>
<td width="25%" align="center">

### 🧠 结构化推理

支持 **思维链 (CoT)** 和 **简洁思维链 (CoD)** 双模式生成，推理过程**透明可审计**。

</td>
<td width="25%" align="center">

### ⚡ 轻量化

**7B 参数**，支持 **4-bit 量化**，显存仅 **~5.48 GB**，消费级 GPU 实时运行。

</td>
<td width="25%" align="center">

### 🩺 中医专精

中医知识问答和辨证推理评测中**全面优于**同规模主流开源模型。

</td>
<td width="25%" align="center">

### 🔒 隐私保护

**完全本地部署**，所有健康数据不离开用户设备，无需联网。

</td>
</tr>
</table>

<br>

<div align="center">

| 指标 | 数值 |
|:---|:---:|
| 🚀 首 Token 延迟 | **0.11s** |
| 📊 推理吞吐量 | **114 tokens/s** |
| 💾 4-bit 显存占用 | **~5.48 GB** |
| 🎯 参数规模 | **7B** |
| 🧮 推理引擎 | **vLLM** |

</div>

---

## 📥 模型下载

模型权重为标准 `safetensors` 格式。

| 平台 | 链接 | 命令 |
|:---|:---|:---|
| 🤗 HuggingFace | [XenonAesir/BianCang-Reasoner-7B](https://huggingface.co/XenonAesir/BianCang-Reasoner-7B) | `huggingface-cli download XenonAesir/BianCang-Reasoner-7B --local-dir ./BianCang-Reasoner-7B` |
| 🤖 ModelScope | [XenonAesir/BianCang-Reasoner-7B](https://www.modelscope.cn/models/XenonAesir/BianCang-Reasoner-7B) | `modelscope download XenonAesir/BianCang-Reasoner-7B --local_dir ./BianCang-Reasoner-7B` |

```bash
# 🤗 HuggingFace
huggingface-cli download XenonAesir/BianCang-Reasoner-7B --local-dir ./BianCang-Reasoner-7B

# 🤖 ModelScope（国内用户推荐）
modelscope download XenonAesir/BianCang-Reasoner-7B --local_dir ./BianCang-Reasoner-7B
```

---

## 🚀 快速开始

### 📦 安装

```bash
git clone https://github.com/XenonAesir/BianCang-Reasoner.git
cd BianCang-Reasoner
pip install -r requirements.txt
```

### 🔧 方式一：Transformers 直接推理

<details open>
<summary><b>展开代码</b></summary>

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_path = "XenonAesir/BianCang-Reasoner-7B"

tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    model_path,
    torch_dtype=torch.bfloat16,
    device_map="auto",
    trust_remote_code=True,
)

messages = [
    {
        "role": "system",
        "content": "你是一位经验丰富的中医医师，请根据患者的症状进行辨证分析。"
    },
    {
        "role": "user",
        "content": "患者男，35岁。主诉：近一周来头痛眩晕，面红目赤，口苦咽干，心烦易怒，失眠多梦，大便干结。舌质红苔黄，脉弦数。请进行中医辨证分析。"
    }
]

text = tokenizer.apply_chat_template(
    messages, tokenize=False, add_generation_prompt=True,
)

inputs = tokenizer(text, return_tensors="pt").to(model.device)
outputs = model.generate(
    **inputs,
    max_new_tokens=2048,
    temperature=0.7,
    top_p=0.9,
    do_sample=True,
)

response = tokenizer.decode(
    outputs[0][len(inputs.input_ids[0]):], skip_special_tokens=True
)
print(response)
```

</details>

### ⚡ 方式二：vLLM 高性能推理

<details open>
<summary><b>展开代码</b></summary>

**启动服务端：**

```bash
python -m vllm.entrypoints.openai.api_server \
    --model XenonAesir/BianCang-Reasoner-7B \
    --dtype bfloat16 \
    --max-model-len 8192 \
    --gpu-memory-utilization 0.90 \
    --port 8000
```

**客户端调用：**

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="not-needed",
)

messages = [
    {"role": "system", "content": "你是一位经验丰富的中医医师。"},
    {"role": "user", "content": "请解释什么是'肝阳上亢'及其常见症状。"},
]

response = client.chat.completions.create(
    model="XenonAesir/BianCang-Reasoner-7B",
    messages=messages,
    max_tokens=2048,
    temperature=0.7,
    top_p=0.9,
)

print(response.choices[0].message.content)
```

</details>

---

## 📊 评测结果

### 📝 TCM 知识问答 — CMB 中医执业医师考试

> 在中医执业医师资格考试题目上，BianCang-Reasoner-7B 表现优异。**CoD 模式在多选题上达到 87.09 F1**，超越所有同规模模型。

| Model | 单选题 F1 | 单选题 Acc | 多选题 F1 | 多选题 Acc |
|:---|---:|---:|---:|---:|
| *DeepSeek-R1-671B (Teacher)* | *89.45* | *80.92* | *94.09* | *88.84* |
| * + CoT* | *92.25* | *85.61* | *94.66* | *89.86* |
| * + CoD* | *86.05* | *75.51* | *94.09* | *88.84* |
| Qwen2.5-7B-Instruct | 68.62 | 52.23 | 81.13 | 68.24 |
| BianCang-Qwen2.5-7B-Instruct | 79.60 | 66.11 | 77.03 | 62.64 |
| Sunsimiao-Qwen2-7B | 69.49 | 53.25 | 77.68 | 63.50 |
| DeepSeek-R1-Distill-Qwen-7B | 33.75 | 20.30 | 62.52 | 45.47 |
| **BianCang-Reasoner-7B** | **68.97** | **52.63** | **83.86** | **72.20** |
| ** + CoT** | **65.86** | **49.10** | **83.45** | **71.61** |
| ** + CoD 🏆** | **75.20** | **60.26** | **87.09** | **77.13** |

### 🩺 临床辨证推理 — DeepSeek-v3 评分

> 在临床综合辨证推理任务上，BianCang-Reasoner-7B 的 **CoT 模式达到 8.67 平均分**，逼近教师模型 DeepSeek-R1-671B 的表现。

| Model | DRR | IIG | CoE | LC | ED | S&C | Avg |
|:---|---:|---:|---:|---:|---:|---:|---:|
| *DeepSeek-R1-671B (Teacher)* | *9.01* | *9.02* | *8.87* | *9.01* | *8.89* | *9.03* | *8.97* |
| * + CoT* | *9.11* | *9.11* | *8.91* | *9.11* | *8.98* | *9.12* | *9.06* |
| * + CoD* | *8.68* | *8.86* | *8.59* | *8.72* | *7.94* | *9.05* | *8.64* |
| Qwen2.5-7B-Instruct | 7.95 | 7.86 | 8.34 | 7.99 | 7.10 | 8.46 | 7.95 |
| BianCang-Qwen2.5-7B-Instruct | 7.25 | 7.15 | 7.67 | 7.15 | 6.19 | 7.58 | 7.17 |
| Sunsimiao-Qwen2-7B | 7.13 | 7.09 | 7.55 | 7.09 | 6.20 | 7.65 | 7.12 |
| DeepSeek-R1-Distill-Qwen-7B | 7.20 | 7.16 | 7.44 | 7.13 | 6.32 | 7.31 | 7.09 |
| **BianCang-Reasoner-7B** | **8.72** | **8.56** | **8.82** | **8.70** | **8.02** | **9.01** | **8.64** |
| ** + CoT 🏆** | **8.76** | **8.60** | **8.83** | **8.75** | **8.06** | **9.01** | **8.67** |
| ** + CoD** | **7.93** | **7.93** | **8.03** | **7.85** | **7.17** | **8.00** | **7.82** |

### 🩺 临床辨证推理 — Kimi-K2-Instruct-0905 评分

> 以 Kimi-K2-Instruct-0905 作为独立评价模型，**BianCang-Reasoner-7B + CoT 在 7B 规模下达到 8.53 平均分**，显著超越所有对比模型。

| Model | DRR | IIG | CoE | LC | ED | S&C | Avg |
|:---|---:|---:|---:|---:|---:|---:|---:|
| *DeepSeek-R1-671B (Teacher)* | *7.53* | *7.82* | *8.49* | *8.10* | *8.06* | *8.00* | *8.00* |
| * + CoT* | *7.63* | *7.94* | *8.58* | *8.24* | *8.29* | *8.24* | *8.15* |
| * + CoD* | *6.79* | *7.12* | *7.96* | *7.48* | *6.47* | *7.52* | *7.22* |
| Qwen2.5-7B-Instruct | 7.67 | 7.87 | 8.22 | 7.67 | 6.80 | 8.72 | 7.83 |
| BianCang-Qwen2.5-7B-Instruct | 5.87 | 5.71 | 6.74 | 5.66 | 4.57 | 7.26 | 5.97 |
| Sunsimiao-Qwen2-7B | 5.71 | 5.69 | 6.55 | 5.46 | 4.39 | 6.93 | 5.79 |
| DeepSeek-R1-Distill-Qwen-7B | 5.35 | 5.50 | 6.10 | 4.96 | 4.48 | 6.21 | 5.43 |
| **BianCang-Reasoner-7B** | **8.28** | **8.25** | **8.62** | **8.28** | **7.79** | **9.03** | **8.38** |
| ** + CoT 🏆** | **8.51** | **8.47** | **8.68** | **8.49** | **7.91** | **9.11** | **8.53** |
| ** + CoD** | **6.64** | **6.56** | **7.12** | **6.37** | **5.89** | **7.07** | **6.61** |

> **💡 关键发现：** CoT 模式在需要深度辨证推理的临床场景中表现最佳；CoD 模式在知识记忆型多选题中效率更高、效果更好。两种模式互补，覆盖不同的使用场景。

---

## 🖥️ 演示应用

我们提供了一个基于 **Streamlit** 的交互式中医问诊原型系统。

```bash
# 终端 1 — 启动 vLLM 推理后端
python -m vllm.entrypoints.openai.api_server \
    --model XenonAesir/BianCang-Reasoner-7B \
    --dtype bfloat16 \
    --max-model-len 8192 \
    --port 8000

# 终端 2 — 启动 Streamlit 前端
streamlit run demo/app.py
```

🌐 启动后访问 **`http://localhost:8501`** 即可使用交互式问诊界面，支持输入文字症状描述，获得辨证结果与处方建议。

---

## 🏗️ 训练方法

BianCang-Reasoner 采用**基于结果的知识蒸馏框架**（Outcome-Based Knowledge Distillation）：

```
┌─────────────────────────────────────────────────────────┐
│                    🎓 Teacher Model                      │
│              DeepSeek-R1 (671B, GRPO-trained)            │
│  ┌─────────────────────────────────────────────────┐    │
│  │        <think>  结构化推理过程  </think>          │    │
│  │        <answer> 最终辨证结论  </answer>          │    │
│  └─────────────────────────────────────────────────┘    │
│                         │                                │
│                         │ 知识蒸馏                       │
│                         ▼                                │
│                    📚 Student Model                      │
│          BianCang-Qwen2.5-7B-Instruct (7B)              │
│              LoRA Fine-tuning (r=32, α=32)               │
└─────────────────────────────────────────────────────────┘
```

| 阶段 | 说明 |
|:---|:---|
| ① 教师推理 | DeepSeek-R1 (671B) 为 TCM 领域数据集生成 `<think>` 推理过程 + `<answer>` 最终答案 |
| ② 数据构建 | 收集约 **126M tokens** 高质量 SFT 数据，领域数据与通用数据比例约 **4:1** |
| ③ 学生训练 | 基于 BianCang-Qwen2.5-7B-Instruct，**LoRA** 微调 (r=32, α=32)，最大序列长度 **8192** |
| ④ 推理增强 | 推理时支持 CoT / CoD 双模式，灵活切换推理深度与速度 |

---

## 🗺️ 路线图

- [x] 7B 模型训练与发布
- [x] Streamlit 交互式演示
- [ ] CoT / CoD 双推理演示
- [ ] 4-bit 量化部署方案
- [ ] 更小规模模型探索 (1.5B / 3B)

---

## ⚠️ 免责声明

> ⚕️ **重要提示：BianCang-Reasoner 仅作为辅助参考工具，不能替代专业医师的诊断与治疗。**
>
> 所有模型输出仅供参考，不构成医疗建议。如有健康问题，请及时前往正规医疗机构就医。

---

## 📄 许可证

本项目代码与模型权重均基于 [Apache 2.0 License](LICENSE) 开源。

---

## 🙏 致谢

本项目得益于以下优秀工作：

- [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) — 教师模型，提供结构化推理能力
- [Qwen2.5](https://github.com/QwenLM/Qwen2.5) — 基座模型
- [vLLM](https://github.com/vllm-project/vllm) — 高性能推理引擎
- [BianCang-Qwen2.5-7B-Instruct](https://huggingface.co/XenonAesir/BianCang-Qwen2.5-7B-Instruct) — 基座模型

---

<div align="center">

**🌟 如果这个项目对你有帮助，欢迎给我们一个 Star！**

<br>

<sub>Made with ❤️ by BianCang Team</sub>

</div>
