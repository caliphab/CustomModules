"""
API Tester
==========

A lightweight Flask application that serves a web interface for testing
REST APIs.

The application renders a single page where users can specify an API
endpoint, send requests, and inspect the returned responses.

Author:
    Inventor Caliph

Requirements:
    - Flask

Run:
    python app.py

Default URL:
    http://127.0.0.1:5000/

Custom URL Example:
    http://127.0.0.1:5000/api/signup

Project Structure:
    app.py
    templates/
        testpage.html
"""

from flask import Flask, render_template

# ---------------------------------------------------------------------
# Create the Flask application.
#
# __name__ tells Flask where to locate templates, static files,
# and other project resources.
# ---------------------------------------------------------------------
app = Flask(__name__)


@app.route("/")
@app.route("/<path:customUrl>")
def index(customUrl=None):
    """
    Home Page

    Renders the API Tester interface.

    Parameters
    ----------
    customUrl : str, optional
        An API endpoint supplied through the URL.

        Example:

            http://127.0.0.1:5000/api/signup

        If no endpoint is supplied, None is used.

    Returns
    -------
    HTML
        The API Tester web interface.

    Notes
    -----
    The template can use the supplied URL to automatically populate
    the request field, allowing users to begin testing immediately.
    """
    url = customUrl

    if url == "your custom url here": #You can have multiples of this
        # What to do in this case
        # Add a return jsonify data that can later be passed to the template if desired.
        pass

    # Render the main interface.
    return render_template("testpage.html")


# ---------------------------------------------------------------------
# Start the development server.
#
# debug=True automatically reloads the application whenever changes
# are made during development.
#
# Remove debug=True before deploying to production.
# ---------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)