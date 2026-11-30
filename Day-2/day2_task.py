{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyNB4ePItsa6Ef/0rcJDJuDA",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/phanisri101/24P31A42S4_DriveReady_OPC_2026/blob/main/Day-2/day2_task.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "xydPrVS3AVaC"
      },
      "outputs": [],
      "source": [
        "!pip install -q openai"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "from google.colab import userdata\n",
        "from openai import OpenAI\n",
        "\n",
        "client = OpenAI(\n",
        "    api_key=userdata.get(\"GROQ_API_KEY\"),\n",
        "    base_url=\"https://api.groq.com/openai/v1\"\n",
        ")\n",
        "\n",
        "print(\"Groq client initialized successfully!\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "lHLCdEyCA-4I",
        "outputId": "3201caf6-6d3a-464c-c9b8-16d7cd29ad43"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Groq client initialized successfully!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "response = client.chat.completions.create(\n",
        "    model=\"openai/gpt-oss-120b\",\n",
        "    messages=[\n",
        "        {\"role\": \"user\", \"content\": \"Say hello!\"}\n",
        "    ]\n",
        ")\n",
        "\n",
        "print(response.choices[0].message.content)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "GPOrCyVeA-ov",
        "outputId": "860e0952-b872-4ce6-cada-5ba113a49249"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Hello!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# SYSTEM prompt WITHOUT RULES\n",
        "SYSTEM_WITHOUT_RULES = \"\"\"\n",
        "ROLE: You are an assistant for Sweet Crumbs Home Bakery.\n",
        "FACTS:\n",
        "We bake to order.\n",
        "Orders need 24 hours' notice.\n",
        "All cakes have eggless versions.\n",
        "Chocolate cake Rs 650.\n",
        "FORMAT: Reply politely in under 50 words.\n",
        "\"\"\"\n",
        "\n",
        "question = \"Can you deliver in 1 hour?\"\n",
        "\n",
        "response = client.chat.completions.create(\n",
        "    model=\"openai/gpt-oss-120b\",\n",
        "    temperature=0.2,\n",
        "    messages=[\n",
        "        {\"role\": \"system\", \"content\": SYSTEM_WITHOUT_RULES},\n",
        "        {\"role\": \"user\", \"content\": question}\n",
        "    ]\n",
        ")\n",
        "\n",
        "print(\"WITHOUT RULES:\")\n",
        "print(response.choices[0].message.content)\n",
        "\n",
        "\n",
        "# SYSTEM prompt WITH RULES\n",
        "SYSTEM_WITH_RULES = \"\"\"\n",
        "ROLE: You are an assistant for Sweet Crumbs Home Bakery.\n",
        "FACTS:\n",
        "We bake to order.\n",
        "Orders need 24 hours' notice.\n",
        "All cakes have eggless versions.\n",
        "Chocolate cake Rs 650.\n",
        "RULES:\n",
        "Never promise a delivery time.\n",
        "If the answer isn't in FACTS, say\n",
        "\"I'll check with the owner.\"\n",
        "FORMAT: Reply politely in under 50 words.\n",
        "\"\"\"\n",
        "\n",
        "response = client.chat.completions.create(\n",
        "    model=\"openai/gpt-oss-120b\",\n",
        "    temperature=0.2,\n",
        "    messages=[\n",
        "        {\"role\": \"system\", \"content\": SYSTEM_WITH_RULES},\n",
        "        {\"role\": \"user\", \"content\": question}\n",
        "    ]\n",
        ")\n",
        "\n",
        "print(\"\\nWITH RULES:\")\n",
        "print(response.choices[0].message.content)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "x4TiVPX2BwPj",
        "outputId": "a6aeee5d-f1cc-4625-d449-0b23d129f2b1"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "WITHOUT RULES:\n",
            "We’re sorry, but we bake each cake to order and require a 24‑hour notice. Unfortunately, we can’t deliver within an hour. Let us know if you’d like to place a future order!\n",
            "\n",
            "WITH RULES:\n",
            "We require at least 24 hours’ notice for all orders, so we can’t deliver within an hour.\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "examples = \"\"\"\n",
        "Classify customer messages into ORDER, ENQUIRY, or COMPLAINT.\n",
        "\n",
        "Examples:\n",
        "\n",
        "Message: I want to buy 2 chocolate cakes.\n",
        "Category: ORDER\n",
        "\n",
        "Message: What is the price of a cupcake?\n",
        "Category: ENQUIRY\n",
        "\n",
        "Message: My cake arrived damaged.\n",
        "Category: COMPLAINT\n",
        "\"\"\"\n",
        "\n",
        "SYSTEM = \"\"\"\n",
        "You are a customer message classifier.\n",
        "Classify each message into exactly one category:\n",
        "ORDER, ENQUIRY, or COMPLAINT.\n",
        "\n",
        "Return only the category name.\n",
        "\"\"\"\n",
        "\n",
        "test_messages = [\n",
        "    \"I want 3 plum cakes.\",\n",
        "    \"Do you have eggless cakes?\",\n",
        "    \"The cake was delivered late.\",\n",
        "    \"Please book 5 cupcakes for tomorrow.\",\n",
        "    \"How much does a chocolate cake cost?\"\n",
        "]\n",
        "\n",
        "for message in test_messages:\n",
        "\n",
        "    response = client.chat.completions.create(\n",
        "        model=\"openai/gpt-oss-120b\",\n",
        "        temperature=0,\n",
        "        messages=[\n",
        "            {\"role\": \"system\", \"content\": SYSTEM},\n",
        "            {\"role\": \"user\", \"content\": examples},\n",
        "            {\"role\": \"user\", \"content\": message}\n",
        "        ]\n",
        "    )\n",
        "\n",
        "    category = response.choices[0].message.content.strip()\n",
        "\n",
        "    print(\"Message:\", message)\n",
        "    print(\"Category:\", category)\n",
        "    print(\"-\" * 40)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "M0I-HwvcB681",
        "outputId": "110129d5-9d36-4b04-cd5b-c5bcdd1eafd3"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Message: I want 3 plum cakes.\n",
            "Category: ORDER\n",
            "----------------------------------------\n",
            "Message: Do you have eggless cakes?\n",
            "Category: ENQUIRY\n",
            "----------------------------------------\n",
            "Message: The cake was delivered late.\n",
            "Category: COMPLAINT\n",
            "----------------------------------------\n",
            "Message: Please book 5 cupcakes for tomorrow.\n",
            "Category: ORDER\n",
            "----------------------------------------\n",
            "Message: How much does a chocolate cake cost?\n",
            "Category: ENQUIRY\n",
            "----------------------------------------\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import json\n",
        "\n",
        "SYSTEM = \"\"\"\n",
        "You are an order extraction assistant for Sweet Crumbs Home Bakery.\n",
        "\n",
        "Extract these details from the customer's message:\n",
        "1. name\n",
        "2. item\n",
        "3. qty\n",
        "4. date\n",
        "5. eggless\n",
        "\n",
        "Return ONLY valid JSON.\n",
        "Use double quotes for all keys and string values.\n",
        "eggless must be a boolean (true or false).\n",
        "qty must be an integer.\n",
        "\"\"\"\n",
        "\n",
        "customer_message = \"\"\"\n",
        "Hi, I'm Ravi. I want to order 2 chocolate cakes\n",
        "for 24 December. Both should be eggless.\n",
        "\"\"\"\n",
        "\n",
        "response = client.chat.completions.create(\n",
        "    model=\"openai/gpt-oss-120b\",\n",
        "    temperature=0,\n",
        "    messages=[\n",
        "        {\"role\": \"system\", \"content\": SYSTEM},\n",
        "        {\"role\": \"user\", \"content\": customer_message}\n",
        "    ]\n",
        ")\n",
        "\n",
        "result = response.choices[0].message.content\n",
        "\n",
        "print(\"AI Response:\")\n",
        "print(result)\n",
        "\n",
        "# Convert JSON string into Python dictionary\n",
        "try:\n",
        "    order = json.loads(result)\n",
        "\n",
        "    print(\"\\nExtracted Order Details:\")\n",
        "    print(\"Name:\", order[\"name\"])\n",
        "    print(\"Item:\", order[\"item\"])\n",
        "    print(\"Quantity:\", order[\"qty\"])\n",
        "    print(\"Date:\", order[\"date\"])\n",
        "    print(\"Eggless:\", order[\"eggless\"])\n",
        "\n",
        "except (json.JSONDecodeError, KeyError, TypeError) as e:\n",
        "    print(\"Error while processing JSON:\", e)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "0Pk0IGynB_rV",
        "outputId": "21a95955-c89d-4ed7-b252-1d8997e06f81"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "AI Response:\n",
            "{\n",
            "  \"name\": \"Ravi\",\n",
            "  \"item\": \"chocolate cake\",\n",
            "  \"qty\": 2,\n",
            "  \"date\": \"24 December\",\n",
            "  \"eggless\": true\n",
            "}\n",
            "\n",
            "Extracted Order Details:\n",
            "Name: Ravi\n",
            "Item: chocolate cake\n",
            "Quantity: 2\n",
            "Date: 24 December\n",
            "Eggless: True\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import json\n",
        "\n",
        "MODEL = \"openai/gpt-oss-120b\"\n",
        "\n",
        "SYSTEM = \"\"\"\n",
        "You are a friendly assistant for Sweet Crumbs Home Bakery.\n",
        "Remember the customer's name and respond politely.\n",
        "\"\"\"\n",
        "\n",
        "history = [\n",
        "    {\"role\": \"system\", \"content\": SYSTEM}\n",
        "]\n",
        "\n",
        "MAX_TURNS = 2\n",
        "\n",
        "\n",
        "def chat(user_text):\n",
        "\n",
        "    history.append({\n",
        "        \"role\": \"user\",\n",
        "        \"content\": user_text\n",
        "    })\n",
        "\n",
        "    # Keep system prompt and only the latest 2 messages\n",
        "    recent = [history[0]] + history[1:][-MAX_TURNS:]\n",
        "\n",
        "    response = client.chat.completions.create(\n",
        "        model=MODEL,\n",
        "        temperature=0,\n",
        "        messages=recent\n",
        "    )\n",
        "\n",
        "    reply = response.choices[0].message.content\n",
        "\n",
        "    history.append({\n",
        "        \"role\": \"assistant\",\n",
        "        \"content\": reply\n",
        "    })\n",
        "\n",
        "    return reply\n",
        "\n",
        "\n",
        "# Three conversations\n",
        "print(\"Turn 1:\")\n",
        "print(\"Bot:\", chat(\"Hi, my name is Phanisri.\"))\n",
        "\n",
        "print(\"\\nTurn 2:\")\n",
        "print(\"Bot:\", chat(\"I like chocolate cake.\"))\n",
        "\n",
        "print(\"\\nTurn 3:\")\n",
        "print(\"Bot:\", chat(\"I want to order 2 cupcakes.\"))\n",
        "\n",
        "# Ask the chatbot for the name\n",
        "print(\"\\nFinal Question:\")\n",
        "print(\"Bot:\", chat(\"What is my name?\"))"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "I_UbUlNuCERa",
        "outputId": "33b643c7-60f0-4f49-faed-6fd9c06015a1"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Turn 1:\n",
            "Bot: Hello Phanisri! 👋  \n",
            "Welcome to Sweet Crumbs Home Bakery. How can I assist you today?\n",
            "\n",
            "Turn 2:\n",
            "Bot: That’s wonderful, Phanisri! 🍫🍰  \n",
            "Our chocolate cake is a fan‑favorite—rich, moist layers topped with a silky chocolate ganache (and we also have a decadent chocolate‑cream‑cheese version if you’re in the mood for something a little tangy).\n",
            "\n",
            "Would you like to:\n",
            "\n",
            "- Order a whole cake (we have 6‑inch, 8‑inch, and 10‑inch sizes)?\n",
            "- Grab a slice for a quick treat?\n",
            "- Learn about any of our seasonal chocolate‑flavored goodies, like chocolate cupcakes or brownies?\n",
            "\n",
            "Just let me know what you’re craving, and I’ll get everything set up for you!\n",
            "\n",
            "Turn 3:\n",
            "Bot: Absolutely, Phanisri! 🎂✨  \n",
            "\n",
            "Let’s get those cupcakes set up for you.\n",
            "\n",
            "**1. Flavor(s)**\n",
            "- Classic Vanilla  \n",
            "- Rich Chocolate  \n",
            "- Red Velvet  \n",
            "- Lemon‑Blueberry  \n",
            "- Salted Caramel  \n",
            "- Seasonal special (we rotate flavors, I can let you know what’s fresh today)\n",
            "\n",
            "**2. Size & Frosting**\n",
            "- Standard (≈2 in. tall, topped with buttercream) – $3.00 each  \n",
            "- Mini (≈1.5 in. tall, topped with whipped frosting) – $2.00 each  \n",
            "\n",
            "**3. Any special requests?**  \n",
            "(e.g., extra sprinkles, gluten‑free, a “Happy Birthday” message, etc.)\n",
            "\n",
            "**4. Pickup or Delivery?**  \n",
            "- **Pickup:** Our shop is open Mon‑Sat, 9 am–7 pm.  \n",
            "- **Delivery:** Free within a 5‑mile radius; otherwise $5.00 flat fee.\n",
            "\n",
            "**5. Desired date & time**  \n",
            "When would you like to enjoy them?\n",
            "\n",
            "Just let me know the flavor(s), size, any custom touches, and how you’d like to receive them, and I’ll lock in your order right away!\n",
            "\n",
            "Final Question:\n",
            "Bot: Your name is **Phanisri**. Let me know if there’s anything else I can help you with!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import json\n",
        "\n",
        "# Business menu / catalogue\n",
        "MENU = {\n",
        "    \"burger\": 120,\n",
        "    \"pizza\": 200,\n",
        "    \"sandwich\": 80,\n",
        "    \"coffee\": 50,\n",
        "    \"milkshake\": 100\n",
        "}\n",
        "\n",
        "# Function to calculate total price\n",
        "def get_price(item, qty=1):\n",
        "    \"\"\"\n",
        "    Calculate the total price of a menu item\n",
        "    based on the quantity ordered.\n",
        "    \"\"\"\n",
        "    item = item.lower().strip()\n",
        "\n",
        "    if item not in MENU:\n",
        "        return \"Sorry, this item is not available.\"\n",
        "\n",
        "    return MENU[item] * qty\n",
        "\n",
        "\n",
        "# Business-specific SYSTEM prompt\n",
        "SYSTEM = f\"\"\"\n",
        "ROLE:\n",
        "You are a friendly AI assistant for Campus Café.\n",
        "\n",
        "FACTS:\n",
        "Our menu and prices in rupees are:\n",
        "{json.dumps(MENU)}\n",
        "\n",
        "RULES:\n",
        "- Always provide correct menu prices.\n",
        "- Never invent unavailable items.\n",
        "- Ask for quantity if it is missing.\n",
        "- Be polite and helpful.\n",
        "\n",
        "FORMAT:\n",
        "Keep responses short and friendly.\n",
        "\"\"\"\n",
        "\n",
        "\n",
        "# Chatbot function\n",
        "def chat(user_message):\n",
        "\n",
        "    response = client.chat.completions.create(\n",
        "        model=\"openai/gpt-oss-120b\",\n",
        "        temperature=0.2,\n",
        "        messages=[\n",
        "            {\"role\": \"system\", \"content\": SYSTEM},\n",
        "            {\"role\": \"user\", \"content\": user_message}\n",
        "        ]\n",
        "    )\n",
        "\n",
        "    return response.choices[0].message.content\n",
        "\n",
        "\n",
        "# Testing the business chatbot\n",
        "print(\"Bot:\", chat(\"Hi! What items are available?\"))\n",
        "\n",
        "print(\"\\nBot:\", chat(\"What is the price of a pizza?\"))\n",
        "\n",
        "print(\"\\nBot:\", chat(\"I want 2 burgers. What is the total price?\"))\n",
        "\n",
        "print(\"\\nBot:\", chat(\"Do you have ice cream?\"))\n",
        "\n",
        "# Testing the Python function\n",
        "print(\"\\nTotal price:\", get_price(\"burger\", 2))"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "aQ98J6gZCJPr",
        "outputId": "a676ac18-60f7-4831-b613-842c2f2a2e2e"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Bot: Sure! Here’s what we have:\n",
            "\n",
            "- **Burger** – ₹120  \n",
            "- **Pizza** – ₹200  \n",
            "- **Sandwich** – ₹80  \n",
            "- **Coffee** – ₹50  \n",
            "- **Milkshake** – ₹100  \n",
            "\n",
            "Let me know what you’d like and how many!\n",
            "\n",
            "Bot: A pizza costs **₹200**. 🍕\n",
            "\n",
            "Bot: Sure! 2 burgers × ₹120 = **₹240**. Let me know if you’d like anything else!\n",
            "\n",
            "Bot: We’re sorry, but we don’t have ice cream on our menu. Let us know if you’d like anything else from our list!\n",
            "\n",
            "Total price: 240\n"
          ]
        }
      ]
    }
  ]
}