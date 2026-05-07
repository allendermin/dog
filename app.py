"""
Main entry point for the Dog Sitting App.

This module sets up a small Flask application that displays a list of
available dog sitters, provides a booking form and shows a confirmation
page.  Routes are defined using the `@app.route()` decorator.  See
the README for a full overview of the project.
"""

from __future__ import annotations

"""
Rewritten version of the Dog Sitting App that embeds all HTML and CSS within
a single Python file.  This version removes the need for external template
and static files, making it easier to deploy and share through GitHub via the
browser interface.  It still exposes the same routes and behaviour as the
original app.
"""

from datetime import date
from flask import Flask, render_template_string, request, url_for

app = Flask(__name__)

# In a real application this information would come from a database.
sitter_catalog = [
    {
        "name": "Alice",
        "location": "Toronto",
        "experience": 3,
        "rate": 20,
        "bio": "I love dogs and have been caring for them professionally for three years."
    },
    {
        "name": "Bob",
        "location": "Toronto",
        "experience": 5,
        "rate": 25,
        "bio": "Experienced dog walker and sitter who enjoys long walks and playtime."
    },
    {
        "name": "Charlie",
        "location": "Mississauga",
        "experience": 2,
        "rate": 18,
        "bio": "Volunteer at the local shelter with a passion for animals."
    },
]


# ---------- Template definitions ----------
# Inline base layout with embedded CSS.  Using `render_template_string` lets
# us compose different pages by injecting their content into this base.
BASE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{{ title }}</title>
    <style>
    body {{
        font-family: Arial, sans-serif;
        margin: 0;
        padding: 0;
        background-color: #f8f8f8;
        color: #333;
    }}
    header {{
        background-color: #2c3e50;
        color: #fff;
        padding: 1rem;
    }}
    header h1 {{
        margin: 0;
        font-size: 1.8rem;
    }}
    nav {{
        margin-top: 0.5rem;
    }}
    nav a {{
        color: #ecf0f1;
        text-decoration: none;
        margin-right: 1rem;
        font-weight: bold;
    }}
    nav a:hover {{
        text-decoration: underline;
    }}
    main {{
        max-width: 800px;
        margin: 2rem auto;
        padding: 0 1rem;
    }}
    .sitters {{
        list-style: none;
        padding: 0;
        margin: 0;
    }}
    .sitter-card {{
        background-color: #fff;
        border: 1px solid #ddd;
        border-radius: 4px;
        padding: 1rem;
        margin-bottom: 1rem;
    }}
    .sitter-details {{
        list-style: none;
        padding: 0;
        margin: 0;
        font-size: 0.9rem;
    }}
    .booking-form {{
        background-color: #fff;
        border: 1px solid #ddd;
        border-radius: 4px;
        padding: 1rem;
    }}
    .booking-form label {{
        display: block;
        margin-top: 1rem;
        font-weight: bold;
    }}
    .booking-form input[type="text"],
    .booking-form input[type="date"],
    .booking-form select {{
        width: 100%;
        padding: 0.5rem;
        margin-top: 0.25rem;
        border: 1px solid #ccc;
        border-radius: 4px;
        box-sizing: border-box;
    }}
    .btn {{
        display: inline-block;
        margin-top: 1rem;
        padding: 0.5rem 1rem;
        background-color: #3498db;
        color: #fff;
        text-decoration: none;
        border-radius: 4px;
        border: none;
        cursor: pointer;
    }}
    .btn:hover {{
        background-color: #2980b9;
    }}
    footer {{
        text-align: center;
        padding: 1rem;
        background-color: #ecf0f1;
        font-size: 0.8rem;
        color: #666;
    }}
    </style>
</head>
<body>
<header>
    <h1>Dog Sitting App</h1>
    <nav>
        <a href="{{ url_for('index') }}">Home</a>
        <a href="{{ url_for('book') }}">Book a Sitter</a>
        <a href="{{ url_for('about') }}">About</a>
    </nav>
</header>
<main>
{{ content|safe }}
</main>
<footer>
    <p>&copy; 2026 Dog Sitting App</p>
</footer>
</body>
</html>
"""


def render_page(title: str, content: str) -> str:
    """Helper to wrap page-specific content with the base layout."""
    return render_template_string(BASE_HTML, title=title, content=content)


@app.route("/")
def index() -> str:
    """Render the home page with a list of available sitters."""
    # Compose the page-specific markup for the index.
    content = render_template_string(
        """
<h2>Available Dog Sitters</h2>
<p>Select a sitter and book them for your dog's care.</p>
<ul class="sitters">
    {% for sitter in sitters %}
    <li class="sitter-card">
        <h3>{{ sitter.name }}</h3>
        <p>{{ sitter.bio }}</p>
        <ul class="sitter-details">
            <li><strong>Location:</strong> {{ sitter.location }}</li>
            <li><strong>Experience:</strong> {{ sitter.experience }} year{{ 's' if sitter.experience != 1 else '' }}</li>
            <li><strong>Rate:</strong> ${{ sitter.rate }} / hour</li>
        </ul>
    </li>
    {% endfor %}
</ul>
<p><a class="btn" href="{{ url_for('book') }}">Book a sitter</a></p>
""",
        sitters=sitter_catalog,
    )
    return render_page("Home – Dog Sitting App", content)


@app.route("/book", methods=["GET", "POST"])
def book() -> str:
    """Display the booking form and handle form submission.

    When accessed via GET, this route renders a form allowing the user
    to choose a sitter and pick a date.  When the form is submitted via
    POST, the information is captured and passed to the confirmation
    page.  No data is persisted – this is a demonstration.
    """
    if request.method == "POST":
        name = request.form.get("name", "")
        sitter_name = request.form.get("sitter", "")
        date_str = request.form.get("date", "")
        # Validate the date string; if empty, leave None
        try:
            booking_date = date.fromisoformat(date_str) if date_str else None
        except ValueError:
            booking_date = None
        # Confirmation page content
        content = render_template_string(
            """
<h2>Booking Confirmation</h2>
<p>Thank you, {{ name }}! Your booking request for <strong>{{ sitter }}</strong> has been received.</p>
{% if date %}
<p>Your requested date is {{ date.strftime('%B %d, %Y') }}.</p>
{% endif %}
<p>We will contact you shortly to confirm the details.</p>
<p><a class="btn" href="{{ url_for('index') }}">Return to home</a></p>
""",
            name=name,
            sitter=sitter_name,
            date=booking_date,
        )
        return render_page("Booking Confirmation – Dog Sitting App", content)
    # GET request: display the booking form
    content = render_template_string(
        """
<h2>Book a Sitter</h2>
<form method="post" class="booking-form">
    <label for="name">Your Name:</label>
    <input type="text" id="name" name="name" required>

    <label for="sitter">Select Sitter:</label>
    <select id="sitter" name="sitter">
        {% for sitter in sitters %}
        <option value="{{ sitter.name }}">{{ sitter.name }} ({{ sitter.location }}, ${{ sitter.rate }}/hr)</option>
        {% endfor %}
    </select>

    <label for="date">Date:</label>
    <input type="date" id="date" name="date" required>

    <button type="submit" class="btn">Submit Booking</button>
</form>
""",
        sitters=sitter_catalog,
    )
    return render_page("Book a Sitter – Dog Sitting App", content)


@app.route("/about")
def about() -> str:
    """Render a simple About page describing the service."""
    content = render_template_string(
        """
<h2>About Dog Sitting App</h2>
<p>This demonstration app helps connect dog owners with trusted sitters in their area. Browse our sitters and schedule care at your convenience.</p>
<p>The project is built using <a href="https://flask.palletsprojects.com" target="_blank" rel="noopener">Flask</a>, a lightweight Python web framework. It illustrates how to set up routes, render templates and process form data within a simple web service.</p>
"""
    )
    return render_page("About – Dog Sitting App", content)


if __name__ == "__main__":  # pragma: no cover
    # Only run the development server if executed directly.  In
    # production, a WSGI server (e.g., Gunicorn) would serve the app.
    app.run(debug=True)