# Customer Support Chatbot (AI-Powered)

An AI-powered customer support chatbot built using **Dialogflow** and **OpenAI GPT**, deployed as an interactive **Streamlit web application**.  
The chatbot is designed to handle real-time customer queries with predefined intents and intelligently manage unseen queries using an AI fallback mechanism.

This project was developed as **Machine Learning Task 3** under the **Future Interns Internship Program**.

---

## Project Motivation

Modern applications require instant, 24/7 customer support.  
This project simulates a real-world customer support chatbot similar to those used by platforms like Amazon, Flipkart, and Zomato.

The goal was to:
- Design conversational flows using NLP
- Train chatbot intents using real customer data
- Integrate an AI model for intelligent fallback handling
- Deploy the chatbot as a functional web application

---

## System Architecture

User (Web Browser)
↓
Streamlit Chat Interface
↓
Dialogflow Intent Detection
↓
Known Intent → Predefined Response
↓
Unknown Query → Flask Webhook
↓
OpenAI GPT (AI Fallback)
↓
Response Displayed to User

## Technology Stack

- **Dialogflow ES**  
  Used for intent recognition, conversation flow design, and handling known customer queries.

- **OpenAI GPT (via API)**  
  Integrated as an intelligent fallback mechanism to handle unseen or complex user queries.

- **Flask**  
  Acts as a webhook server connecting Dialogflow and OpenAI GPT.

- **ngrok**  
  Exposes the local Flask webhook to Dialogflow securely.

- **Streamlit**  
  Used to deploy the chatbot as an interactive web-based UI.

- **Python**  
  Core programming language for backend and integration.

---

## Dataset Used

- **Customer Support Conversations Dataset (Kaggle)**

The dataset contains real customer-company conversations from Twitter.  
A Kaggle notebook was created to:

- Explore customer support messages
- Filter inbound (customer) queries
- Group messages into intent categories such as:
  - Order Status
  - Refund Policy
  - Account Help
- Extract realistic sample phrases used to train Dialogflow intents

This ensures that chatbot responses are **data-driven and realistic**.

---

## Key Features

- Multiple customer support intents:
  - Order Status Tracking
  - Refund & Return Policy
  - Account / Login Assistance
  - Working Hours
  - Contact Support
-  AI-powered fallback using OpenAI GPT
-  Graceful handling of API quota and billing limitations
-  Interactive chat-style UI with conversation history
-  Deployed as a web application using Streamlit

---

##  OpenAI API Usage & Fallback Handling (Important)

The OpenAI GPT API is a **paid service** and works on a usage-based quota system.

To handle this in a professional and production-ready way:
- The chatbot attempts to use OpenAI GPT for fallback queries
- If the API quota is exceeded or unavailable:
  - A **graceful fallback message** is returned instead of crashing
  - This ensures uninterrupted user experience

Example fallback message:
> *"Our AI assistant is temporarily unavailable due to usage limits. Please contact human support or try again later."*

This approach reflects **real-world engineering practices**, where external services may have limitations.

---

##  Demo & Screenshots

The repository includes screenshots demonstrating:
- Streamlit chatbot UI
- Dialogflow intent configuration
- AI fallback response handling
![alt text](dashboard.png)

A short screen-recorded demo was also created for LinkedIn showcasing:
- Intent-based responses
- AI fallback behavior

---
##  How to Run the Project Locally

1. Clone the repository:

git clone https://github.com/your-username/customer-support-chatbot.git
cd customer-support-chatbot

2. Install dependencies:

pip install -r requirements.txt
Add Dialogflow credentials:

3. Create a Dialogflow service account

Download the JSON key
Rename it to dialogflow_key.json
Place it in the project root directory

4.Run the webhook server:

python app.py

5.Expose webhook using ngrok:

ngrok http 5000
Update the generated HTTPS URL in Dialogflow → Fulfillment.

6.Run the Streamlit app:

streamlit run streamlit_app.py
Open in browser: http://localhost:8501

## Author
Jatin Kumar Rajput