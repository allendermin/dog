# Dog Sitting App

This repository contains a simple web application that helps dog owners connect with local dog sitters.  The application is built using [Flask](https://flask.palletsprojects.com) — a lightweight web framework for Python.  It demonstrates basic features of a pet‑care marketplace, including a home page listing available sitters and a booking form for owners to request services.

## Features

- **Home page with sitter listings** – A list of dog sitters is displayed with information about their location, years of experience and hourly rate.  The home page is rendered from a Jinja2 template and populated with static data defined in `app.py`.
- **Booking form** – Owners can request a sitter by filling out a form that captures their name, the selected sitter and the desired date.  Upon submission, the app shows a confirmation page summarizing the request.  (No data is stored; this is just a demonstration.)
- **About page** – Provides a brief description of the service and how it works.

## Getting started

### Prerequisites

This project requires Python 3.9 or later.  Install the dependencies with pip:

```bash
pip install -r requirements.txt
```

### Running the application

From the project directory, launch the Flask development server:

```bash
export FLASK_APP=app.py
flask run --debug
```

By default the app runs on `http://127.0.0.1:5000`.  Open this URL in your browser to see the home page.  The `--debug` flag automatically reloads the server when code changes are detected.

### Project structure

- **app.py** – Main Flask application defining routes and view logic.
- **requirements.txt** – List of Python dependencies.
- **templates/** – Folder containing HTML templates for each page.
- **static/** – Folder containing static assets like CSS.

## Why Flask?

Flask makes it straightforward to create a simple web application.  A minimal application consists of instantiating a `Flask` object, registering route handlers using the `@app.route()` decorator and returning strings or templates to be rendered.  The official Flask quickstart guide shows how to write such a minimal app and explains that the `route()` decorator binds URLs to view functions【602236814666277†L15-L37】.

## License

This project is provided for demonstration purposes under the MIT license.  Feel free to adapt and extend it to build a more full‑featured pet‑care platform.
