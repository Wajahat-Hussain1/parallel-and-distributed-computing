# Chapter 7: Cloud Computing

## Overview
This program is a **Grade Calculator Web Service**. A user sends marks through a web address, and the service replies with the grade and pass/fail result.

It demonstrates a **web service** built with Flask and its **containerization** with Docker, the technique used to package applications for the cloud.

## The Problem
A script on one laptop can only be used on that laptop, and it may fail on another computer with a different setup. A web service lets clients request results through a URL, and a container packages the program with everything it needs so it runs the same way on any machine that has Docker.

## Key Concepts Demonstrated

- **Web Service (`Flask`):**
  The `/grade` route reads the marks from the URL and returns the answer as JSON.

- **Input Validation:**
  Text or marks outside 0 to 100 produce an error message with status code 400.

- **Dockerfile:**
  The instructions for building the image: start from Python 3.12, install Flask, copy the program and run it.

- **Image and Container:**
  An image is the packaged application. A container is a running copy of that image.

- **Port Mapping (`-p`):**
  Connects port 5000 on the computer to port 5000 inside the container.

## Grading Scale
| Marks | Grade |
|---|---|
| 80 to 100 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| 50 to below 60 | D |
| Below 50 | F |

## Example Responses
These come from testing the app without Docker:

```text
/grade?marks=85   {"grade":"A","marks":85.0,"result":"Pass","served_by":"vm"}
/grade?marks=42   {"grade":"F","marks":42.0,"result":"Fail","served_by":"vm"}
/grade?marks=150  {"error":"Marks must be between 0 and 100"}
/grade?marks=abc  {"error":"Please give a number, e.g. /grade?marks=75"}
```

`served_by` is the name of the machine that answered. Inside Docker it shows the container ID instead.

## How to Run with Docker
Start Docker Desktop, then run:

```bash
cd "chapter 7"
docker build -t grade-service .
docker run --rm -p 127.0.0.1:5000:5000 grade-service
```

Open `http://localhost:5000/grade?marks=75` in a browser. Press `Ctrl+C` to stop.

## How to Run without Docker
```bash
pip install flask
python grade_service.py
```
