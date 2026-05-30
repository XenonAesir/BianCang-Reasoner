"""
BianCang-Reasoner Streamlit 演示

启动:
  1. vLLM 后端:
     python -m vllm.entrypoints.openai.api_server \
         --model XenonAesir/BianCang-Reasoner-7B-Instruct \
         --dtype bfloat16 --max-model-len 8192 --port 8000
  2. 前端:
     streamlit run demo/app.py
  3. 浏览器访问 http://localhost:8501
"""

import re
import streamlit as st
from openai import OpenAI

# ============================================================
# 页面配置
# ============================================================
st.set_page_config(
    page_title="扁仓 · BianCang-Reasoner",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# 自定义样式
# ============================================================
st.markdown("""
<style>
    /* 隐藏默认的 Streamlit 装饰 */
    #MainMenu, footer, .stDeployButton { display: none; }

    /* 全局字体 */
    html, body, [class*="css"] {
        font-family: "Inter", "Microsoft YaHei", "PingFang SC", sans-serif;
    }

    /* 主卡片容器 */
    .main-card {
        max-width: 900px;
        margin: 0 auto;
        padding: 2rem 1rem;
    }

    /* 预设按钮样式 */
    .stButton > button {
        border-radius: 10px;
        border: 1px solid #e0d5c1;
        background: #faf7f2;
        color: #5d4e37;
        font-size: 0.88rem;
        padding: 0.5rem 0.8rem;
        transition: all 0.2s;
    }
    .stButton > button:hover {
        border-color: #c9a96e;
        background: #f5efe0;
        color: #3d2e1a;
    }

    /* 主按钮 */
    .stButton > button[kind="primary"] {
        background: #b8956a;
        color: white;
        border: none;
        font-weight: 600;
        letter-spacing: 0.05em;
    }
    .stButton > button[kind="primary"]:hover {
        background: #a07d52;
        color: white;
    }

    /* 输入框 */
    .stTextArea textarea {
        border-radius: 10px;
        border: 1px solid #e0d5c1;
        background: #fefdfb;
        font-size: 0.95rem;
    }
    .stTextArea textarea:focus {
        border-color: #c9a96e;
        box-shadow: 0 0 0 2px rgba(185, 149, 106, 0.15);
    }

    /* 分割线 */
    hr {
        border-color: #e8e0d5;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# 常量
# ============================================================
SYSTEM_COT = (
    "你是一位经验丰富的中医医师，精通中医基础理论、诊断学、方剂学和临床各科。"
    "请先进行详细的中医辨证分析（病机分析 → 八纲辨证 → 脏腑辨证 → 证型判断），"
    "再给出治则治法、推荐方药及调护建议。"
)

SYSTEM_COD = (
    "你是一位经验丰富的中医医师。"
    "请简洁地给出中医辨证结果：证型判断、治则治法、推荐方药。"
    "保持精简但完整。"
)

PRESETS = {
    "肝阳上亢": "患者男，45岁。头痛眩晕，面红目赤，口苦咽干，心烦易怒，失眠多梦，大便干结。舌质红苔黄，脉弦数。请辨证。",
    "脾胃气虚": "患者女，38岁。食欲不振，食后腹胀，神疲乏力，面色萎黄，大便溏薄。舌质淡苔白，脉濡缓。请辨证。",
    "肾阳虚": "患者男，55岁。腰膝酸软冷痛，畏寒肢冷，精神萎靡，夜尿频多。舌质淡胖苔白滑，脉沉迟无力。请辨证。",
    "心脾两虚": "患者女，30岁。心悸怔忡，失眠多梦，头晕健忘，食欲不振，面色萎黄。舌质淡嫩，脉细弱。请辨证。",
    "风寒感冒": "患者男，28岁。恶寒发热，无汗，头痛身痛，鼻塞流清涕，咳嗽痰白。舌质淡红苔薄白，脉浮紧。请辨证。",
}


# ============================================================
# 工具函数
# ============================================================
def parse_response(text: str) -> tuple[str | None, str]:
    """解析模型输出中的 <think> 和 <answer> 标签。"""
    think_match = re.search(r"<think>\s*(.*?)\s*</think>", text, re.DOTALL)
    answer_match = re.search(r"<answer>\s*(.*?)\s*</answer>", text, re.DOTALL)

    if think_match and answer_match:
        return think_match.group(1).strip(), answer_match.group(1).strip()
    if think_match:
        # 有 think 无 answer — 剩余部分作为答案
        remaining = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
        return think_match.group(1).strip(), remaining or None
    # 无结构化标签 — 整体作为答案
    return None, text.strip()


@st.cache_resource
def get_client(base_url: str) -> OpenAI:
    return OpenAI(base_url=base_url, api_key="not-needed")


# ============================================================
# 初始化 session state
# ============================================================
if "history" not in st.session_state:
    st.session_state.history = []  # list of {input, reasoning, answer, mode, time}


# ============================================================
# 侧边栏 — 设置
# ============================================================
with st.sidebar:
    st.markdown("### ⚙️ 设置")

    api_base = st.text_input(
        "API 地址",
        value="http://localhost:8000/v1",
        placeholder="http://localhost:8000/v1",
    )
    model_name = st.text_input(
        "模型名称",
        value="XenonAesir/BianCang-Reasoner-7B-Instruct",
        placeholder="XenonAesir/BianCang-Reasoner-7B-Instruct",
    )

    st.divider()

    reasoning_mode = st.radio(
        "推理模式",
        options=["🧠 CoT 详细辨证", "⚡ CoD 简洁辨证"],
        index=0,
        help="CoT — 完整辨证推理链；CoD — 精简高效输出",
    )

    with st.expander("⚙️ 高级参数"):
        max_tokens = st.slider("Max Tokens", 256, 4096, 2048, step=256)
        temperature = st.slider("Temperature", 0.0, 1.5, 0.7, step=0.05)
        top_p = st.slider("Top-P", 0.0, 1.0, 0.9, step=0.05)

    st.divider()

    if st.button("🗑️ 清空历史", use_container_width=True):
        st.session_state.history = []
        st.rerun()

    st.caption("⚠️ 仅供研究参考，不能替代专业医师诊断。")


# ============================================================
# 主界面 — 头部
# ============================================================
col_title, col_status = st.columns([6, 1])
with col_title:
    st.markdown("""
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:0.25rem;">
      <span style="font-size:2rem;">🏥</span>
      <span style="font-size:1.6rem;font-weight:700;color:#5d4e37;">扁仓 · BianCang-Reasoner</span>
    </div>
    <p style="color:#9b8c7a;font-size:0.9rem;margin-top:-0.25rem;">
      可解释轻量化中医大语言模型 — 输入症状，获得辨证分析
    </p>
    """, unsafe_allow_html=True)

with col_status:
    try:
        client = get_client(api_base)
        client.models.list()
        st.markdown(
            '<div style="display:flex;align-items:center;gap:6px;margin-top:2rem;">'
            '<span style="width:8px;height:8px;border-radius:50%;background:#6b9e4a;display:inline-block;"></span>'
            '<span style="color:#6b9e4a;font-size:0.85rem;">已连接</span></div>',
            unsafe_allow_html=True,
        )
    except Exception:
        st.markdown(
            '<div style="display:flex;align-items:center;gap:6px;margin-top:2rem;">'
            '<span style="width:8px;height:8px;border-radius:50%;background:#c44;display:inline-block;"></span>'
            '<span style="color:#c44;font-size:0.85rem;">未连接</span></div>',
            unsafe_allow_html=True,
        )

st.divider()

# ============================================================
# 快捷病例
# ============================================================
st.markdown(
    '<p style="color:#9b8c7a;font-size:0.8rem;margin-bottom:0.3rem;">📋 快捷病例</p>',
    unsafe_allow_html=True,
)

cols = st.columns(len(PRESETS))
selected_preset = None
for i, (label, _) in enumerate(PRESETS.items()):
    with cols[i]:
        if st.button(label, key=f"preset_{label}", use_container_width=True):
            selected_preset = label

# ============================================================
# 输入区域
# ============================================================
user_input = st.text_area(
    "症状描述",
    value=PRESETS[selected_preset] if selected_preset else "",
    placeholder="请描述患者症状、舌象、脉象等信息，模型将进行中医辨证分析…",
    height=140,
    label_visibility="collapsed",
)

# ============================================================
# 操作按钮
# ============================================================
col_send, col_clear, _ = st.columns([2, 1, 6])
with col_send:
    send = st.button("🔍 开始辨证", type="primary", use_container_width=True)
with col_clear:
    if st.button("✕ 清空", use_container_width=True):
        st.session_state.pop("_last_input", None)
        st.rerun()

# ============================================================
# 调用模型 & 展示结果
# ============================================================
if send:
    text = user_input.strip()
    if not text:
        st.warning("请输入症状描述。")
    else:
        system = SYSTEM_COD if "CoD" in reasoning_mode else SYSTEM_COT
        mode_label = "CoT" if "CoT" in reasoning_mode else "CoD"

        with st.spinner("🩺 正在辨证分析…"):
            try:
                resp = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": system},
                        {"role": "user", "content": text},
                    ],
                    max_tokens=max_tokens if "max_tokens" in dir() else 2048,
                    temperature=temperature if "temperature" in dir() else 0.7,
                    top_p=top_p if "top_p" in dir() else 0.9,
                )
                raw = resp.choices[0].message.content
                reasoning, answer = parse_response(raw)

                # 加入历史
                st.session_state.history.append({
                    "input": text,
                    "reasoning": reasoning,
                    "answer": answer,
                    "mode": mode_label,
                })
            except Exception as e:
                st.error(f"推理失败：{e}")
                st.info("请确认 vLLM 后端已启动，API 地址正确。")
                st.stop()

        # ---- 展示最新结果 ----
        st.divider()
        st.markdown("### 📋 辨证结果")

        if reasoning:
            with st.expander("💭 辨证推理过程", expanded=False):
                st.markdown(reasoning)

        st.markdown(answer or raw)

        # Token 统计
        if resp.usage:
            u = resp.usage
            st.caption(
                f"Prompt: {u.prompt_tokens} tokens ｜ "
                f"Completion: {u.completion_tokens} tokens ｜ "
                f"模式: {mode_label}"
            )


# ============================================================
# 历史记录
# ============================================================
if st.session_state.history:
    st.divider()
    st.markdown("### 🕐 历史记录")

    hist = st.session_state.history
    for idx, item in enumerate(reversed(hist)):
        with st.expander(
            f"{item['mode']} ｜ {item['input'][:40]}…",
            expanded=False,
        ):
            if item["reasoning"]:
                st.markdown("**💭 推理过程**")
                st.markdown(item["reasoning"])
                st.divider()
            st.markdown("**📋 辨证结论**")
            st.markdown(item["answer"])
