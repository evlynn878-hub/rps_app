import streamlit as st
import random

# Initialize session state
if "wins" not in st.session_state:
    st.session_state.wins = 0

if "losses" not in st.session_state:
    st.session_state.losses = 0

if "user_move" not in st.session_state:#if user_moves becomes true the bot plays its turn
    st.session_state.user_move = None

st.title("Rock Paper Scissors")

# Three buttons
col1, col2, col3 = st.columns(3)

if col1.button("Rock"):
    st.session_state.user_move = "Rock"

if col2.button("Paper"):
    st.session_state.user_move = "Paper"

if col3.button("Scissors"):
    st.session_state.user_move = "Scissors"

# Play the game
if st.session_state.user_move:#if user_move is true like"rock","paper" it runs the following commands or it skips if none
    user_move = st.session_state.user_move
    bot_move = random.choice(["Rock", "Paper", "Scissors"])

    st.write(f"You picked **{user_move}**")
    st.write(f"Computer picked **{bot_move}**")

    if user_move == bot_move:
        st.info("It's a tie!")

    elif (
        (user_move == "Rock" and bot_move == "Scissors")
        or (user_move == "Paper" and bot_move == "Rock")
        or (user_move == "Scissors" and bot_move == "Paper")
    ):
        st.session_state.wins += 1
        st.success("You win!")

    else:
        st.session_state.losses += 1
        st.error("The computer wins!")

    st.session_state.user_move = None

# Scoreboard
st.metric(
    "Scoreboard (Wins - Losses)",
    f"{st.session_state.wins} - {st.session_state.losses}"
)