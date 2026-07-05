import streamlit as st

# ------------------------------------------------------------------
# TEXT OPERATIONS  (same logic as the original script, but returning
# strings instead of printing, so they can be rendered in the UI)
# ------------------------------------------------------------------

def count_character(text):
    count = sum(1 for i in text if i != " ")
    return f"Total Characters: {count}"


def count_words(text):
    words = text.split(" ")
    return f"Total number of words are {len(words)}"


def find_word(text, word):
    if word in text:
        return f'"{word}" is present in the paragraph.'
    return f'"{word}" is not present in the paragraph.'


def count_word_frequency(text, word):
    words = text.split(" ")
    count = sum(1 for i in words if i == word)
    return f'The word "{word}" appears {count} time(s).'


def replace_word(text, old_word, new_word):
    if old_word in text:
        new_text = text.replace(old_word, new_word)
        return new_text, f'Replaced "{old_word}" with "{new_word}" successfully.'
    return text, "The given word is not present in paragraph."


def remove_word(text, word):
    if word in text:
        new_text = text.replace(word, "")
        return new_text, f'Removed "{word}" successfully.'
    return text, "The given word is not present in paragraph."


def longest_word(text):
    words = text.split(" ")
    longest = words[0]
    for i in words:
        if len(i) > len(longest):
            longest = i
    return f"Longest Word: {longest}"


def shortest_word(text):
    words = text.split(" ")
    shortest = words[0]
    for i in words:
        if len(i) < len(shortest):
            shortest = i
    return f"Shortest Word: {shortest}"


def remove_punctuation(text):
    punctuation = "!@#$%^&*()_-+={[}]}|\\:;'\"<,>.?/"
    return "".join(ch for ch in text if ch not in punctuation)


def count_vowels(text):
    vowels = "AEIOUaeiou"
    count = sum(1 for ch in text if ch in vowels)
    return f"Total vowels: {count}"


def count_consonants(text):
    vowels = "AEIOUaeiou"
    count = sum(1 for ch in text if ch.isalpha() and ch not in vowels)
    return f"Total consonants: {count}"


def reverse_text(text):
    return text[::-1]


def reverse_words(text):
    words = text.split(" ")
    return " ".join(words[::-1])


def upper_case(text):
    return text.upper()


def lower_case(text):
    return text.lower()


def title_case(text):
    return text.title()


def print_every_word(text):
    return "\n".join(text.split(" "))


def duplicate_word(text):
    words = text.split(" ")
    seen = []
    for i in words:
        if i not in seen:
            seen.append(i)
    return ", ".join(seen)


def paragraph_statistics(text):
    characters = sum(1 for ch in text if ch != " ")
    words = text.split()
    total_words = len(words)

    vowel_letters = "AEIOUaeiou"
    vowels = sum(1 for ch in text if ch.isalpha() and ch in vowel_letters)
    consonants = sum(1 for ch in text if ch.isalpha() and ch not in vowel_letters)

    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word

    shortest = words[0]
    for word in words:
        if len(word) < len(shortest):
            shortest = word

    printed, duplicate_words = [], []
    for word in words:
        if word in printed:
            continue
        c = words.count(word)
        if c > 1:
            duplicate_words.append(f"{word} ({c})")
        printed.append(word)

    total_letters = sum(len(word) for word in words)
    average_length = total_letters / total_words if total_words else 0

    dup_display = ", ".join(duplicate_words) if duplicate_words else "None"

    return (
        f"Characters           : {characters}\n"
        f"Words                : {total_words}\n"
        f"Vowels               : {vowels}\n"
        f"Consonants           : {consonants}\n"
        f"Longest Word         : {longest}\n"
        f"Shortest Word        : {shortest}\n"
        f"Duplicate Words      : {dup_display}\n"
        f"Average Word Length  : {round(average_length, 2)}"
    )


# ------------------------------------------------------------------
# OPERATIONS REGISTRY
# ------------------------------------------------------------------

NO_INPUT_OPS = {
    "Count Characters": count_character,
    "Count Words": count_words,
    "Longest Word": longest_word,
    "Shortest Word": shortest_word,
    "Remove Punctuation": remove_punctuation,
    "Count Vowels": count_vowels,
    "Count Consonants": count_consonants,
    "Reverse Text": reverse_text,
    "Reverse Words": reverse_words,
    "Convert to Uppercase": upper_case,
    "Convert to Lowercase": lower_case,
    "Convert to Title Case": title_case,
    "Print Every Word": print_every_word,
    "Remove Duplicate Words": duplicate_word,
    "Paragraph Statistics": paragraph_statistics,
}

ONE_WORD_OPS = ["Find Word", "Count Word Frequency"]
TWO_WORD_OPS = ["Replace Word", "Remove Word"]

ALL_OPS = (
    list(NO_INPUT_OPS.keys()) + ONE_WORD_OPS + TWO_WORD_OPS
)


# ------------------------------------------------------------------
# PAGE CONFIG + GLASS THEME
# ------------------------------------------------------------------

st.set_page_config(page_title="Text Lab", page_icon="🧪", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;600&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at 15% 15%, #26244a 0%, transparent 45%),
                    radial-gradient(circle at 85% 20%, #1c3b45 0%, transparent 40%),
                    linear-gradient(160deg, #0f0c29 0%, #1a1836 45%, #14203a 100%);
        background-attachment: fixed;
    }

    /* Headline */
    .lab-title {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 2.6rem;
        letter-spacing: -0.02em;
        background: linear-gradient(90deg, #7DF9E1 0%, #A78BFA 60%, #F472B6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .lab-subtitle {
        color: rgba(230,230,245,0.55);
        font-size: 0.95rem;
        margin-top: -6px;
        margin-bottom: 1.6rem;
        letter-spacing: 0.02em;
    }

    /* Glass panels: Streamlit bordered containers */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.06) !important;
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        border: 1px solid rgba(255, 255, 255, 0.14) !important;
        border-radius: 18px !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
        padding: 4px;
    }

    /* Section labels inside glass cards */
    .glass-label {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.78rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #7DF9E1;
        margin-bottom: 4px;
    }

    /* Text areas / inputs */
    .stTextArea textarea, .stTextInput input {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.16) !important;
        border-radius: 12px !important;
        color: #EDEDF7 !important;
        font-family: 'JetBrains Mono', monospace;
    }

    /* Selectbox */
    div[data-baseweb="select"] > div {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.16) !important;
        border-radius: 12px !important;
        color: #EDEDF7 !important;
    }

    /* Buttons */
    .stButton button {
        background: linear-gradient(90deg, #5EEAD4, #A78BFA);
        color: #0f0c29;
        font-weight: 600;
        border: none;
        border-radius: 12px;
        padding: 0.5rem 1.4rem;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .stButton button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 18px rgba(94, 234, 212, 0.35);
        color: #0f0c29;
    }

    /* Result readout */
    .readout {
        font-family: 'JetBrains Mono', monospace;
        color: #7DF9E1;
        white-space: pre-wrap;
        font-size: 0.95rem;
        line-height: 1.55;
        border-left: 3px solid #A78BFA;
        padding-left: 14px;
    }

    .current-text {
        font-family: 'JetBrains Mono', monospace;
        color: rgba(237,237,247,0.85);
        white-space: pre-wrap;
        font-size: 0.9rem;
        line-height: 1.5;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "text" not in st.session_state:
    st.session_state.text = "Why you are doing this? Find your purpose of doing this first ok..."
if "result" not in st.session_state:
    st.session_state.result = None

st.markdown('<div class="lab-title">Text Lab</div>', unsafe_allow_html=True)
st.markdown('<div class="lab-subtitle">a small glass bench for dissecting paragraphs</div>', unsafe_allow_html=True)

left, right = st.columns([1, 1.2], gap="large")

with left:
    with st.container(border=True):
        st.markdown('<div class="glass-label">Paragraph</div>', unsafe_allow_html=True)
        st.session_state.text = st.text_area(
            "Paragraph",
            value=st.session_state.text,
            height=140,
            label_visibility="collapsed",
        )

    st.write("")

    with st.container(border=True):
        st.markdown('<div class="glass-label">Operation</div>', unsafe_allow_html=True)
        operation = st.selectbox("Operation", ALL_OPS, label_visibility="collapsed")

        extra_1, extra_2 = None, None
        if operation in ONE_WORD_OPS:
            extra_1 = st.text_input("Word", placeholder="word to look for")
        elif operation in TWO_WORD_OPS:
            extra_1 = st.text_input("Target word", placeholder="word to replace / remove")
            if operation == "Replace Word":
                extra_2 = st.text_input("New word", placeholder="replacement word")

        run = st.button("Run operation", use_container_width=True)

        if run:
            text = st.session_state.text
            if operation in NO_INPUT_OPS:
                st.session_state.result = NO_INPUT_OPS[operation](text)
            elif operation == "Find Word":
                st.session_state.result = find_word(text, extra_1 or "")
            elif operation == "Count Word Frequency":
                st.session_state.result = count_word_frequency(text, extra_1 or "")
            elif operation == "Replace Word":
                new_text, msg = replace_word(text, extra_1 or "", extra_2 or "")
                st.session_state.text = new_text
                st.session_state.result = msg
            elif operation == "Remove Word":
                new_text, msg = remove_word(text, extra_1 or "")
                st.session_state.text = new_text
                st.session_state.result = msg

with right:
    with st.container(border=True):
        st.markdown('<div class="glass-label">Current text</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="current-text">{st.session_state.text}</div>', unsafe_allow_html=True)

    st.write("")

    with st.container(border=True):
        st.markdown('<div class="glass-label">Result</div>', unsafe_allow_html=True)
        if st.session_state.result:
            st.markdown(f'<div class="readout">{st.session_state.result}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="current-text">Run an operation to see output here.</div>', unsafe_allow_html=True)
