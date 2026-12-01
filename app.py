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
        position: relative;
        isolation: isolate;
        background: linear-gradient(135deg, #180a0f 0%, #111111 52%, #303030 100%);
    }
    .stApp > :not(#constellation-canvas) {
        position: relative;
        z-index: 1;
    }
    [data-testid="stHeader"] {
        background: rgba(17, 17, 17, 0.82);
    }
    [data-testid="stAppViewContainer"] {
        color: #f3f4f6;
    }
    [data-testid="stAppViewContainer"] h1,
    [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3,
    [data-testid="stAppViewContainer"] h4,
    [data-testid="stAppViewContainer"] p,
    [data-testid="stAppViewContainer"] b,
    [data-testid="stAppViewContainer"] strong,
    [data-testid="stAppViewContainer"] label,
    [data-testid="stAppViewContainer"] .stMarkdown {
        color: #f3f4f6;
    }
    [data-testid="stAppViewContainer"] hr {
        border-color: #713343;
    }
    .profile-card {
        background: linear-gradient(145deg, #24171a, #4a1723);
        border: 1px solid #713343;
        border-radius: 18px;
        padding: 2rem;
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.42);
    }
    .profile-photo {
        display: block;
        width: 150px;
        height: 150px;
        margin: 0 auto 1rem;
        object-fit: cover;
        border-radius: 50%;
        border: 8px solid #686868;
        outline: 3px solid #87364a;
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.55);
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
        color: #d1d5db;
        margin-bottom: 1.25rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    .info-card {
        height: 100%;
        background: linear-gradient(145deg, #202020, #303030);
        color: #f3f4f6;
        border: 1px solid #555;
        border-top: 4px solid #87364a;
        border-radius: 16px;
        padding: 1.25rem;
        box-shadow: 0 10px 24px rgba(0, 0, 0, 0.32);
    }
    .metric-value {
        color: #d18a9a;
        font-size: 1.55rem;
        font-weight: 800;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111111 0%, #282828 100%);
        border-right: 1px solid #713343;
    }
    [data-testid="stSidebar"] * {
        color: #f3f4f6;
    }
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] textarea,
    [data-baseweb="input"] input,
    [data-baseweb="textarea"] textarea {
        color: #111111 !important;
        background: #d1d5db !important;
        border-color: #87364a !important;
    }
    [data-testid="stSidebar"] input::placeholder,
    [data-testid="stSidebar"] textarea::placeholder {
        color: #4b5563;
    }
    .section-label {
        color: #cbd5e1;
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
        border: 2px solid #686868;
        border-radius: 10px;
        background:
            linear-gradient(rgba(128, 128, 128, 0.08) 1px, transparent 1px),
            linear-gradient(90deg, rgba(128, 128, 128, 0.08) 1px, transparent 1px),
            #232323;
        background-size: 16px 16px;
        box-shadow: inset 0 0 0 5px #3a3a3a, 0 12px 28px rgba(0, 0, 0, 0.38);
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
        background: #101010;
        color: #f8fafc;
        font-family: monospace;
        font-size: 0.72rem;
        font-weight: 900;
        letter-spacing: 0.1em;
        padding: 0 12px;
        border-left: 8px solid #87364a;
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
        box-shadow: inset 0 0 0 2px #87364a;
    }
    .quote-node:hover .quote-popover,
    .quote-node:focus-within .quote-popover {
        opacity: 1;
        visibility: visible;
        transform: translateX(-50%) translateY(0);
    }
    .q1, .q6 { background: #5b1f2c; }
    .q2, .q7 { background: #7a2434; }
    .q3, .q8 { background: #111111; }
    .q4, .q9 { background: #4b4b4b; }
    .q5, .q10 { background: #292929; }
    [data-testid="stContainer"] {
        background: #202020;
        border: 1px solid #5b1f2c;
        border-radius: 16px;
    }
    .stButton button,
    .stLinkButton a,
    .stFormSubmitButton button {
        background: #7a2434;
        color: #ffffff;
        border: 1px solid #a45a69;
    }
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

st.html(
    """
    <script>
    (() => {
        const app = document.querySelector(".stApp");
        if (!app) return;

        document.getElementById("constellation-canvas")?.remove();
        const canvas = document.createElement("canvas");
        canvas.id = "constellation-canvas";
        canvas.setAttribute("aria-hidden", "true");
        canvas.style.cssText =
            "position:fixed;inset:0;width:100vw;height:100vh;z-index:0;pointer-events:none";
        app.appendChild(canvas);

        const context = canvas.getContext("2d");
        const pointer = { x: -1000, y: -1000, active: false };
        let stars = [];
        let width = 0;
        let height = 0;

        function resize() {
            const ratio = Math.min(window.devicePixelRatio || 1, 2);
            width = window.innerWidth;
            height = window.innerHeight;
            canvas.width = width * ratio;
            canvas.height = height * ratio;
            context.setTransform(ratio, 0, 0, ratio, 0, 0);

            const count = Math.min(120, Math.max(50, Math.round(width * height / 14000)));
            stars = Array.from({ length: count }, () => {
                const x = Math.random() * width;
                const y = Math.random() * height;
                return {
                    x,
                    y,
                    targetX: Math.random() * width,
                    targetY: Math.random() * height,
                    nextWander: performance.now() + Math.random() * 5000,
                    vx: 0,
                    vy: 0,
                };
            });
        }

        function draw() {
            const now = performance.now();
            context.clearRect(0, 0, width, height);
            for (const star of stars) {
                if (now >= star.nextWander) {
                    star.targetX = Math.random() * width;
                    star.targetY = Math.random() * height;
                    star.nextWander = now + 5000 + Math.random() * 5000;
                }

                star.vx += (star.targetX - star.x) * 0.00008;
                star.vy += (star.targetY - star.y) * 0.00008;

                const dx = pointer.x - star.x;
                const dy = pointer.y - star.y;
                const distance = Math.hypot(dx, dy);
                const followRadius = 280;
                const followingCursor =
                    pointer.active && distance < followRadius && distance > 0;

                if (followingCursor) {
                    const pull = (1 - distance / followRadius) * 0.006;
                    star.vx += dx * pull;
                    star.vy += dy * pull;
                }

                star.vx *= 0.96;
                star.vy *= 0.96;
                const speed = Math.hypot(star.vx, star.vy);
                if (speed > 1) {
                    star.vx /= speed;
                    star.vy /= speed;
                }
                star.x += star.vx;
                star.y += star.vy;
            }

            for (let i = 0; i < stars.length; i += 1) {
                for (let j = i + 1; j < stars.length; j += 1) {
                    const distance = Math.hypot(
                        stars[i].x - stars[j].x,
                        stars[i].y - stars[j].y
                    );
                    if (distance < 125) {
                        context.beginPath();
                        context.moveTo(stars[i].x, stars[i].y);
                        context.lineTo(stars[j].x, stars[j].y);
                        context.strokeStyle = `rgba(190, 145, 157, ${
                            (1 - distance / 125) * 0.28
                        })`;
                        context.lineWidth = 1;
                        context.stroke();
                    }
                }
            }

            for (const star of stars) {
                context.beginPath();
                context.arc(star.x, star.y, 1.5, 0, Math.PI * 2);
                context.fillStyle = "rgba(224, 218, 220, 0.78)";
                context.fill();
            }

            window.requestAnimationFrame(draw);
        }

        window.addEventListener("pointermove", (event) => {
            pointer.x = event.clientX;
            pointer.y = event.clientY;
            pointer.active = true;
        });
        window.addEventListener("pointerout", (event) => {
            if (!event.relatedTarget) pointer.active = false;
        });
        window.addEventListener("resize", resize);
        resize();
        draw();
    })();
    </script>
    """,
    unsafe_allow_javascript=True,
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
