import streamlit as st
import pandas as pd

# Set page configurations
st.set_page_config(page_title="Ultimate Millennial UK Pub Quiz", page_icon="🇬🇧", layout="centered")

# App title and description
st.title("🇬🇧 The Ultimate Millennial UK Pub Quiz")
st.write("Tailored for the 30-40 generation. Enter your name, answer the 20 questions, and submit to join the live leaderboard!")

# Initialize the shared leaderboard using Streamlit's experimental shared state
if "leaderboard" not in st.experimental_singleton:
    st.experimental_singleton["leaderboard"] = {}

shared_leaderboard = st.experimental_singleton["leaderboard"]

# Define the 20 questions, choices, and correct answers
quiz_data = [
    {
        "question": "1. Which iconic BBC TV series set in a fictional Bristol school featured characters like Tony, Sid, and Michelle?",
        "options": ["Skins", "Grange Hill", "Waterloo Road", "Teachers"],
        "answer": "Skins"
    },
    {
        "question": "2. What was the name of the digital virtual pet that nearly every British school kid desperately tried to keep alive in the late 1990s?",
        "options": ["Tamagotchi", "Furby", "Poochi", "Digimon"],
        "answer": "Tamagotchi"
    },
    {
        "question": "3. In 1997, which pop group urged us to 'Spice Up Your Life' while topping the UK charts?",
        "options": ["All Saints", "Spice Girls", "Steps", "S Club 7"],
        "answer": "Spice Girls"
    },
    {
        "question": "4. Which legendary UK Saturday night game show featured contestants shouting 'Hold tight!' while riding a giant moving chair?",
        "options": ["The Generation Game", "Don't Forget Your Toothbrush", "SMTV Live", "Noel's House Party"],
        "answer": "Noel's House Party"
    },
    {
        "question": "5. What was the name of the juice-filled plastic bottles with the pull-up sports caps that dominated school lunchboxes in the 2000s?",
        "options": ["Capri-Sun", "Sunny Delight", "Fruit Shoot", "Ribena Carton"],
        "answer": "Fruit Shoot"
    },
    {
        "question": "6. Which iconic UK garage track by DJ Luck & MC Neat reached Number 3 in the UK charts in the year 2000?",
        "options": ["A Little Bit of Luck", "Re-Rewind", "Fill Me In", "Body Groove"],
        "answer": "A Little Bit of Luck"
    },
    {
        "question": "7. What was the name of the primary school music scheme songbook that featured classics like 'One More Step Along the World I Go'?",
        "options": ["Come and Praise", "Songs of Praise", "Singing Together", "Hymns Ancient and Modern"],
        "answer": "Come and Praise"
    },
    {
        "question": "8. Which high-street staple was famous for its 'Pick 'n' Mix' before sadly closing its doors in January 2009?",
        "options": ["BHS", "Woolworths", "C&A", "Our Price"],
        "answer": "Woolworths"
    },
    {
        "question": "9. Which late-night Channel 4 show hosted by Davina McCall changed British reality television forever when it debuted in 2000?",
        "options": ["Big Brother", "The Word", "Eurotrash", "Shipwrecked"],
        "answer": "Big Brother"
    },
    {
        "question": "10. In the hit sitcom 'Gavin & Stacey', what is the name of Nessa's memorable, frequently mentioned ex-partner played by Robert Wilfort?",
        "options": ["Dave Coaches", "Jason", "Gary", "Owain Hughes"],
        "answer": "Jason"
    },
    {
        "question": "11. What was the name of the social networking site dominated by custom HTML backgrounds and 'Top 8' friends before Facebook took over?",
        "options": ["Bebo", "MySpace", "Hi5", "MSN Messenger"],
        "answer": "MySpace"
    },
    {
        "question": "12. Which Indie band told us that 'I Bet You Look Good on the Dancefloor' in their 2005 debut smash hit?",
        "options": ["The Kaiser Chiefs", "The Kooks", "Arctic Monkeys", "Franz Ferdinand"],
        "answer": "Arctic Monkeys"
    },
    {
        "question": "13. What playground toy craze involved collecting, swapping, and throwing heavy plastic or metal discs to flip cardboard tokens?",
        "options": ["Pogs", "Beyblades", "Crazy Bones", "Marbles"],
        "answer": "Pogs"
    },
    {
        "question": "14. Which British comedy series featured characters Mark and Jeremy sharing a flat in Croydon?",
        "options": ["The Inbetweeners", "Peep Show", "Spaced", "The IT Crowd"],
        "answer": "Peep Show"
    },
    {
        "question": "15. What specific flavor of Walkers crisps traditionally comes in a blue packet in the UK, defying the standard colors used by most other brands?",
        "options": ["Salt & Vinegar", "Cheese & Onion", "Ready Salted", "Prawn Cocktail"],
        "answer": "Salt & Vinegar"
    },
    {
        "question": "16. Which legendary British athlete won gold in both the 800m and 1500m events at the 2004 Athens Olympic Games?",
        "options": ["Kelly Holmes", "Paula Radcliffe", "Jessica Ennis", "Denise Lewis"],
        "answer": "Kelly Holmes"
    },
    {
        "question": "17. What was the name of the popular 90s carbonated alcopop that came in a clear bottle and looked exactly like lemonade?",
        "options": ["WKD", "Hooch", "Smirnoff Ice", "Bacardi Breezer"],
        "answer": "Hooch"
    },
    {
        "question": "18. Which UK children's television show featured the terrifying, giant pink and yellow character named Mr Blobby?",
        "options": ["Noel's House Party", "Live & Kicking", "Unzipped", "Ministry of Mayhem"],
        "answer": "Noel's House Party"
    },
    {
        "question": "19. Which British singer-songwriter had a breakout 2000 album titled 'Born to Do It'?",
        "options": ["Craig David", "Daniel Bedingfield", "Lemar", "Taio Cruz"],
        "answer": "Craig David"
    },
    {
        "question": "20. What was the name of the iconic, multi-coloured geometric windbreaker jacket fashion trend that dominated UK streets in the early 90s?",
        "options": ["Shell Suit", "Trackie", "Harrington Jacket", "Mac"],
        "answer": "Shell Suit"
    }
]

# Player Name Input
player_name = st.text_input("Enter your name to start the quiz:", "").strip()

if player_name:
    st.write(f"Good luck, **{player_name}**! Answer the questions below:")
    
    # Render quiz questions dynamically
    user_answers = {}
    for i, item in enumerate(quiz_data):
        st.subheader(item["question"])
        user_answers[i] = st.radio(
            f"Select an answer for Question {i+1}: ", 
            item["options"], 
            key=f"q_{i}", 
            index=None
        )
        st.write("---")
        
    # Submit button
    if st.button("Submit My Score 🏆"):
        # Check if all questions are answered
        if None in user_answers.values():
            st.error("Please answer all 20 questions before submitting!")
        else:
            # Calculate score
            score = 0
            for i, item in enumerate(quiz_data):
                if user_answers[i] == item["answer"]:
                    score += 1
            
            # Save score to shared memory
            shared_leaderboard[player_name] = score
            st.success(f"Quiz complete! You scored **{score}/20**.")
            
            # Celebrate high scores
            if score >= 15:
                st.balloons()

# Sidebar Live Leaderboard
st.sidebar.title("🏆 Live Leaderboard")
if shared_leaderboard:
    # Convert dictionary to sorted dataframe
    leaderboard_df = pd.DataFrame(
        list(shared_leaderboard.items()), 
        columns=["Player Name", "Score (Out of 20)"]
    ).sort_values(by="Score (Out of 20)", ascending=False).reset_index(drop=True)
    
    # Update index to start at 1 for ranking
    leaderboard_df.index = leaderboard_df.index + 1
    st.sidebar.table(leaderboard_df)
else:
    st.sidebar.write("No scores submitted yet. Be the first!")
