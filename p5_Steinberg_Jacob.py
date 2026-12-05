#p5_Steinberg_Jacob.py
#Jacob Steinberg
# COP 4045 - Homework 4 - Problem 5



import pathlib

import flask
from werkzeug import wrappers

import board_data

BASE_DIR = pathlib.Path(__file__).resolve().parent


def create_app(
    csv_file: pathlib.Path = BASE_DIR / "comments.csv",
    secret_file: pathlib.Path = BASE_DIR / ".secret_key",
    *,
    testing: bool = False,
) -> flask.Flask:
    """Create the Flask application and register its routes.

    Args:
        csv_file: Location of the persistent comments file.
        secret_file: Location of the persistent local session key.
        testing: Whether to enable Flask's testing mode.

    Returns:
        A configured Flask application.
    """
    app = flask.Flask(__name__)
    app.config.update(
        TESTING=testing, SECRET_KEY=board_data.load_secret_key(secret_file)
    )

    @app.route("/", methods=["GET", "POST"])
    def index() -> str | wrappers.Response:
        """Display the board and handle comment submissions.

        Returns:
            The main page or a redirect after a successful submission.
        """
        error = ""
        name = flask.session.get("name", "")
        comment = ""
        hashtags = ""

        if flask.request.method == "POST":
            name = flask.request.form.get("name", name).strip()
            comment = flask.request.form.get("comment", "").strip()
            hashtags = flask.request.form.get("hashtags", "").strip()
            if not name or not comment:
                error = "Please enter your name and a comment."
            else:
                board_data.save_comment(csv_file, name, comment, hashtags)
                flask.session["name"] = name
                # Redirect so refreshing the page does not post again.
                return flask.redirect(flask.url_for("index"))

        return flask.render_template(
            "index.html",
            comments=board_data.read_comments(csv_file),
            name=name,
            comment=comment,
            hashtags=hashtags,
            error=error,
        )

    @app.get("/search")
    def search() -> str:
        """Display comments matching the supplied search form fields.

        Returns:
            The search results page with the original criteria retained.
        """
        author = flask.request.args.get("author", "").strip()
        keywords = flask.request.args.get("keywords", "").strip()
        hashtags = flask.request.args.get("hashtags", "").strip()
        matches = board_data.search_comments(
            board_data.read_comments(csv_file), author, keywords, hashtags
        )
        return flask.render_template(
            "search.html",
            comments=matches,
            search_author=author,
            search_keywords=keywords,
            search_hashtags=hashtags,
        )

    return app


if __name__ == "__main__":
    create_app().run()
