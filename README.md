# AI Powered GitHub PR Review Agent

A deployed full stack tool that analyses git diffs, detects potential risks, and generates structured code review insights using AI with safe fallback handling.

## Live Demo

Frontend: https://github-pr-review-agent-six.vercel.app
Backend API: https://github-pr-review-agent-h5zw.onrender.com/docs

Example workflow:

1. Paste a git diff
2. Click "Review PR"
3. Get structured analysis with risks and suggestions

## Features

* Parse Git diffs and extract changed files
* Detect potential risks (debug code, secrets, unsafe patterns)
* Suggest relevant test cases
* AI generated summary with fallback support
* Copy diff and results
* Clean React frontend UI

## Tech Stack

* Backend: FastAPI (Python)
* Frontend: React + TypeScript
* AI: OpenAI API with fallback handling

## How It Works

1. User pastes a git diff into the frontend
2. React sends the diff to the FastAPI backend
3. Backend analyses changes and detects risks
4. AI generates a structured review (with fallback if unavailable)
5. Results are displayed in a clean UI

## Example

Input:

```
diff --git a/login.py b/login.py
+ password = "123456"
+ print("debugging")
```

Output:

* Risk: Debug statement, hardcoded password
* Test suggestions: Authentication and edge cases
* Summary explaining impact

## Why This Project

This project demonstrates:

* Full stack development with React, TypeScript, and FastAPI
* API design and frontend backend integration
* AI feature design with graceful fallback handling
* Practical developer tooling for pull request analysis
* Deployment of a live web application using Vercel and Render

It reflects production style engineering rather than a simple demo project.

## Future Improvements

* GitHub PR link integration
* Enhanced AI structured outputs
* UI and UX improvements
* Authentication and user features


## Author

Peter Chithambo
