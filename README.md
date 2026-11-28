# InterviewIQ – AI-Powered Mock Interview Coach

InterviewIQ is an AI-powered interview evaluation system that analyzes candidate responses, evaluates answer relevance, detects filler words, and provides personalized feedback.

Built using Python and Groq's OpenAI-compatible API, InterviewIQ demonstrates how to build an AI agent with native LLM tool calling, Python function execution, session memory, and conversational coaching — without relying on LangChain or LangGraph.

## Key Features

- **Filler Word Detection:** Identifies common filler words such as `um`, `like`, and `basically`.
- **STAR Structure Evaluation:** Evaluates behavioral answers based on Situation, Task, Action, and Result.
- **Answer Relevance Scoring:** Calculates a relevance score based on expected keywords and concepts associated with the interview question.
- **AI-Powered Evaluation:** Uses an LLM to select relevant tools, interpret their outputs, and generate constructive feedback.
- **Session Memory:** Stores interview questions, candidate answers, evaluation results, scores, and feedback throughout a session.
- **AI Interview Coach:** Allows candidates to ask questions about their performance, identify weaknesses, compare answers, and receive improvement recommendations.
- **Performance Analytics:** Calculates average relevance scores and identifies the strongest and weakest answers.

## Architecture

InterviewIQ uses a tool-calling architecture in which the LLM decides which Python functions to execute. The application executes those functions and sends their results back to the LLM for interpretation.

```text
                 Candidate
                     |
                     v
              Interview Question
              + Candidate Answer
                     |
                     v
              Evaluator Agent
                     |
             LLM Tool Selection
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Filler       STAR     Relevance
       Detector    Checker    Scorer
          |          |          |
          +----------+----------+
                     |
                     v
              Tool Execution
                 (Python)
                     |
                     v
             Tool Results
                     |
                     v
               LLM Analysis
                     |
                     v
             Interview Feedback
                     |
                     v
              Session Memory
                     |
                     v
              Coach Agent
                     |
                     v
          Personalized Coaching
```

## How It Works

### 1. Rule-Based Evaluation Tools

InterviewIQ uses three independent Python functions.

| Tool | Responsibility |
|---|---|
| `detect_filler_words` | Detects common filler words in candidate responses. |
| `check_star_structure` | Checks the presence of Situation, Task, Action, and Result. |
| `score_relevance` | Calculates answer relevance using expected keywords. |

These functions are exposed to the LLM through JSON tool schemas.

### 2. LLM Tool Calling

The evaluator agent follows an iterative tool-calling workflow:

1. Receives the interview question and candidate answer.
2. Sends the request and available tool definitions to the LLM.
3. The LLM selects the relevant tools and provides their arguments.
4. The Python application executes the requested functions.
5. Tool results are returned to the LLM.
6. The LLM interprets the results and generates structured interview feedback.

This approach keeps tool execution under application control while allowing the LLM to decide which tools are relevant.

### 3. Session Memory

An `InterviewSession` class maintains the history of an interview session.

Each evaluation stores:

- Interview question
- Candidate answer
- Relevance score
- Individual tool results
- Generated feedback

The session also provides methods to calculate the average relevance score and identify the weakest-performing question.

### 4. AI Interview Coach

The coach receives the candidate's meta-question along with the stored interview history.

Examples:

- Which question did I perform worst on?
- What are my biggest weaknesses?
- How am I performing overall?
- What should I focus on improving?
- Did I perform better on my second question?

The LLM uses the stored evaluation data to generate contextual coaching responses.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and tool execution |
| Groq API | LLM inference |
| GPT-OSS 120B | Evaluation and coaching |
| OpenAI Python SDK | OpenAI-compatible API integration |
| Python-dotenv | Environment variable management |

## Project Structure

```text
InterviewIQ/
│
├── agent/
│   ├── __init__.py
│   ├── evaluator.py
│   ├── coach.py
│   ├── session.py
│   ├── tool_schemas.py
│   └── tool_executor.py
│
├── tools/
│   ├── __init__.py
│   ├── filler_detector.py
│   ├── star_checker.py
│   └── relevance_scorer.py
│
├── llm_client.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- A Groq API key

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd InterviewIQ
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If you haven't created `requirements.txt` yet, install the required packages:

```bash
pip install openai python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

You can obtain an API key from [Groq Console](https://console.groq.com/).

### 5. Run the application

```bash
python main.py
```

## Example Evaluation

**Interview Question:**

How did you improve API performance?

**Candidate Answer:**

> In my previous company, our APIs were slow. My responsibility was to improve performance. I implemented Redis caching. As a result, response time decreased by 40%.

**Example Evaluation Results:**

| Evaluation | Result |
|---|---|
| Filler words | 0 detected |
| Situation | Present |
| Task | Present |
| Action | Present |
| Result | Present |
| Relevance score | Calculated from expected concepts |

The evaluator also generates feedback explaining the strengths of the response and suggesting areas for improvement.

## Design Decisions

### Why Native Python Tool Calling?

Instead of using an agent framework, InterviewIQ implements the tool-calling workflow directly using the OpenAI-compatible SDK.

This provides hands-on experience with:

- LLM function and tool calling.
- JSON tool schemas.
- Dynamic Python function execution.
- Message history and tool responses.
- Iterative agent execution.
- Application-managed session memory.

The implementation also makes the underlying agent workflow easier to understand, debug, and customize.

### Why Separate Evaluation Tools?

Each evaluation responsibility is implemented independently.

This makes the tools reusable, testable, and easier to maintain. The LLM focuses on selecting tools and interpreting their results rather than implementing deterministic evaluation logic itself.

## Current Limitations

- Relevance scoring is based on keyword matching, not complete semantic understanding.
- STAR detection uses predefined phrases and may miss valid variations.
- Expected relevance concepts are currently generated by the LLM, which can lead to inconsistent scoring.
- Session history is stored in memory and is not persistent across application restarts.
- Evaluation quality depends on the selected LLM and its tool-calling behavior.

## Future Improvements

- Build an interactive Gradio interface.
- Add a final interview performance report.
- Introduce a predefined interview question bank with expected concepts.
- Improve relevance scoring using semantic evaluation.
- Add persistent session storage.
- Introduce a separate Interviewer Agent to dynamically select the next question.
- Add automated evaluation tests and agent observability.

## Learning Outcomes

This project demonstrates practical implementation of:

- Building LLM-powered applications.
- Native function/tool calling.
- Agent execution loops.
- Rule-based evaluation tools.
- Session state and conversation history.
- Context-aware AI coaching.
- Structured LLM outputs and feedback generation.

---

**InterviewIQ** — Helping candidates understand their interview performance through AI-powered evaluation and personalized coaching.
