from dotenv import load_dotenv
from lib.messages import UserMessage, SystemMessage, ToolMessage
from lib.tooling import tool
from lib.llm import LLM
import json
import requests

load_dotenv()

SUPPORTED_AREAS = [
    "Ang Mo Kio Avenue 5", "Pulau Ubin", "Banyan Road", "East Coast Parkway",
    "Woodlands Avenue 9", "Tuas South Avenue 3", "Semakau Landfill", "Sentosa",
    "Clementi Road", "Nanyang Avenue", "Kim Chuan Road", "Upper Changi Road North", "Scotts Road"
]

@tool
def get_weather(area: str):
    """Get the current temperature for a supported area in Singapore."""
    if area not in SUPPORTED_AREAS:
        return {"temperature": f"Sorry, I can only provide temperature for these areas: {', '.join(SUPPORTED_AREAS)}."}
    try:
        response = requests.get("https://api-open.data.gov.sg/v2/real-time/api/air-temperature")
        response.raise_for_status()
        data = response.json()["data"]

        stations = {station["name"]: station["id"] for station in data["stations"]}
        station_id = stations.get(area)
        if not station_id:
            return {"temperature": f"Sorry, no station found for '{area}'."}

        readings = data["readings"][0]["data"]
        for reading in readings:
            if reading["stationId"] == station_id:
                return {"temperature": f"{area} temperature: {reading['value']}°C"}
        return {"temperature": f"Sorry, no reading found for '{area}'."}
    except Exception as e:
        return {"temperature": f"Error fetching temperature: {str(e)}"}

chat_model = LLM(tools=[get_weather])


def main():
    print("Welcome to the Singapore Weather Chatbot!")
    print("Supported areas:")
    print(", ".join(SUPPORTED_AREAS))
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Ask about the temperature (e.g. 'What is the temperature at Sentosa?'): ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        messages = [
            SystemMessage(
                content="You are a helpful assistant that can access a tool to get current temperature for specific areas in Singapore. "
                        "You can only answer weather questions for these areas: Ang Mo Kio Avenue 5, Pulau Ubin, Banyan Road, East Coast Parkway, "
                        "Woodlands Avenue 9, Tuas South Avenue 3, Semakau Landfill, Sentosa, Clementi Road, Nanyang Avenue, Kim Chuan Road, "
                        "Upper Changi Road North, Scotts Road. If someone asks about another area, inform them you don't know the answer."
            ),
            UserMessage(content=user_input)
        ]

        ai_message = chat_model.invoke(messages)
        messages.append(ai_message)

        if ai_message.tool_calls:
            tool_call_id = ai_message.tool_calls[0].id
            args = json.loads(ai_message.tool_calls[0].function.arguments)
            tool_result = get_weather(**args)

            tool_message = ToolMessage(
                content=tool_result["temperature"],
                tool_call_id=tool_call_id,
                name="get_weather"
            )
            messages.append(tool_message)

            ai_message = chat_model.invoke(messages)
            messages.append(ai_message)

        print("Assistant:", ai_message.content)

if __name__ == "__main__":
    main()