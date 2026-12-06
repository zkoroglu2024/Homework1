"""
COP 4045 - Homework 4, Problem 5: Web Comment Board Application
Author: Ziya Batur Koroglu

Run:   python p5_koroglu_ziya.py
Open:  http://127.0.0.1:5000/
"""
import csv
import os
from datetime import datetime

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "cop4045-homework4-comment-board"   # needed for the session

AUTHOR_NAME = "Ziya Batur Koroglu"
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "comments.csv")
FIELDS = ["author", "datetime", "comment", "hashtags"]


# ---------------- simple CSV "database" ----------------
def load_comments():
    """Return the list of all saved comments (newest first)."""
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, newline="", encoding="utf-8") as f:
        comments = list(csv.DictReader(f))
    comments.reverse()
    return comments


def save_comment(author, text, hashtags):
    """Append one comment to the CSV file."""
    new_file = not os.path.exists(DB_FILE)
    with open(DB_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerow({
            "author": author,
            "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "comment": text,
            "hashtags": hashtags,
        })


def clean_hashtags(text):
    """Turn '#NBA, Heat  #nba' into '#NBA,#Heat' (no duplicates)."""
    tags = []
    for word in text.replace(",", " ").split():
        tag = "#" + word.lstrip("#")
        if len(tag) > 1 and tag.lower() not in [t.lower() for t in tags]:
            tags.append(tag)
    return ",".join(tags)


def matches(comment, author, items):
    """True if the comment matches the author and ALL the search items."""
    if author and author.lower() not in comment["author"].lower():
        return False
    text = (comment["comment"] + " " + comment["hashtags"]).lower()
    for item in items:
        if item.startswith("#"):
            tags = [t.lower() for t in comment["hashtags"].split(",")]
            if item.lower() not in tags:
                return False
        elif item.lower() not in text:
            return False
    return True


# ---------------- routes ----------------
@app.route("/", methods=["GET", "POST"])
def comments_page():
    """Comment page: login form or new-comment form, plus all comments."""
    if request.method == "POST":
        if "username" in request.form:                 # the login form
            name = request.form["username"].strip()
            if name:
                session["username"] = name
        elif "username" in session:                    # the comment form
            text = request.form.get("comment", "").strip()
            if text:
                save_comment(session["username"], text,
                             clean_hashtags(request.form.get("hashtags", "")))
        return redirect(url_for("comments_page"))      # avoid re-posting on refresh

    return render_template("comments.html",
                           user=session.get("username"),
                           comments=load_comments(),
                           author_name=AUTHOR_NAME)


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("comments_page"))


@app.route("/search")
def search_page():
    """Search page: shows the search form and the matching comments."""
    author = request.args.get("author", "").strip()
    query = request.args.get("query", "").strip()
    items = query.replace(",", " ").split()
    results = [c for c in load_comments() if matches(c, author, items)]
    return render_template("search.html",
                           user=session.get("username"),
                           author=author, query=query,
                           comments=results,
                           author_name=AUTHOR_NAME)


if __name__ == "__main__":
    app.run(debug=True)
