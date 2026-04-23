# agent.py - WhatsApp Business FAQ Agent (FREE - uses Groq)

import os
import time
from dotenv import load_dotenv
from groq import Groq
from colorama import Fore, Style, init

from classifier import classify_intent
from logger import log_interaction, calculate_score

load_dotenv()
init(autoreset=True)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

BUSINESS_CONTEXT = """
You are a WhatsApp customer support agent for "TechMart" - an electronics shop in Chennai.

Business info:
- Store hours: 10am to 9pm, Monday to Saturday
- Delivery: Free above Rs.999, 2-3 days within Tamil Nadu
- Returns: 7-day return policy with receipt
- Pricing: Competitive, EMI available on orders above Rs.5000
- Contact: +91-9876543210

Reply in a friendly, short, helpful manner. Keep replies under 3 sentences.
If asked about specific product prices (like perfume, jasmine etc), politely say you'll check and get back.
Do NOT make up prices for specific products.
"""

def get_ai_reply(user_message: str, intent: str) -> str:
    prompt = f"""Customer intent: {intent}
Customer message: "{user_message}"
Reply as TechMart WhatsApp support agent."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": BUSINESS_CONTEXT},
            {"role": "user", "content": prompt}
        ],
        max_tokens=200
    )
    return response.choices[0].message.content

def run_agent():
    print(Fore.CYAN + "\n🤖 WhatsApp Business FAQ Agent - TechMart")
    print(Fore.CYAN + "=" * 45)
    print(Fore.YELLOW + "Type your message (or 'score' to see metrics, 'quit' to exit)\n")

    while True:
        user_input = input(Fore.GREEN + "Customer: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print(Fore.YELLOW + "\nGoodbye! Final performance score:")
            show_score()
            break

        if user_input.lower() == "score":
            show_score()
            continue

        intent = classify_intent(user_input)
        print(Fore.BLUE + f"[Intent: {intent}]")

        start_time = time.time()
        try:
            reply = get_ai_reply(user_input, intent)
        except Exception as e:
            print(Fore.RED + f"Error: {e}")
            continue
        elapsed = time.time() - start_time

        log_interaction(user_input, intent, reply, elapsed)

        print(Fore.WHITE + f"Agent: {reply}")
        print(Fore.CYAN + f"[{elapsed:.2f}s]\n")

def show_score():
    result = calculate_score()
    print(Fore.YELLOW + f"\n📊 Performance Score: {result['score']} / 10,000")
    if result["breakdown"]:
        b = result["breakdown"]
        print(f"  Speed score:          {b['speed_score']}")
        print(f"  Intent accuracy:      {b['intent_accuracy_score']}")
        print(f"  Reply quality:        {b['reply_quality_score']}")
        print(f"  Total interactions:   {b['total_interactions']}")
        print(f"  Avg response time:    {b['avg_response_time_sec']}s\n")

if __name__ == "__main__":
    run_agent()