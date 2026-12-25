"""
Chapter 7: Cloud Computing
Problem: give students their grade through a web service.
Topics : Web Service (Flask) and Containerization (Docker)
"""
import socket

from flask import Flask, request

app = Flask(__name__)


def get_grade(marks):
    if marks >= 80:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 50:
        return "D"
    return "F"


@app.route("/")
def home():
    return "Grade Service is running. Try /grade?marks=75"


@app.route("/grade")
def grade():
    try:
        marks = float(request.args.get("marks", ""))
    except ValueError:
        return {"error": "Please give a number, e.g. /grade?marks=75"}, 400

    if not 0 <= marks <= 100:
        return {"error": "Marks must be between 0 and 100"}, 400

    letter = get_grade(marks)
    return {
        "marks": marks,
        "grade": letter,
        "result": "Fail" if letter == "F" else "Pass",
        "served_by": socket.gethostname(),  # container ID inside Docker
    }


if __name__ == "__main__":
    # 0.0.0.0 lets requests from outside the container reach the app
    app.run(host="0.0.0.0", port=5000)
