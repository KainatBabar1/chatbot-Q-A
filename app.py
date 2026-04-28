from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import os
from dotenv import load_dotenv
from database import init_db, save_message, get_history

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    if not user_input:
        return jsonify({"error": "No message"}), 400

    # 1. Save the user's message to your database
    save_message("user", user_input)
    
    # 2. Retrieve history from the database
    db_history = get_history()

    # 3. The "System Instruction" to keep answers between 2-4 lines
    instructions = {
        "role": "system", 
        "content": "You are a helpful assistant. Constraints: Your response MUST be between 2  lines maximum. Be concise and mesmerizing.and shouls give short but prop[er answer iof you have to complete answer in two lines complete it in a proper way. give the summarized answer"
    }
    
    # 4. Combine instructions with your database history
    messages_to_send = [instructions] + db_history

    # 5. Call the API with the combined data
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages_to_send,
        max_tokens=150 
    )
    
    reply = response.choices[0].message.content
    
    # 6. Save the AI's reply back to the database
    save_message("assistant", reply)

    return jsonify({"reply": reply})

# This must be at the VERY bottom of your file
if __name__ == '__main__':
    app.run(debug=True)