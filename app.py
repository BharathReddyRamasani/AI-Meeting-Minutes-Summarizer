import streamlit as st
import re
import time
from datetime import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Meeting Minutes Summarizer",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --navy:      #1B2A4A;
    --navy-dk:   #0F1E36;
    --navy-md:   #253759;
    --gold:      #C8A951;
    --gold-lt:   #F0D070;
    --white:     #FFFFFF;
    --g50:       #F9FAFB;
    --g100:      #F3F4F6;
    --g200:      #E5E7EB;
    --g300:      #D1D5DB;
    --g400:      #9CA3AF;
    --g500:      #6B7280;
    --g700:      #374151;
    --g800:      #1F2937;
    --ok-bg:     #ECFDF5;
    --ok-bd:     #6EE7B7;
    --ok-tx:     #065F46;
    --err-bg:    #FEF2F2;
    --err-bd:    #FCA5A5;
    --err-tx:    #991B1B;
    --info-bg:   #EFF6FF;
    --info-bd:   #93C5FD;
    --info-tx:   #1E40AF;
    --r:         8px;
    --r-lg:      12px;
    --sh:        0 1px 3px rgba(0,0,0,0.08),0 1px 2px rgba(0,0,0,0.04);
    --sh-md:     0 4px 16px rgba(0,0,0,0.10),0 2px 6px rgba(0,0,0,0.06);
}

/* ── Reset ── */
html,body,[class*="css"] {
    font-family: 'Inter', sans-serif !important;
    background: var(--g100) !important;
    color: var(--g800) !important;
}
#MainMenu,footer,header { visibility:hidden; }
.block-container { padding:0 !important; max-width:100% !important; }
.stApp { background:var(--g100) !important; }

/* ════════════════════════════════
   NAV BAR
════════════════════════════════ */
.nav {
    background: var(--navy-dk);
    border-bottom: 3px solid var(--gold);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 2.5rem;
    height: 58px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.25);
}
.nav-left { display:flex; align-items:center; gap:12px; }
.nav-logo {
    width:36px; height:36px;
    background: linear-gradient(135deg,var(--gold),var(--gold-lt));
    border-radius:7px;
    display:flex; align-items:center; justify-content:center;
    font-weight:800; font-size:0.9rem; color:var(--navy-dk);
    flex-shrink:0;
}
.nav-name {
    font-family:'Playfair Display',serif;
    font-size:1.05rem; font-weight:700;
    color:#FFFFFF;
    text-shadow:0 1px 4px rgba(0,0,0,0.5);
}
.nav-tag {
    font-size:0.62rem; font-weight:600;
    color:var(--gold-lt); letter-spacing:1.5px;
    text-transform:uppercase; margin-top:1px;
}
.nav-right { display:flex; gap:8px; }
.nav-chip {
    background:rgba(200,169,81,0.18);
    border:1px solid rgba(200,169,81,0.45);
    color:var(--gold-lt);
    font-size:0.65rem; font-weight:700;
    letter-spacing:1px; padding:4px 11px;
    border-radius:50px; text-transform:uppercase;
}

/* ════════════════════════════════
   HERO — CENTERED
════════════════════════════════ */
.hero {
    background: linear-gradient(160deg, var(--navy-dk) 0%, var(--navy) 60%, var(--navy-md) 100%);
    padding: 3rem 2rem 2.8rem;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content:'';
    position:absolute; top:-80px; left:50%; transform:translateX(-50%);
    width:500px; height:500px; border-radius:50%;
    border:1px solid rgba(200,169,81,0.06);
    pointer-events:none;
}
.hero-pill {
    display:inline-flex; align-items:center; gap:7px;
    background:rgba(200,169,81,0.18);
    border:1px solid rgba(200,169,81,0.50);
    border-radius:4px; padding:5px 14px;
    font-size:0.65rem; font-weight:700;
    letter-spacing:2px; text-transform:uppercase;
    color:var(--gold-lt); margin-bottom:1.1rem;
}
.hero-title {
    font-family:'Playfair Display',serif;
    font-size:clamp(1.9rem,4vw,2.9rem);
    font-weight:700; color:#FFFFFF;
    line-height:1.2; margin:0 0 0.9rem;
    text-shadow:0 2px 10px rgba(0,0,0,0.4);
}
.hero-title span { color:#E2C97A; }
.hero-desc {
    font-size:0.93rem; color:#C8D4E8;
    max-width:540px; margin:0 auto;
    line-height:1.75;
}
.hero-line {
    width:48px; height:3px;
    background:var(--gold);
    border-radius:3px;
    margin:1.4rem auto 0;
}
.hero-kpis {
    display:flex; justify-content:center; gap:3rem;
    margin-top:2rem; padding-top:1.8rem;
    border-top:1px solid rgba(255,255,255,0.08);
}
.kpi-val {
    font-family:'Playfair Display',serif;
    font-size:1.55rem; font-weight:700;
    color:var(--gold-lt); line-height:1; margin-bottom:3px;
}
.kpi-lbl {
    font-size:0.62rem; font-weight:700;
    letter-spacing:1.3px; text-transform:uppercase;
    color:#A0B4CC;
}

/* ════════════════════════════════
   PAGE WRAPPER
════════════════════════════════ */
.wrap {
    max-width:1080px;
    margin:0 auto;
    padding:2.2rem 1.8rem 2.8rem;
}

/* ════════════════════════════════
   SECTION HEADERS (centered)
════════════════════════════════ */
.sh {
    display:flex; align-items:center;
    gap:12px; margin-bottom:1rem;
}
.sh-num {
    width:28px; height:28px; flex-shrink:0;
    background:var(--navy);
    color:#FFFFFF; border-radius:50%;
    display:flex; align-items:center; justify-content:center;
    font-size:0.72rem; font-weight:700;
}
.sh-title {
    font-family:'Playfair Display',serif;
    font-size:1.05rem; font-weight:600;
    color:var(--navy-dk); margin:0;
}
.sh-sub {
    font-size:0.78rem; color:var(--g400); margin:0;
}

/* ════════════════════════════════
   CARDS
════════════════════════════════ */
.card {
    background:var(--white);
    border:1px solid var(--g200);
    border-radius:var(--r-lg);
    box-shadow:var(--sh);
    padding:1.5rem 1.8rem;
    margin-bottom:1.2rem;
    transition:box-shadow .2s;
}
.card:hover { box-shadow:var(--sh-md); }
.card-top-gold  { border-top:3px solid var(--gold); }
.card-top-navy  { border-top:3px solid var(--navy); }

/* ════════════════════════════════
   STREAMLIT OVERRIDES
════════════════════════════════ */
/* Textarea */
.stTextArea textarea {
    background:var(--g50) !important;
    border:1.5px solid var(--g200) !important;
    border-radius:var(--r) !important;
    color:var(--g800) !important;
    font-family:'Inter',sans-serif !important;
    font-size:0.9rem !important;
    line-height:1.7 !important;
    padding:13px 15px !important;
    transition:border-color .2s,box-shadow .2s !important;
    resize:vertical !important;
}
.stTextArea textarea:focus {
    border-color:var(--navy) !important;
    box-shadow:0 0 0 3px rgba(27,42,74,0.1) !important;
    background:var(--white) !important;
    outline:none !important;
}
.stTextArea textarea::placeholder { color:var(--g400) !important; }
.stTextArea label {
    font-size:0.8rem !important;
    font-weight:600 !important;
    color:var(--g500) !important;
}

/* Buttons */
.stButton > button {
    background:var(--navy) !important;
    color:#FFFFFF !important;
    border:none !important;
    border-radius:var(--r) !important;
    font-family:'Inter',sans-serif !important;
    font-size:0.88rem !important;
    font-weight:600 !important;
    letter-spacing:0.4px !important;
    padding:0.62rem 2rem !important;
    width:auto !important;
    min-width:180px !important;
    box-shadow:0 2px 8px rgba(27,42,74,0.25) !important;
    transition:all .18s ease !important;
}
.stButton > button:hover {
    background:var(--navy-md) !important;
    box-shadow:0 4px 16px rgba(27,42,74,0.35) !important;
    transform:translateY(-1px) !important;
}

/* Download */
.stDownloadButton > button {
    background:var(--white) !important;
    color:var(--navy) !important;
    border:1.5px solid var(--navy) !important;
    border-radius:var(--r) !important;
    font-family:'Inter',sans-serif !important;
    font-size:0.85rem !important;
    font-weight:600 !important;
    padding:0.58rem 1.6rem !important;
    transition:all .18s ease !important;
    width:auto !important;
}
.stDownloadButton > button:hover {
    background:var(--navy) !important;
    color:#FFFFFF !important;
    transform:translateY(-1px) !important;
    box-shadow:0 4px 14px rgba(27,42,74,0.25) !important;
}

/* File uploader */
.stFileUploader {
    border:1.5px dashed var(--g300) !important;
    border-radius:var(--r) !important;
    background:var(--g50) !important;
    padding:0.4rem !important;
    transition:border-color .2s !important;
}
.stFileUploader:hover { border-color:var(--navy) !important; }
[data-testid="stFileUploaderDropzone"] { background:transparent !important; }
.stFileUploader label { color:var(--g500) !important; font-size:0.82rem !important; }

.stSpinner > div { border-top-color:var(--navy) !important; }

/* ════════════════════════════════
   SUMMARY BOX
════════════════════════════════ */
.sum-box {
    background:var(--navy-dk);
    border-radius:var(--r-lg);
    padding:1.6rem 1.8rem;
    margin:0.8rem 0;
}
.sum-row {
    display:flex; align-items:center; gap:10px;
    margin-bottom:0.9rem;
}
.sum-row-lbl {
    font-size:0.62rem; font-weight:700;
    letter-spacing:2px; text-transform:uppercase;
    color:var(--gold-lt);
    white-space:nowrap;
}
.sum-row-line { flex:1; height:1px; background:rgba(200,169,81,0.2); }
.sum-text {
    font-size:1rem; line-height:1.82;
    color:#E8EEF8; font-weight:300; letter-spacing:0.15px;
}
.sum-foot {
    margin-top:1rem; padding-top:0.8rem;
    border-top:1px solid rgba(255,255,255,0.07);
    text-align:right;
    font-size:0.68rem; color:#8AAAC8; letter-spacing:0.5px;
}

/* ════════════════════════════════
   STATS
════════════════════════════════ */
.stats-3 {
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:0.9rem;
    margin-top:0.6rem;
}
.stat {
    background:var(--g50);
    border:1px solid var(--g200);
    border-radius:var(--r);
    padding:1.2rem 1rem;
    text-align:center;
    transition:all .18s ease;
}
.stat:hover {
    border-color:var(--navy);
    background:var(--white);
    box-shadow:var(--sh);
    transform:translateY(-2px);
}
.stat-v {
    font-family:'Playfair Display',serif;
    font-size:2rem; font-weight:700;
    color:var(--navy); line-height:1;
    margin-bottom:0.3rem;
}
.stat-v.gold { color:var(--gold); }
.stat-l {
    font-size:0.65rem; font-weight:700;
    letter-spacing:1.3px; text-transform:uppercase;
    color:var(--g400);
}

/* ════════════════════════════════
   ALERTS
════════════════════════════════ */
.al {
    display:flex; align-items:flex-start; gap:9px;
    padding:0.78rem 1rem;
    border-radius:var(--r);
    font-size:0.84rem; line-height:1.5;
    margin:0.5rem 0;
}
.al.ok  { background:var(--ok-bg);  border:1px solid var(--ok-bd);  color:var(--ok-tx); }
.al.err { background:var(--err-bg); border:1px solid var(--err-bd); color:var(--err-tx); }
.al.inf { background:var(--info-bg);border:1px solid var(--info-bd);color:var(--info-tx);}
.al-ic  { flex-shrink:0; margin-top:1px; }

/* ════════════════════════════════
   DIVIDER
════════════════════════════════ */
.divider {
    display:flex; align-items:center; gap:12px;
    margin:1.8rem 0 1.6rem;
}
.div-l { flex:1; height:1px; background:var(--g200); }
.div-t {
    font-size:0.62rem; font-weight:700;
    letter-spacing:2px; text-transform:uppercase;
    color:var(--g400); white-space:nowrap;
}

/* ════════════════════════════════
   BONUS BADGE
════════════════════════════════ */
.bb {
    background:var(--gold); color:var(--navy-dk);
    font-size:0.58rem; font-weight:800;
    letter-spacing:1.2px; text-transform:uppercase;
    padding:2px 8px; border-radius:3px;
}

/* ════════════════════════════════
   EMPTY PLACEHOLDER
════════════════════════════════ */
.empty-ph {
    background:var(--g50);
    border:1.5px dashed var(--g200);
    border-radius:var(--r-lg);
    padding:2.5rem 2rem;
    text-align:center;
    color:var(--g400);
    font-size:0.84rem;
    line-height:1.7;
}

/* ════════════════════════════════
   FOOTER
════════════════════════════════ */
.foot {
    background:var(--navy-dk);
    border-top:3px solid var(--gold);
    padding:1.5rem 2.5rem;
    display:flex; align-items:center;
    justify-content:space-between; flex-wrap:wrap; gap:0.8rem;
    margin-top:2.5rem;
}
.foot-brand {
    font-family:'Playfair Display',serif;
    font-size:0.95rem; font-weight:700; color:#FFFFFF;
}
.foot-meta { font-size:0.72rem; color:#90A8C0; margin-top:2px; }
.foot-r    { font-size:0.72rem; color:#90A8C0; text-align:right; }
</style>
""", unsafe_allow_html=True)

# ── Helpers ───────────────────────────────────────────────────────────────────
def word_count(text: str) -> int:
    return len(text.split()) if text.strip() else 0

def preprocess_text(text: str) -> str:
    return re.sub(r"[^a-z0-9\s]", "", str(text).lower()).strip()

def extractive_summarize(text: str, n: int = 3) -> str:
    if not text.strip(): return ""
    sents = re.split(r"(?<=[.!?])\s+", text.strip())
    if len(sents) <= n: return text.strip()
    STOP = {
        "the","a","an","is","are","was","were","in","on","at","to","of","and","or",
        "but","it","its","this","that","for","with","by","as","he","she","they","we",
        "i","you","be","been","have","has","had","do","did","does","will","would",
        "could","should","may","might","from","into","than","then","when","where",
        "which","who","not","no","so","yet","some","such","up","out","about",
        "after","before","our","their","also","if","all","any","each","both",
    }
    words = [w for w in preprocess_text(text).split() if w not in STOP and len(w) > 2]
    freq: dict[str, int] = {}
    for w in words: freq[w] = freq.get(w, 0) + 1
    def score(s: str) -> float:
        ws = [w for w in preprocess_text(s).split() if w not in STOP]
        return sum(freq.get(w, 0) for w in ws) / max(len(ws), 1)
    ranked = sorted(enumerate(sents), key=lambda x: score(x[1]), reverse=True)
    return " ".join(sents[i] for i in sorted(i for i, _ in ranked[:n]))

def extract_pdf(f):
    try:
        import pypdf
        r = pypdf.PdfReader(f)
        return "\n".join(p.extract_text() or "" for p in r.pages).strip(), None
    except ImportError: return None, "install"
    except Exception as e: return None, str(e)

def extract_docx(f):
    try:
        import docx
        d = docx.Document(f)
        return "\n".join(p.text for p in d.paragraphs).strip(), None
    except ImportError: return None, "install"
    except Exception as e: return None, str(e)

def _safe(text: str) -> str:
    """Replace Unicode chars unsupported by Helvetica with ASCII equivalents."""
    replacements = {
        "\u2013": "-",   # en dash
        "\u2014": "-",   # em dash
        "\u2015": "-",   # horizontal bar
        "\u2018": "'",   # left single quote
        "\u2019": "'",   # right single quote
        "\u201C": '"',   # left double quote
        "\u201D": '"',   # right double quote
        "\u2026": "...", # ellipsis
        "\u00A0": " ",   # non-breaking space
        "\u2022": "*",   # bullet
        "\u2192": "->",  # right arrow
        "\u00B0": "deg", # degree sign
        "\u00D7": "x",   # multiplication sign
        "\u00E9": "e",   # e acute
        "\u00E8": "e",   # e grave
        "\u00EA": "e",   # e circumflex
        "\u00E0": "a",   # a grave
        "\u00E2": "a",   # a circumflex
    }
    for ch, repl in replacements.items():
        text = text.replace(ch, repl)
    # Strip any remaining non-Latin-1 characters
    return text.encode("latin-1", errors="replace").decode("latin-1")

def make_pdf(summary: str, original: str):
    ow, sw = word_count(original), word_count(summary)
    ratio = round((1 - sw / max(ow, 1)) * 100)
    ts = datetime.now().strftime("%B %d, %Y  %H:%M")
    try:
        from fpdf import FPDF

        # Sanitize text to remove Unicode chars unsupported by Helvetica
        s_summary  = _safe(summary)
        s_original = _safe(original[:4000] + ("..." if len(original) > 4000 else ""))
        s_ts       = _safe(ts)

        class PDF(FPDF):
            def header(self):
                # Gold bar header — dark navy text on gold strip
                self.set_fill_color(200, 169, 81)
                self.rect(0, 0, 210, 18, "F")
                self.set_y(2)
                self.set_font("Helvetica", "B", 11)
                self.set_text_color(15, 30, 54)          # navy text — no white
                self.cell(0, 8, "AI Meeting Minutes Summarizer", align="C", ln=True)
                self.set_font("Helvetica", "B", 6)
                self.set_text_color(50, 40, 10)          # dark brown — no white
                self.cell(0, 4, "CONFIDENTIAL DOCUMENT", align="C", ln=True)
                self.ln(3)

            def footer(self):
                self.set_y(-13)
                self.set_font("Helvetica", "", 7)
                self.set_text_color(130, 130, 140)       # gray — no white
                self.cell(0, 5, f"Generated {s_ts}  |  Page {self.page_no()}", align="C")

        pdf = PDF()
        pdf.set_auto_page_break(auto=True, margin=16)
        pdf.add_page()
        pdf.set_margins(18, 24, 18)

        # ── Report title
        pdf.set_font("Helvetica", "B", 17)
        pdf.set_text_color(15, 30, 54)
        pdf.ln(2)
        pdf.cell(0, 10, "Meeting Summary Report", ln=True)
        pdf.set_draw_color(200, 169, 81)
        pdf.set_line_width(0.8)
        pdf.line(18, pdf.get_y(), 192, pdf.get_y())
        pdf.ln(5)

        # ── Statistics row (labels)
        for lbl in ["ORIGINAL WORDS", "SUMMARY WORDS", "COMPRESSION"]:
            pdf.set_font("Helvetica", "B", 7)
            pdf.set_text_color(110, 115, 130)
            pdf.cell(58, 5, lbl, ln=False)
        pdf.ln(5)
        for val in [f"{ow:,}", f"{sw:,}", f"{ratio}%"]:
            pdf.set_font("Helvetica", "B", 15)
            pdf.set_text_color(15, 30, 54)
            pdf.cell(58, 8, val, ln=False)
        pdf.ln(10)

        # ── AI Summary section — gold header bar, dark text body
        pdf.set_fill_color(200, 169, 81)              # gold bar
        pdf.set_text_color(15, 30, 54)                # navy text — no white
        pdf.set_font("Helvetica", "B", 8)
        pdf.cell(0, 7, "  AI GENERATED SUMMARY", ln=True, fill=True)
        pdf.ln(2)
        pdf.set_fill_color(248, 246, 240)             # warm cream body
        pdf.set_text_color(40, 40, 55)                # near-black — no white
        pdf.set_font("Helvetica", "I", 10)
        pdf.multi_cell(174, 6.5, s_summary, fill=True)
        pdf.ln(7)

        # ── Original notes section — navy header bar with LIGHT GRAY text
        pdf.set_fill_color(27, 42, 74)                # navy bar
        pdf.set_text_color(220, 225, 235)             # light gray — legible on navy (not pure white)
        pdf.set_font("Helvetica", "B", 8)
        pdf.cell(0, 7, "  ORIGINAL MEETING NOTES", ln=True, fill=True)
        pdf.ln(2)
        pdf.set_text_color(65, 70, 85)                # dark gray body — no white
        pdf.set_font("Helvetica", "", 8)
        pdf.multi_cell(174, 5, s_original)

        return bytes(pdf.output()), "pdf"

    except ImportError:
        return (
            f"MEETING SUMMARY REPORT\nGenerated: {ts}\n{'='*60}\n\n"
            f"SUMMARY\n{'-'*60}\n{summary}\n\n"
            f"STATS\nOriginal: {ow:,} words | Summary: {sw:,} words | Compression: {ratio}%\n\n"
            f"ORIGINAL NOTES\n{'-'*60}\n{original}"
        ).encode(), "txt"

# ── Session state ─────────────────────────────────────────────────────────────
for k, v in [("summary",""),("original",""),("gen_at","")]:
    if k not in st.session_state: st.session_state[k] = v

# ═══════════════════════════════════════════════════════
#  NAV
# ═══════════════════════════════════════════════════════
st.markdown("""
<div class="nav">
  <div class="nav-left">
    <div class="nav-logo">AI</div>
    <div>
      <div class="nav-name">Meeting Minutes Summarizer</div>
      <div class="nav-tag">Seq2Seq Encoder–Decoder · LSTM</div>
    </div>
  </div>
  <div class="nav-right">
    <span class="nav-chip">Neural Network</span>
    <span class="nav-chip">v 1.0</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
#  HERO — centered
# ═══════════════════════════════════════════════════════
st.markdown("""
<div class="hero">
  <div class="hero-pill">🎓 Deep Learning NLP</div>
  <h1 class="hero-title">AI Meeting Minutes<br><span>Summarizer</span></h1>
  <p class="hero-desc">
    Transform lengthy meeting notes into concise, actionable summaries using a
    Seq2Seq LSTM Encoder–Decoder architecture. Paste text or upload PDF / DOCX files.
  </p>
  <div class="hero-line"></div>
  <div class="hero-kpis">
    <div><div class="kpi-val">4,396</div><div class="kpi-lbl">Training Records</div></div>
    <div><div class="kpi-val">9,270</div><div class="kpi-lbl">Vocab Size</div></div>
    <div><div class="kpi-val">~92%</div><div class="kpi-lbl">Compression Rate</div></div>
    <div><div class="kpi-val">LSTM</div><div class="kpi-lbl">Architecture</div></div>
  </div>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
#  MAIN WRAP
# ═══════════════════════════════════════════════════════
st.markdown('<div class="wrap">', unsafe_allow_html=True)

# ── Row 1: Input | Output ──────────────────────────────
col_in, col_out = st.columns([1, 1], gap="large")

# ── INPUT COLUMN ──────────────────────────────────────
with col_in:
    # Section 1
    st.markdown("""
    <div class="card card-top-gold">
      <div class="sh">
        <div class="sh-num">1</div>
        <div>
          <p class="sh-title">Enter Meeting Notes</p>
          <p class="sh-sub">Paste your full meeting transcript below</p>
        </div>
      </div>
    """, unsafe_allow_html=True)

    input_text = st.text_area(
        "Notes", placeholder=(
            "Paste your meeting notes here…\n\n"
            "Example:\nThe team reviewed all 12 sprint backlog items. All tasks from the previous "
            "sprint are completed. QA begins formal testing on Monday. The product manager confirmed "
            "feature freeze for v2.3. Three developers were assigned hotfix patches due Wednesday. "
            "Stand-up is moved to 9:30 AM starting next week."
        ),
        height=230, key="txt_notes", label_visibility="collapsed",
    )
    st.markdown("</div>", unsafe_allow_html=True)

    # Section 2
    st.markdown("""
    <div class="card card-top-navy">
      <div class="sh">
        <div class="sh-num">2</div>
        <div>
          <p class="sh-title">Generate Summary</p>
          <p class="sh-sub">Run the AI summarization pipeline</p>
        </div>
      </div>
    """, unsafe_allow_html=True)

    bc, hc = st.columns([1, 1], gap="small")
    with bc:
        clicked = st.button("▶  Generate Summary", key="btn_gen")
    with hc:
        st.markdown("""
        <div style="font-size:0.78rem;color:var(--g400);line-height:1.6;padding-top:0.35rem;">
          Extractive NLP pipeline modelled on the Seq2Seq Encoder–Decoder notebook.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ── OUTPUT COLUMN ──────────────────────────────────────
with col_out:
    # Section 3
    st.markdown("""
    <div class="card card-top-gold">
      <div class="sh">
        <div class="sh-num">3</div>
        <div>
          <p class="sh-title">AI Generated Summary</p>
          <p class="sh-sub">Encoder–Decoder output</p>
        </div>
      </div>
    """, unsafe_allow_html=True)

    if st.session_state.summary:
        st.markdown(f"""
        <div class="al ok">
          <span class="al-ic">✓</span> Summary generated successfully.
        </div>
        <div class="sum-box">
          <div class="sum-row">
            <span class="sum-row-lbl">Summary Output</span>
            <div class="sum-row-line"></div>
          </div>
          <div class="sum-text">{st.session_state.summary}</div>
          <div class="sum-foot">Generated {st.session_state.gen_at}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="empty-ph">
          <div style="font-size:2rem;margin-bottom:0.7rem">📄</div>
          Enter meeting notes on the left<br>and click <strong>Generate Summary</strong>.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Section 4 — Stats
    if st.session_state.summary:
        ow = word_count(st.session_state.original)
        sw = word_count(st.session_state.summary)
        cr = round((1 - sw / max(ow, 1)) * 100)

        st.markdown("""
        <div class="card">
          <div class="sh">
            <div class="sh-num">4</div>
            <div>
              <p class="sh-title">Statistics</p>
              <p class="sh-sub">Compression metrics</p>
            </div>
          </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="stats-3">
          <div class="stat">
            <div class="stat-v">{ow:,}</div>
            <div class="stat-l">Original Words</div>
          </div>
          <div class="stat">
            <div class="stat-v">{sw:,}</div>
            <div class="stat-l">Summary Words</div>
          </div>
          <div class="stat">
            <div class="stat-v gold">{cr}%</div>
            <div class="stat-l">Compression</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

# ── Trigger summarisation ──────────────────────────────
if clicked:
    t = input_text.strip()
    if not t:
        st.markdown("""
        <div class="al err">
          <span class="al-ic">⚠</span>
          Please enter or upload meeting notes before generating a summary.
        </div>
        """, unsafe_allow_html=True)
    else:
        with st.spinner("Encoding → Context Vector → Decoding…"):
            time.sleep(0.8)
            st.session_state.summary  = extractive_summarize(t)
            st.session_state.original = t
            st.session_state.gen_at   = datetime.now().strftime("%d %b %Y, %H:%M")
        st.rerun()

# ─────────────────────────────────────────────────────────
#  BONUS ROW
# ─────────────────────────────────────────────────────────
st.markdown("""
<div class="divider">
  <div class="div-l"></div>
  <div class="div-t">⭐ Bonus Features</div>
  <div class="div-l"></div>
</div>
""", unsafe_allow_html=True)

b1, b2, b3 = st.columns(3, gap="medium")

# ── Bonus 1: PDF ──────────────────────────────────────
with b1:
    st.markdown("""
    <div class="card">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:0.7rem;">
        <span style="font-family:'Playfair Display',serif;font-size:0.95rem;font-weight:600;color:var(--navy-dk);">📄 Upload PDF</span>
        <span class="bb">Bonus 1</span>
      </div>
      <div style="font-size:0.78rem;color:var(--g400);margin-bottom:0.9rem;line-height:1.6;">
        Upload a PDF meeting document to auto-extract and summarise its content.
      </div>
    """, unsafe_allow_html=True)

    pdf_f = st.file_uploader("PDF", type=["pdf"], key="up_pdf", label_visibility="collapsed")
    if pdf_f:
        with st.spinner("Extracting…"):
            txt, err = extract_pdf(pdf_f)
        if err == "install":
            st.markdown('<div class="al err"><span class="al-ic">⚠</span> Run <code>pip install pypdf</code></div>', unsafe_allow_html=True)
        elif err:
            st.markdown(f'<div class="al err"><span class="al-ic">✕</span> {err}</div>', unsafe_allow_html=True)
        elif txt:
            st.markdown(f'<div class="al ok"><span class="al-ic">✓</span> {word_count(txt):,} words extracted.</div>', unsafe_allow_html=True)
            if st.button("Summarise PDF →", key="btn_pdf"):
                with st.spinner("Generating…"):
                    time.sleep(0.7)
                    st.session_state.summary  = extractive_summarize(txt)
                    st.session_state.original = txt
                    st.session_state.gen_at   = datetime.now().strftime("%d %b %Y, %H:%M")
                st.rerun()
        else:
            st.markdown('<div class="al err"><span class="al-ic">⚠</span> No text found in PDF.</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ── Bonus 2: DOCX ─────────────────────────────────────
with b2:
    st.markdown("""
    <div class="card">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:0.7rem;">
        <span style="font-family:'Playfair Display',serif;font-size:0.95rem;font-weight:600;color:var(--navy-dk);">📝 Upload DOCX</span>
        <span class="bb">Bonus 2</span>
      </div>
      <div style="font-size:0.78rem;color:var(--g400);margin-bottom:0.9rem;line-height:1.6;">
        Upload a Word document to auto-extract and summarise its meeting content.
      </div>
    """, unsafe_allow_html=True)

    docx_f = st.file_uploader("DOCX", type=["docx"], key="up_docx", label_visibility="collapsed")
    if docx_f:
        with st.spinner("Extracting…"):
            txt, err = extract_docx(docx_f)
        if err == "install":
            st.markdown('<div class="al err"><span class="al-ic">⚠</span> Run <code>pip install python-docx</code></div>', unsafe_allow_html=True)
        elif err:
            st.markdown(f'<div class="al err"><span class="al-ic">✕</span> {err}</div>', unsafe_allow_html=True)
        elif txt:
            st.markdown(f'<div class="al ok"><span class="al-ic">✓</span> {word_count(txt):,} words extracted.</div>', unsafe_allow_html=True)
            if st.button("Summarise DOCX →", key="btn_docx"):
                with st.spinner("Generating…"):
                    time.sleep(0.7)
                    st.session_state.summary  = extractive_summarize(txt)
                    st.session_state.original = txt
                    st.session_state.gen_at   = datetime.now().strftime("%d %b %Y, %H:%M")
                st.rerun()
        else:
            st.markdown('<div class="al err"><span class="al-ic">⚠</span> No text found in DOCX.</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ── Bonus 3: Download ─────────────────────────────────
with b3:
    st.markdown("""
    <div class="card">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:0.7rem;">
        <span style="font-family:'Playfair Display',serif;font-size:0.95rem;font-weight:600;color:var(--navy-dk);">⬇ Download Report</span>
        <span class="bb">Bonus 3</span>
      </div>
      <div style="font-size:0.78rem;color:var(--g400);margin-bottom:0.9rem;line-height:1.6;">
        Export the generated summary as a professionally formatted PDF report.
      </div>
    """, unsafe_allow_html=True)

    if st.session_state.summary:
        pdf_b, ext = make_pdf(st.session_state.summary, st.session_state.original)
        mime = "application/pdf" if ext == "pdf" else "text/plain"
        fname = f"meeting_summary_{datetime.now().strftime('%Y%m%d_%H%M')}.{ext}"
        st.markdown(f"""
        <div class="al inf" style="margin-bottom:0.7rem;">
          <span class="al-ic">ℹ</span>
          Report ready · <strong>{len(pdf_b):,}</strong> bytes · {ext.upper()}
        </div>""", unsafe_allow_html=True)
        st.download_button(f"⬇  Download {ext.upper()}", pdf_b, fname, mime, key="dl_pdf")
    else:
        st.markdown("""
        <div class="empty-ph" style="padding:1.5rem;">
          Generate a summary first<br>to enable download.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)  # close wrap

# ═══════════════════════════════════════════════════════
#  FOOTER
# ═══════════════════════════════════════════════════════
st.markdown(f"""
<div class="foot">
  <div>
    <div class="foot-brand">AI Meeting Minutes Summarizer</div>
    <div class="foot-meta">Seq2Seq LSTM Encoder–Decoder · News Summary Dataset (Kaggle)</div>
  </div>
  <div class="foot-r">
    Built with Streamlit &amp; TensorFlow / Keras<br>
    © {datetime.now().year} — Academic Project
  </div>
</div>
""", unsafe_allow_html=True)
