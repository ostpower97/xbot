import os
import feedparser
import tweepy
import google.generativeai as genai

from datetime import datetime

# --- Configuration ---
# RSS Feeds for Financial News (German)
RSS_FEEDS = [
    "https://www.tagesschau.de/xml/rss2_https", # Tagesschau General (often has econ)
    "https://rss.dw.com/xml/rss-de-eco", # Deutsche Welle Wirtschaft
    # Add more feeds if needed
]

# --- Helper Functions ---

def fetch_news():
    """Fetches news from defined RSS feeds."""
    news_items = []
    print("Fetching news...")
    for url in RSS_FEEDS:
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries[:5]: # Take top 5 from each feed
                news_items.append(f"- {entry.title}: {entry.description}")
        except Exception as e:
            print(f"Error fetching {url}: {e}")
    return "\n".join(news_items)

def analyze_news(news_text):
    """Uses Gemini to analyze news and generate a tweet."""
    print("Analyzing news with Gemini...")
    
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set")
    
    genai.configure(api_key=api_key)
    
    generation_config = {
        "temperature": 0.7,
        "top_p": 0.95,
        "top_k": 40,
        "max_output_tokens": 200,
        "response_mime_type": "text/plain",
    }
    
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config=generation_config,
    )
    
    prompt = f"""
    Du bist ein erfahrener Börsen-Experte für den X-Account @DiddiDodel.
    Analysiere die folgenden aktuellen Nachrichten und erstelle einen kurzen, prägnanten Post für X (ehemals Twitter).
    
    Anforderungen:
    - Der Post muss auf Deutsch sein.
    - Fasse die wichtigste Marktstimmung oder das wichtigste Ereignis zusammen.
    - Sei objektiv aber direkt.
    - Maximal 240 Zeichen (für X).
    - Nutze 1-2 passende Hashtags (z.B. #Börse #Aktien #Dax).
    - Keine Emojis, außer es passt perfekt (max 1).
    
    Nachrichten:
    {news_text}
    """
    
    response = model.generate_content(prompt)
    return response.text.strip()

def post_to_x(text):
    """Posts the given text to X (Twitter)."""
    print(f"Posting to X: {text}")
    
    consumer_key = os.environ.get("X_CONSUMER_KEY")
    consumer_secret = os.environ.get("X_CONSUMER_SECRET")
    access_token = os.environ.get("X_ACCESS_TOKEN")
    access_token_secret = os.environ.get("X_ACCESS_TOKEN_SECRET")

    if not all([consumer_key, consumer_secret, access_token, access_token_secret]):
        print("Skipping X post: Missing credentials.")
        return False

    try:
        client = tweepy.Client(
            consumer_key=consumer_key,
            consumer_secret=consumer_secret,
            access_token=access_token,
            access_token_secret=access_token_secret
        )
        response = client.create_tweet(text=text)
        print(f"Tweet sent! ID: {response.data['id']}")
        return True
    except Exception as e:
        print(f"Error posting to X: {e}")
        return False

# --- Main Execution ---

def main():
    """Main entry point for the script."""
    try:
        # 1. Fetch News
        news_data = fetch_news()
        if not news_data:
            print("No news found.")
            return

        # 2. Analyze with Gemini
        tweet_text = analyze_news(news_data)
        print(f"Generated Tweet: {tweet_text}")

        # 3. Post to X
        # Check for dry_run env var or arg (simple check)
        if os.environ.get("DRY_RUN", "False").lower() in ('true', '1', 'yes'):
             print(f"[DRY RUN] Would have tweeted: {tweet_text}")
             return

        success = post_to_x(tweet_text)
        if success:
            print("Success: Tweet posted.")
        else:
            print("Failed: Tweet not posted.")

    except Exception as e:
        print(f"Critical Error: {e}")
        # Exit with error code so GitHub Actions marks it as failed
        exit(1)

if __name__ == "__main__":
    main()
