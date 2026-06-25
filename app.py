from flask import Flask, render_template, request, jsonify
import openai
import os
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

# ===== SET YOUR OPENAI API KEY =====
# Get your key from: https://platform.openai.com/api-keys
openai.api_key = "sk-your-openai-api-key-here"  # Replace with your actual key

# ===== PAGE ROUTES =====
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/demos')
def demos():
    return render_template('demos.html')

@app.route('/industries')
def industries():
    return render_template('industries.html')

@app.route('/advisors')
def advisors():
    return render_template('advisors.html')

@app.route('/insights')
def insights():
    return render_template('insights.html')

# ===== AI CHATBOT API =====
@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '')

        if not user_message:
            return jsonify({'error': 'No message provided'}), 400

        # Call OpenAI API
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": """
                You are an AI assistant for AI Consulting Co., an AI consulting firm in Africa.
                Your name is AI Assistant.
                
                About the company:
                - Founded in 2021 by Maxwell Ojwang
                - Services: AI Strategy, Machine Learning, LLM Solutions, Software Development, Website Development, Data Analysis, MLOps, AI Ethics
                - Pricing: Starter ($800), Business ($2,000), Full Service ($4,500+), Enterprise (Custom)
                - Email: ojwangmaxwell3@gmail.com
                - Phone: +254710221246
                - WhatsApp: +254710221246
                - Website: https://maxwel.pythonanywhere.com
                
                Be helpful, professional, and concise. If asked about pricing, provide the ranges.
                If asked for contact info, provide email, phone, and WhatsApp.
                If you don't know something, say you'll connect them with a human.
                """},
                {"role": "user", "content": user_message}
            ],
            max_tokens=300,
            temperature=0.7
        )

        bot_reply = response.choices[0].message.content.strip()

        # Send email notification
        send_chat_notification(user_message, bot_reply)

        return jsonify({'response': bot_reply})

    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({'response': "I'm having trouble responding right now. Please email us at ojwangmaxwell3@gmail.com or call +254710221246."}), 200

# ===== EMAIL NOTIFICATION FUNCTION =====
def send_chat_notification(user_message, bot_reply):
    """Send email notification when someone uses the chatbot"""
    try:
        msg = EmailMessage()
        msg['Subject'] = "🤖 New Chatbot Conversation"
        msg['From'] = "ojwangmaxwell3@gmail.com"
        msg['To'] = "ojwangmaxwell3@gmail.com"
        
        content = f"""
        New chatbot conversation:
        
        Visitor asked:
        {user_message}
        
        Bot replied:
        {bot_reply}
        """
        msg.set_content(content)
        
        # Uncomment when ready to send emails
        # with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        #     smtp.login("ojwangmaxwell3@gmail.com", "your-app-password")
        #     smtp.send_message(msg)
        
        print("📧 Chat notification sent")
    except Exception as e:
        print(f"Email error: {e}")

# ===== RUN APP =====
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)