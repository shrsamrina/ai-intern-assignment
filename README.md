AI Intern Take-Home Assignment:

Environment Setup:

1. Clone the GitHub repository and open the project folder.
2. Create a virtual environment:

   python -m venv venv

3. Activate the virtual environment on Windows:

   .\venv\Scripts\Activate.ps1

4. Install the required packages:

   pip install -r requirements.txt

How to Run the Scripts

Part 1 - Data Cleaning and NLP:

python task1_nlp_cleaner.py

The script cleans the support tickets, removes duplicate records and stop words, counts keywords and saves the cleaned data in data/cleaned_tickets.json.

Part 2 - API Integration:

python task2_api_client.py

The script fetches five posts from a public API. If the request fails, it returns two sample documents.

The answers for Part 3 are available in ANSWERS.md.

Assumptions:

- Duplicate tickets are identified using their ticket ID.
- The first occurrence of a duplicate ticket is kept.
- A predefined set of common English stop words is used.
- The API request has a timeout of 10 seconds.
- - Basic stemming is applied using NLTK's PorterStemmer.

Challenges:

While setting up the virtual environment, I encountered a PowerShell execution policy error. I resolved it using the following command:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

After this, I was able to activate the virtual environment successfully.

Both scripts were tested successfully, including the API fallback using an invalid URL.
