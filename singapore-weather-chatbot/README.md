# Singapore Weather Chatbot

This project is a simple chatbot that predicts the weather in Singapore. It utilizes a language model to process user queries and provides weather information based on user input.

## Project Structure

```
singapore-weather-chatbot
├── src
│   ├── app.py              # Main entry point of the chatbot application
│   ├── lib
│   │   ├── llm.py         # Language Model wrapper implementation
│   │   ├── messages.py     # Definitions of message types
│   │   └── tooling.py      # Tool decorator and utility functions
│   └── types
│       └── index.py        # Custom types and interfaces
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd singapore-weather-chatbot
   ```

2. **Install dependencies:**
   Make sure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the chatbot:**
   Execute the main application file:
   ```bash
   python src/app.py
   ```

## Usage Guidelines

- Once the chatbot is running, you can ask about the current weather in Singapore.
- The chatbot will respond with the predicted weather based on the implemented logic.

## Overview of Functionality

The Singapore Weather Chatbot is designed to provide users with real-time weather predictions. It leverages a language model to understand user queries and utilizes a weather tool to fetch the necessary data. The chatbot is structured to handle various types of messages, ensuring a smooth interaction experience.