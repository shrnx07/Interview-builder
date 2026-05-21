import streamlit as st
import anthropic
from datetime import datetime

st.set_page_config(
    page_title="User Interview Builder",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    /* Typography and base */
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=DM+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #0f0f0f;
        border-right: 1px solid #222;
    }
    section[data-testid="stSidebar"] * {
        color: #e8e8e8 !important;
    }
    section[data-testid="stSidebar"] .stTextArea textarea,
    section[data-testid="stSidebar"] .stTextInput input {
        background: #1a1a1a !important;
        border: 1px solid #333 !important;
        border-radius: 8px !important;
        color: #e8e8e8 !important;
        font-family: 'DM Sans', sans-serif !important;
    }
    section[data-testid="stSidebar"] .stTextArea textarea:focus,
    section[data-testid="stSidebar"] .stTextInput input:focus {
        border-color: #555 !important;
        box-shadow: none !important;
    }
    section[data-testid="stSidebar"] label {
        color: #999 !important;
        font-size: 12px !important;
        font-weight: 500 !important;
        letter-spacing: 0.05em !important;
        text-transform: uppercase !important;
    }
    section[data-testid="stSidebar"] .stSelectbox > div > div {
        background: #1a1a1a !important;
        border: 1px solid #333 !important;
        border-radius: 8px !important;
        color: #e8e8e8 !important;
    }

    /* Hide default Streamlit elements */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 2rem !important; max-width: 860px !important; }

    /* Main content */
    .main-header {
        margin-bottom: 2rem;
        border-bottom: 1px solid #eee;
        padding-bottom: 1.5rem;
    }
    .main-header h1 {
        font-size: 22px;
        font-weight: 600;
        color: #0f0f0f;
        margin: 0 0 4px;
    }
    .main-header p {
        font-size: 14px;
        color: #666;
        margin: 0;
    }

    /* Guide output container */
    .guide-container {
        background: #fff;
        border: 1px solid #e5e5e5;
        border-radius: 12px;
        padding: 2rem 2.5rem;
        margin-top: 1.5rem;
    }
    .guide-meta {
        display: flex;
        gap: 1.5rem;
        margin-bottom: 1.5rem;
        padding-bottom: 1.5rem;
        border-bottom: 1px solid #f0f0f0;
        flex-wrap: wrap;
    }
    .guide-meta-item {
        font-size: 12px;
        color: #999;
        font-weight: 500;
        letter-spacing: 0.04em;
        text-transform: uppercase;
    }
    .guide-meta-item span {
        color: #333;
        font-weight: 600;
        text-transform: none;
        letter-spacing: 0;
    }
    .section-header {
        display: flex;
        align-items: center;
        gap: 10px;
        margin: 2rem 0 0.75rem;
    }
    .section-badge {
        font-size: 11px;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 99px;
        background: #f3f3f3;
        color: #555;
        white-space: nowrap;
    }
    .section-title {
        font-size: 15px;
        font-weight: 600;
        color: #0f0f0f;
    }

    /* Questions */
    .question-block {
        background: #fafafa;
        border: 1px solid #f0f0f0;
        border-left: 3px solid #0f0f0f;
        border-radius: 0 8px 8px 0;
        padding: 10px 14px;
        margin: 8px 0;
        font-size: 14px;
        color: #1a1a1a;
        line-height: 1.6;
    }
    .note-block {
        background: #fffbf0;
        border: 1px solid #f0e8c0;
        border-radius: 8px;
        padding: 10px 14px;
        margin: 8px 0;
        font-size: 13px;
        color: #6b5900;
        line-height: 1.6;
        font-style: italic;
    }

    /* Generate button */
    .stButton button {
        background: #0f0f0f !important;
        color: #fff !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.6rem 1.5rem !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        width: 100% !important;
        transition: opacity 0.15s !important;
        letter-spacing: 0.01em !important;
    }
    .stButton button:hover {
        opacity: 0.85 !important;
    }

    /* Download button */
    .stDownloadButton button {
        background: transparent !important;
        color: #0f0f0f !important;
        border: 1px solid #ddd !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.2rem !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 13px !important;
        font-weight: 500 !important;
        transition: border-color 0.15s !important;
    }
    .stDownloadButton button:hover {
        border-color: #999 !important;
        background: transparent !important;
        color: #0f0f0f !important;
    }

    /* Empty state */
    .empty-state {
        text-align: center;
        padding: 4rem 2rem;
        color: #bbb;
    }
    .empty-state h3 {
        font-size: 16px;
        font-weight: 500;
        color: #999;
        margin: 0 0 8px;
    }
    .empty-state p {
        font-size: 14px;
        margin: 0;
    }

    /* Spinner */
    .stSpinner > div { border-top-color: #0f0f0f !important; }

    /* Streamlit markdown inside our custom containers */
    .guide-container h2 { font-size: 16px; font-weight: 600; margin: 2rem 0 0.5rem; color: #0f0f0f; }
    .guide-container h3 { font-size: 14px; font-weight: 600; margin: 1.25rem 0 0.25rem; color: #333; }
    .guide-container p { font-size: 14px; line-height: 1.7; color: #333; }
    .guide-container ul { font-size: 14px; color: #333; line-height: 1.7; }
    .guide-container blockquote {
        border-left: 3px solid #0f0f0f;
        margin: 0.5rem 0;
        padding: 8px 14px;
        background: #fafafa;
        border-radius: 0 8px 8px 0;
        font-size: 14px;
        color: #1a1a1a;
    }
    .guide-container code {
        background: #fffbf0;
        border: 1px solid #f0e8c0;
        border-radius: 4px;
        padding: 2px 6px;
        font-family: 'DM Mono', monospace;
        font-size: 12px;
        color: #6b5900;
    }

    /* Selectbox */
    div[data-baseweb="select"] {
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)


# ── System prompt ──────────────────────────────────────────────────────────────

SYSTEM_PROMPT = """You are an expert UX researcher specializing in Jobs-to-Be-Done (JTBD) methodology.
Your task is to generate a complete, structured user interview guide that will help a founder or researcher
run a high-quality 1-on-1 user interview.

Your guides are known for:
- Questions that are genuinely open-ended and non-leading
- JTBD framing: focused on what users are trying to accomplish, not what they think of a product
- Concrete timeline and situation probes ("walk me through the last time you...")
- Emotional and contextual depth (stakes, frustration, workarounds)
- Clear moderator guidance on what to listen for

Format your response in clean Markdown. Use this exact structure:

## Screener & Setup
Brief notes on who makes a good interviewee for this research goal. 2-3 qualifying criteria.
Include a short note on recording consent language.

## Opening ({time} min)
*Goal: Build rapport, set expectations, explain the format.*
Then list 3-4 questions using blockquote format:
> Question text here

## Their World: Context & Habits ({time} min)
*Goal: Understand their current workflow, environment, and baseline before your product exists.*
Then list 4-5 questions using blockquote format.
Include `[Moderator note: what to listen for]` in code style after key questions.

## The Job: What They're Trying to Accomplish ({time} min)
*Goal: Surface the underlying goal, the definition of success, and who cares about the outcome.*
Then list 4-5 JTBD-framed questions using blockquote format.

## Struggle & Workarounds ({time} min)
*Goal: Find where the current approach breaks down. Workarounds reveal unmet needs.*
Then list 4-5 questions using blockquote format.
Include `[Moderator note: ...]` after at least 2 questions.

## Closing ({time} min)
*Goal: Wrap up gracefully. Get referrals. Leave the door open.*
Then list 3-4 closing questions using blockquote format.

## Moderator Cheat Sheet
A bulleted list of:
- The 3 most important things to listen for in this interview
- 2-3 universal follow-up probes to use anywhere (e.g. "and then what happened?")
- 1-2 red flags that suggest this might not be the right interviewee

Make every question specific to the product and user type provided. Never use placeholder language like
"[product name]" — weave the actual context into the questions naturally. Questions should feel like
they were written by someone who deeply understands this specific product space."""


# ── API call ───────────────────────────────────────────────────────────────────

def generate_guide(product: str, user_type: str, goal: str, duration: int) -> str:
    timing = {
        30: {"opening": 5, "context": 8, "jtbd": 7, "struggle": 7, "closing": 3},
        45: {"opening": 5, "context": 10, "jtbd": 10, "struggle": 10, "closing": 5},
        60: {"opening": 5, "context": 15, "jtbd": 15, "struggle": 15, "closing": 5},
    }
    t = timing.get(duration, timing[45])

    user_message = f"""Generate a complete user interview guide with these specifics:

**Product:** {product}

**Target user:** {user_type}

**Research goal:** {goal}

**Total interview duration:** {duration} minutes

Time allocation for each section:
- Opening: {t['opening']} min
- Context & habits: {t['context']} min  
- JTBD / core job: {t['jtbd']} min
- Struggle & workarounds: {t['struggle']} min
- Closing: {t['closing']} min

Make the questions feel natural and conversational. Avoid any question that could be answered with
a simple yes or no. Every question should open a door to a story."""

    client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}]
    )
    return message.content[0].text


# ── Sidebar ────────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("### 🎤 Interview Builder")
    st.markdown(
        "<p style='font-size:13px;color:#777;margin-top:-8px;margin-bottom:24px'>"
        "Turn a product description into a full JTBD interview guide.</p>",
        unsafe_allow_html=True
    )

    product = st.text_area(
        "Product description",
        placeholder="e.g. A B2B SaaS tool that helps ops teams automate their vendor invoice reconciliation…",
        height=110,
        help="Describe what the product does and who it's for."
    )

    user_type = st.text_input(
        "Target user type",
        placeholder="e.g. Finance manager at a 50-person startup",
        help="Be specific — the more context, the better the questions."
    )

    goal = st.text_area(
        "Research goal",
        placeholder="e.g. Understand why users stop using the product after their first invoice run…",
        height=90,
        help="What do you most need to learn from this interview?"
    )

    duration = st.selectbox(
        "Interview duration",
        options=[30, 45, 60],
        index=1,
        format_func=lambda x: f"{x} minutes"
    )

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    generate_clicked = st.button("Generate guide ↗", use_container_width=True)
    st.markdown(
        "<p style='font-size:11px;color:#555;text-align:center;margin-top:12px'>"
        "Powered by Claude · Built as a portfolio project</p>",
        unsafe_allow_html=True
    )


# ── Main panel ─────────────────────────────────────────────────────────────────

st.markdown("""
<div class="main-header">
    <h1>User Interview Question Bank Builder</h1>
    <p>Generate a structured, JTBD-style interview guide tailored to your product and research goal.</p>
</div>
""", unsafe_allow_html=True)

if "guide_text" not in st.session_state:
    st.session_state.guide_text = None
if "guide_meta" not in st.session_state:
    st.session_state.guide_meta = {}

if generate_clicked:
    if not product.strip():
        st.error("Please add a product description.")
    elif not user_type.strip():
        st.error("Please specify the target user type.")
    elif not goal.strip():
        st.error("Please describe your research goal.")
    else:
        with st.spinner("Generating your interview guide…"):
            try:
                guide = generate_guide(product, user_type, goal, duration)
                st.session_state.guide_text = guide
                st.session_state.guide_meta = {
                    "user": user_type,
                    "goal": goal,
                    "duration": duration,
                    "generated": datetime.now().strftime("%b %d, %Y")
                }
            except Exception as e:
                st.error(f"Something went wrong: {e}")

if st.session_state.guide_text:
    meta = st.session_state.guide_meta

    col1, col2 = st.columns([6, 1])
    with col2:
        filename = f"interview-guide-{meta['generated'].lower().replace(' ', '-').replace(',', '')}.md"
        st.download_button(
            label="↓ Download",
            data=st.session_state.guide_text,
            file_name=filename,
            mime="text/markdown"
        )

    st.markdown(f"""
    <div class="guide-meta">
        <div class="guide-meta-item">User → <span>{meta['user']}</span></div>
        <div class="guide-meta-item">Duration → <span>{meta['duration']} min</span></div>
        <div class="guide-meta-item">Generated → <span>{meta['generated']}</span></div>
    </div>
    """, unsafe_allow_html=True)

    with st.container():
        st.markdown('<div class="guide-container">', unsafe_allow_html=True)
        st.markdown(st.session_state.guide_text)
        st.markdown('</div>', unsafe_allow_html=True)

else:
    st.markdown("""
    <div class="empty-state">
        <h3>Your interview guide will appear here</h3>
        <p>Fill in the sidebar and hit Generate guide to get started.</p>
    </div>
    """, unsafe_allow_html=True)
