import streamlit as st
import time

# ===================== CONFIG =====================
st.set_page_config(
    page_title="A Small Surprise 💖",
    page_icon="💌",
    layout="centered"
)

# ===================== STATE =====================
if "page" not in st.session_state:
    st.session_state.page = "home"

if "no_count" not in st.session_state:
    st.session_state.no_count = 0

if "surprise_step" not in st.session_state:
    st.session_state.surprise_step = 0

# ===================== HOME =====================
if st.session_state.page == "home":
    st.title("Oka suprise vundhi chusthava?")
    st.subheader("Pedha kastapadakule, Kindha vunna button ni press cheyi chalu")
    st.write("")

    if st.button("💖", use_container_width=True):
        st.session_state.page = "intro"
        st.rerun()

# ===================== INTRO (NO LETTER, JUST PLAY) =====================
elif st.session_state.page == "intro":
    st.title("Supriseeeeeeee...... 😂")
    st.subheader("Ahaaa.....Antha easy ga ichestha anukunava yenti 😈")
    st.write("")

    # ----- SURPRISE BUTTON SEQUENCE -----
    if st.session_state.surprise_step == 0:
        if st.button("Sarle e button press cheyi 😏✨", use_container_width=True):
            st.session_state.surprise_step = 1
            st.rerun()

    elif st.session_state.surprise_step == 1:
        cols = st.columns([1, 2, 1])
        with cols[2]:
            if st.button("Heheheee aa button kadhu, Press this 😗😗😗"):
                st.session_state.surprise_step = 2
                st.rerun()

    elif st.session_state.surprise_step == 2:
        cols = st.columns([2, 1, 2])
        with cols[0]:
            if st.button("Buhahahaaaa, yedavaku idhe last one 🤭🤭🤭"):
                st.session_state.page = "question"
                st.session_state.surprise_step = 0
                st.rerun()

# ===================== QUESTION =====================
elif st.session_state.page == "question":
    st.title("💌 Will you be my Valentine?")
    st.write("")

    # ---- BEFORE NO IS CLICKED TWICE ----
    if st.session_state.no_count < 2:
        col1, col2 = st.columns(2)

        with col1:
            if st.button("Yes 💖", use_container_width=True):
                st.session_state.page = "capture"
                st.rerun()

        with col2:
            if st.button("Dhammu vunte No chepu 🙂", use_container_width=True):
                st.session_state.no_count += 1
                st.rerun()

        if st.session_state.no_count == 1:
            st.info("Yenti aaa... 😤, inko sari press cheyi chudham 😤")

    # ---- AFTER NO CLICKED TWICE ----
    else:
        st.error("Baneeeee.... niku inka aa option ledhu 😈")
        st.caption("You’re stuck with me now. Rendu sarlu press chesavu ga....")
        st.caption("Vundhi aa niku vundhi..... 😈☠😈")
        st.caption("Inka niku vunna option okatey le")
        st.write("")

        # YES BUTTON CENTERED
        center = st.columns([1, 2, 1])[1]
        with center:
            if st.button("Yes 💖", use_container_width=True):
                st.session_state.page = "capture"
                st.rerun()

# ===================== CAPTURE =====================
elif st.session_state.page == "capture":
    st.title("📸Cheeeseeeeee...... 😳")
    st.subheader("Caught you on Camera....... Contract ipoyindhi.......")
    st.subheader("That moment’s saved right here.")
    st.write("")
    st.write("Hint: Yemo mi vadini convince chesthe niku inko suprise ivachu yemo 😗🤔")
    st.write("Chusuko mari 😉")

    st.toast("Saved 💖")

    if st.button("Start over 🔄", use_container_width=True):
        st.session_state.page = "home"
        st.session_state.no_count = 0
        st.session_state.surprise_step = 0
        st.rerun()
