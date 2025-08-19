🔮 AI Astrologer

This is a simple demo app I built using Streamlit. The idea is to take basic birth details (Name, Date, Time, Place) and give a quick astrology reading. On top of that, the app also lets the user ask one free-text question and get a rule-based reply.

✨ What it does

Collects user details: name, date of birth, time, place

Finds the Zodiac Sign from the date of birth

Calculates a Life Path Number using numerology

Shows a short description of traits and guidance

Lets you ask a question (like career, love, health) and gives a simple answer

⚙️ How to run

Install the requirements

pip install -r requirements.txt


Run the app

streamlit run app.py


The app will open in your browser at http://localhost:8501.

📂 Files included

app.py → Main Streamlit app

utils.py → Astrology and Q&A logic

requirements.txt → Python dependencies

README.md → This file

🚀 Next steps

Right now, everything is rule-based. With more time, this can be extended using NLP and LLMs (Hugging Face / LangChain / OpenAI) to make the responses smarter and more personalized.