import streamlit as st

st.set_page_config(page_title="Cris Carbo | My Profile", page_icon="⚙️")

st.title("Hi, I'm Cris! 👋")
st.caption("Future Mechanical Engineer  •  Bookworm  •  Gamer")

col1, col2 = st.columns([1, 1.4])

with col1:
    st.image("profile.jpg", use_container_width=True)

with col2:
    st.header("Christian P. Carbo")
    st.write("🎓 **BS Mechanical Engineering**, 2nd Year")
    st.write("🏫 **NEMSU Bislig**")
    st.write("🎂 **20 years old**")
    st.write("📛 Call me **CRIS** for short")

st.divider()

st.subheader("About Me")
st.write(
    "Some people look at a machine and see metal. I look at it and wonder "
    "how it works, and how I can make it work better. I'm a mechanical "
    "engineering student at NEMSU Bislig, learning how gears, forces, and "
    "big ideas fit together, one problem set at a time."
)
st.write(
    "When I'm not solving equations, you'll find me lost in a good book or "
    "leveling up in a game. Both teach me the same lesson: every challenge "
    "has a strategy, and every level can be beaten."
)

st.subheader("What I Love")
c1, c2, c3 = st.columns(3)
c1.info("📚 **Reading**\n\nNew worlds, one page at a time")
c2.info("🎮 **Gaming**\n\nStrategy, teamwork, and fun")
c3.info("⚙️ **Engineering**\n\nTurning ideas into machines")

st.subheader("My Goal")
st.success("To become an engineer who builds things that make life easier for others.")

if st.button("Say hi to Cris! 👋"):
    st.balloons()
    st.write("Thanks for stopping by! 😄")