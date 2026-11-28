import base64
import math
from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="Princess Marquez | Mechanical Engineer",
    page_icon="⚙",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background:
            linear-gradient(rgba(15, 23, 42, 0.035) 1px, transparent 1px),
            linear-gradient(90deg, rgba(15, 23, 42, 0.035) 1px, transparent 1px),
            #edf1f4;
        background-size: 32px 32px;
    }
    .profile-card {
        background: linear-gradient(145deg, #172033, #2a374b);
        border: 1px solid #334155;
        border-radius: 18px;
        padding: 2rem;
        box-shadow: 0 18px 40px rgba(15, 23, 42, 0.16);
    }
    .profile-photo {
        display: block;
        width: 150px;
        height: 150px;
        margin: 0 auto 1rem;
        object-fit: cover;
        border-radius: 50%;
        border: 8px solid #64748b;
        outline: 3px solid #f97316;
        box-shadow: 0 12px 28px rgba(2, 6, 23, 0.35);
    }
    .name {
        text-align: center;
        color: #f8fafc;
        font-size: 2rem;
        font-weight: 800;
        margin-bottom: 0.2rem;
    }
    .tagline {
        text-align: center;
        color: #cbd5e1;
        margin-bottom: 1.25rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    .info-card {
        height: 100%;
        background: white;
        border: 1px solid #e2e8f0;
        border-top: 4px solid #f97316;
        border-radius: 16px;
        padding: 1.25rem;
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
    }
    .metric-value {
        color: #ea580c;
        font-size: 1.55rem;
        font-weight: 800;
    }
    [data-testid="stSidebar"] {
        background: #f8fafc;
    }
    .section-label {
        color: #475569;
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }
    .quote-wheel {
        position: relative;
        width: 100%;
        min-height: 260px;
        margin: 0.75rem auto 0;
        padding: 48px 14px 14px;
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 8px;
        border: 2px solid #64748b;
        border-radius: 10px;
        background:
            linear-gradient(rgba(71, 85, 105, 0.07) 1px, transparent 1px),
            linear-gradient(90deg, rgba(71, 85, 105, 0.07) 1px, transparent 1px),
            #f8fafc;
        background-size: 16px 16px;
        box-shadow: inset 0 0 0 5px #e2e8f0, 0 12px 28px rgba(15, 23, 42, 0.08);
    }
    .quote-wheel::before {
        content: "REFLECTION MODULE // 10 PARAMETERS";
        position: absolute;
        left: 20px;
        right: 20px;
        top: 12px;
        height: 28px;
        display: flex;
        align-items: center;
        background: #1e293b;
        color: #f8fafc;
        font-family: monospace;
        font-size: 0.72rem;
        font-weight: 900;
        letter-spacing: 0.1em;
        padding: 0 12px;
        border-left: 8px solid #f97316;
    }
    .quote-node {
        position: relative;
        min-width: 0;
        height: 72px;
        border-radius: 6px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-family: monospace;
        font-size: 1.05rem;
        font-weight: 900;
        border: 3px solid rgba(15, 23, 42, 0.18);
        border-bottom: 8px solid rgba(15, 23, 42, 0.24);
        box-shadow: 0 7px 14px rgba(15, 23, 42, 0.12);
        cursor: pointer;
        transition: transform 180ms ease, filter 180ms ease;
    }
    .quote-node::after {
        content: "▶";
        position: absolute;
        right: 8px;
        bottom: 5px;
        font-size: 0.65rem;
        opacity: 0.8;
    }
    .quote-node:hover {
        transform: translateY(-4px);
        filter: saturate(1.12);
        box-shadow: 0 12px 22px rgba(15, 23, 42, 0.22);
        z-index: 10;
    }
    .quote-popover {
        position: absolute;
        top: calc(100% + 8px);
        left: 50%;
        width: min(240px, calc(100vw - 48px));
        transform: translateX(-50%) translateY(6px);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 7px;
        padding: 12px;
        border-radius: 6px;
        background: #0f172a;
        color: #f8fafc;
        font-size: 0.82rem;
        line-height: 1.35;
        text-align: center;
        opacity: 0;
        visibility: hidden;
        pointer-events: auto;
        transition: 180ms ease;
        box-shadow: inset 0 0 0 2px #f97316;
    }
    .quote-node:hover .quote-popover,
    .quote-node:focus-within .quote-popover {
        opacity: 1;
        visibility: visible;
        transform: translateX(-50%) translateY(0);
    }
    .q1 { background: #ef4444; }
    .q2 { background: #f97316; }
    .q3 { background: #eab308; }
    .q4 { background: #22c55e; }
    .q5 { background: #14b8a6; }
    .q6 { background: #06b6d4; }
    .q7 { background: #3b82f6; }
    .q8 { background: #6366f1; }
    .q9 { background: #a855f7; }
    .q10 { background: #ec4899; }
    @media (max-width: 700px) {
        .quote-wheel { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        .quote-wheel::before { font-size: 0.62rem; }
        .quote-node { height: 64px; }
        .quote-popover { width: min(220px, calc(100vw - 48px)); font-size: 0.75rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.title("Engineering Profile")
    name = st.text_input("Name", "Princess Marquez")
    role = st.text_input("Role", "Engineer, joke lng")
    location = st.text_input("Location", "Japan but in Philippines")
    email = st.text_input("Email", "ms.annalyze@gmail.com")
    github = st.text_input("GitHub username", "pmarquez.05")
    bio = st.text_area(
        "Short bio",
        "Mechanical engineering student interested in machine design, thermodynamics, CAD, manufacturing, and practical problem-solving.",
        height=110,
    )
left, right = st.columns([1, 2], gap="large")
profile_photo = base64.b64encode(Path("cess.jpg").read_bytes()).decode("ascii")

with left:
    st.markdown(
        f"""
        <section class="profile-card">
            <img class="profile-photo" src="data:image/jpeg;base64,{profile_photo}" alt="Profile photo">
            <div class="name">{name or "Your Name"}</div>
            <div class="tagline">{role or "Your Role"} · {location or "Location"}</div>
        </section>
        """,
        unsafe_allow_html=True,
    )

with right:
    st.markdown("## Engineering Profile")
    st.markdown(
        f"<div class='info-card'>{bio or 'Add a short description about yourself.'}</div>",
        unsafe_allow_html=True,
    )

    st.markdown("## Core Areas")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            "<div class='info-card'><div class='metric-value'>CAD</div><b>Machine design & drafting</b></div>",
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            "<div class='info-card'><div class='metric-value'>Thermo</div><b>Energy systems</b></div>",
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            "<div class='info-card'><div class='metric-value'>Motion</div><b>Mechanisms & robotics</b></div>",
            unsafe_allow_html=True,
        )

st.markdown("---")
quote_column, calculus_column = st.columns(2, gap="large")
quotes = [
    ("To thine own self be true.", "William Shakespeare"),
    ("Know thyself.", "Socrates"),
    ("Our doubts are traitors.", "William Shakespeare"),
    (
        "The fault, dear Brutus, is not in our stars, but in ourselves.",
        "William Shakespeare",
    ),
    ("Nothing can bring thee peace but thyself.", "Ralph Waldo Emerson"),
    (
        "He who has a why to live can bear almost any how.",
        "Friedrich Nietzsche",
    ),
    ("To be, or not to be, that is the question.", "William Shakespeare"),
    (
        "There is nothing either good or bad, but thinking makes it so.",
        "William Shakespeare",
    ),
    ("The soul becomes dyed with the colour of its thoughts.", "Marcus Aurelius"),
    (
        "Waste no more time arguing what a good man should be. Be one.",
        "Marcus Aurelius",
    ),
]
quote_boxes = []
for index, (quote, author) in enumerate(quotes, start=1):
    quote_boxes.append(
        f'<div class="quote-node q{index}" tabindex="0">{index}'
        f'<div class="quote-popover">“{quote}”<br><b>— {author}</b></div>'
        "</div>"
    )

with quote_column:
    st.markdown("## Quotes")
    st.markdown(
        f"""
        <div class="section-label">Hover over a color to reveal a guiding thought</div>
        <section class="quote-wheel" aria-label="Interactive quotes about knowing yourself">
            {''.join(quote_boxes)}
        </section>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")
calculus_questions = [
    (
        "Differentiate, then evaluate at x = 2.",
        r"f(x) = x^3 - 4x + 1 \qquad \text{Find } f'(2)",
        8,
        (r"f'(x) = 3x^2 - 4", r"f'(2) = 3(2)^2 - 4 = 8"),
    ),
    (
        "Differentiate, then evaluate at x = 1.",
        r"f(x) = 2x^2 + 3x \qquad \text{Find } f'(1)",
        7,
        (r"f'(x) = 4x + 3", r"f'(1) = 4(1) + 3 = 7"),
    ),
    (
        "Differentiate, then evaluate at x = 0 (in radians).",
        r"f(x) = \sin x \qquad \text{Find } f'(0)",
        1,
        (r"f'(x) = \cos x", r"f'(0) = \cos 0 = 1"),
    ),
    (
        "Differentiate, then evaluate at x = 0.",
        r"f(x) = e^x \qquad \text{Find } f'(0)",
        1,
        (r"f'(x) = e^x", r"f'(0) = e^0 = 1"),
    ),
    (
        "Differentiate, then evaluate at x = -1.",
        r"f(x) = x^4 \qquad \text{Find } f'(-1)",
        -4,
        (r"f'(x) = 4x^3", r"f'(-1) = 4(-1)^3 = -4"),
    ),
    (
        "Differentiate, then evaluate at x = 0 (in radians).",
        r"f(x) = \cos x \qquad \text{Find } f'(0)",
        0,
        (r"f'(x) = -\sin x", r"f'(0) = -\sin 0 = 0"),
    ),
    (
        "Evaluate the definite integral.",
        r"\int_0^2 (3x^2 - 1)\,dx",
        6,
        (r"\int (3x^2 - 1)\,dx = x^3 - x", r"[x^3 - x]_0^2 = 6"),
    ),
    (
        "Evaluate the definite integral.",
        r"\int_0^1 2x\,dx",
        1,
        (r"\int 2x\,dx = x^2", r"[x^2]_0^1 = 1"),
    ),
    (
        "Differentiate, then evaluate at x = e. Give a decimal answer.",
        r"f(x) = \ln x \qquad \text{Find } f'(e)",
        1 / math.e,
        (r"f'(x) = \frac{1}{x}", r"f'(e) = \frac{1}{e} \approx 0.367879"),
    ),
    (
        "Differentiate, then evaluate at x = -2.",
        r"f(x) = 3x^2 - 2x + 7 \qquad \text{Find } f'(-2)",
        -14,
        (r"f'(x) = 6x - 2", r"f'(-2) = 6(-2) - 2 = -14"),
    ),
]

st.session_state.setdefault("calculus_question_index", 0)
st.session_state.setdefault("calculus_attempts", 0)
st.session_state.setdefault("show_calculus_solution", False)
st.session_state.setdefault("calculus_answered", False)
st.session_state.setdefault("calculus_feedback", "")

with calculus_column:
    with st.container(border=True):
        st.markdown("## Calculus Challenge")
        question_index = st.session_state.calculus_question_index
        st.progress(
            question_index / len(calculus_questions),
            text=f"Question {min(question_index + 1, len(calculus_questions))} "
            f"of {len(calculus_questions)}",
        )

        if question_index >= len(calculus_questions):
            st.success("All 10 calculus questions completed. Great work!")
            if st.button("Restart quiz", key="restart_calculus_quiz"):
                st.session_state.calculus_question_index = 0
                st.session_state.calculus_attempts = 0
                st.session_state.show_calculus_solution = False
                st.session_state.calculus_answered = False
                st.session_state.calculus_feedback = ""
                st.rerun()
        else:
            prompt, equation, correct_answer, solution = calculus_questions[question_index]
            st.write(prompt)
            st.latex(equation)

            with st.form(f"calculus_challenge_form_{question_index}"):
                answer = st.text_input(
                    "Your numeric answer",
                    placeholder="Enter your answer",
                    key=f"calculus_answer_{question_index}",
                )
                submitted = st.form_submit_button("Check answer")

            if submitted:
                if not answer.strip():
                    st.session_state.calculus_feedback = "Enter an answer before checking."
                else:
                    try:
                        numeric_answer = float(answer.strip())
                    except ValueError:
                        numeric_answer = None

                    if numeric_answer is not None and math.isclose(
                        numeric_answer, correct_answer, rel_tol=0, abs_tol=1e-8
                    ):
                        st.session_state.calculus_answered = True
                        st.session_state.calculus_feedback = "Correct! You can continue."
                    else:
                        st.session_state.calculus_attempts += 1
                        st.session_state.calculus_feedback = (
                            f"Not quite. Incorrect attempts: "
                            f"{st.session_state.calculus_attempts}."
                        )

            if st.session_state.calculus_feedback:
                if st.session_state.calculus_answered:
                    st.success(st.session_state.calculus_feedback)
                elif st.session_state.calculus_attempts >= 3:
                    st.warning(st.session_state.calculus_feedback)
                else:
                    st.info(st.session_state.calculus_feedback)

            if st.session_state.calculus_attempts >= 3:
                st.caption("Missed this one three times? You can reveal the solution.")
                if st.button("Show solution", key=f"show_solution_{question_index}"):
                    st.session_state.show_calculus_solution = True

            if st.session_state.show_calculus_solution:
                st.markdown("**Worked solution**")
                for step in solution:
                    st.latex(step)

            if st.session_state.calculus_answered and st.button(
                "Next question", key=f"next_question_{question_index}"
            ):
                st.session_state.calculus_question_index += 1
                st.session_state.calculus_attempts = 0
                st.session_state.show_calculus_solution = False
                st.session_state.calculus_answered = False
                st.session_state.calculus_feedback = ""
                st.rerun()

        if st.button("Reset quiz", key="reset_calculus_quiz"):
            st.session_state.calculus_question_index = 0
            st.session_state.calculus_attempts = 0
            st.session_state.show_calculus_solution = False
            st.session_state.calculus_answered = False
            st.session_state.calculus_feedback = ""
            st.rerun()

st.markdown("---")
contact_left, contact_right = st.columns([3, 1])
with contact_left:
    st.markdown("### Get in touch")
    st.write(email)
with contact_right:
    st.link_button(
        "View GitHub",
        f"https://github.com/{github.strip().replace('@', '')}",
        use_container_width=True,
    )
