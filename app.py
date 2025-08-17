from flask import Flask
import datetime

app = Flask(__name__)

# ---------------------------
# Hardcoded Quotes
# ---------------------------
QUOTES = {
    "monday": "Start your week with positivity and purpose.",
    "tuesday": "Keep pushing forward, success is near.",
    "wednesday": "Halfway there – stay strong and focused!",
    "thursday": "Believe in yourself and all that you are.",
    "friday": "Finish strong, the weekend is here!",
    "saturday": "Relax, recharge, and enjoy your day.",
    "sunday": "Be grateful for today and prepare for tomorrow."
}

# ---------------------------
# Routes
# ---------------------------
@app.route("/")
def today_quote():
    """Show today’s quote based on server weekday."""
    day = datetime.datetime.now().strftime("%A").lower()  # e.g., 'monday'
    quote = QUOTES.get(day, "No quote available.")
    return f"""
    <html>
    <head><title>Daily Quote</title></head>
    <body style="font-family: Arial; background:#f4f6f9; text-align:center; padding:50px;">
        <h1 style="color:#333;">Quote of the Day</h1>
        <h2 style="color:#555;">{day.capitalize()}</h2>
        <p style="font-size:22px; color:#0077b6;"><b>{quote}</b></p>
        <hr>
        <p>Try another day manually: <a href='/quote/friday'>Friday</a></p>
    </body>
    </html>
    """

@app.route("/quote/<string:day>")
def quote_for_day(day):
    """Return quote for specific day (monday...sunday)."""
    day = day.lower()
    quote = QUOTES.get(day)
    if not quote:
        return f"""
        <html>
        <body style="font-family: Arial; background:#ffe5e5; text-align:center; padding:50px;">
            <h2 style="color:red;">Invalid day: {day}</h2>
            <p>Valid days: {', '.join(QUOTES.keys())}</p>
            <a href='/'>Back to Today</a>
        </body>
        </html>
        """
    return f"""
    <html>
    <body style="font-family: Arial; background:#e9f7ef; text-align:center; padding:50px;">
        <h1 style="color:#2d6a4f;">Quote for {day.capitalize()}</h1>
        <p style="font-size:22px; color:#1b4332;"><b>{quote}</b></p>
        <hr>
        <a href='/'>Back to Today</a>
    </body>
    </html>
    """

# ---------------------------
# Entrypoint
# ---------------------------
if __name__ == "__main__":
    app.run(debug=False)
