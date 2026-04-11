# Github PR review agent
## Demo

Frontend: https://github-pr-review-agent-six.vercel.app
Backend API: https://github-pr-review-agent-h5zw.onrender.com/docs

Example workflow:

1. Paste a git diff
2. Click "Review PR"
3. Get structured analysis with risks and suggestions

---


A full-stack AI-powered tool that reviews pull request diffs and provides structured feedback including risk analysis, test suggestions and summary insights.

## Features

* Parse Git diffs and extract changed files
* Detect potential risks (debug code, secrets, unsafe patterns)
* Suggest relevant test cases
* AI-generated summary with fallback if unavailable
* Copy diff and results
* Clean React frontend UI

## Tech Stack

* Backend: FastAPI (Python)
* Frontend: React + TypeScript
* AI: OpenAI API with fallback handling

## How It Works

1. Paste a Git diff into the UI
2. Click "Review PR"
3. The system:

   * Extracts files
   * Detects risks
   * Suggests tests
   * Generates a summary

## Example

Input:

```
diff --git a/login.py b/login.py
+ password = "123456"
+ print("debugging")
```

Output:

* Risk: Debug statement, hardcoded password
* Test suggestions: Authentication + edge cases
* Summary explaining impact

## Future Improvements

* GitHub PR integration
* Better AI structured outputs
* UI enhancements
* Authentication

## Why This Project

This project demonstrates:

* Full-stack development (React + FastAPI)
* API design and integration
* AI-powered feature with fallback handling
* Clean UI/UX 
* code review automation

It reflects production style thinking, not just a demo.


## Author

Peter Chithambo

