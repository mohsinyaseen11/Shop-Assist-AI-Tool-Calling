# ShopAssist — AI E-commerce Support Agent

ShopAssist is an AI-powered e-commerce support agent built using Python and Google's Gemini API. It uses Function Calling to select and execute Python tools based on user requests.

## Features

- **Order Status Lookup:** Retrieve order details using an order ID.
- **Product Information:** Get product details, prices, categories, and stock availability.
- **Refund Eligibility:** Check refund eligibility based on order status.
- **Multiple Tool Calling:** Handle multiple tool calls in a single user request.
- **AI-Powered Responses:** Gemini processes tool results and generates natural language responses.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Function Calling
- python-dotenv

## Project Structure

```text
ShopAssist/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/mohsinyaseen11/ShopAssist-AI-Tool-Calling.git
```

2. Navigate to the project folder:

```bash
cd ShopAssist-AI-Tool-Calling
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

5. Run the project:

```bash
python main.py
```

## Note

This project uses sample order and product data for demonstration purposes. The API key should be stored in `.env` and must never be uploaded to GitHub.

## Author

Mohsin Yaseen Abbasi

GitHub: [mohsinyaseen11](https://github.com/mohsinyaseen11)
