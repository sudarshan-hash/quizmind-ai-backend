<div align="center">

```
 ██████╗ ██╗   ██╗██╗███████╗███████╗███╗   ███╗██╗███╗   ██╗██████╗
██╔═══██╗██║   ██║██║╚══███╔╝██╔════╝████╗ ████║██║████╗  ██║██╔══██╗
██║   ██║██║   ██║██║  ███╔╝ █████╗  ██╔████╔██║██║██╔██╗ ██║██║  ██║
██║▄▄ ██║██║   ██║██║ ███╔╝  ██╔══╝  ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
╚██████╔╝╚██████╔╝██║███████╗███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
 ╚══▀▀═╝  ╚═════╝ ╚═╝╚══════╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝
                         ── AI Backend Engine ──
```

<h3>⚡ The brain behind your MCQs — powered by Groq, deployed on FastAPI Cloud.</h3>


</div>

---

## 🧠 What Even Is This?

You know that pain — you want to quiz yourself on React hooks at 2 AM, but making questions manually is... not happening. So you ask ChatGPT, copy-paste, format it, and lose the will to study entirely.

**QuizeMind-AI Backend** is the server that says: *"Bro, I got you."*

It takes a subject name, fires a precision-crafted prompt at **Groq's LPU™ Inference Engine**, and hands back **10 ready-to-render MCQs in clean JSON** — in the time it takes you to blink. No preprocessing. No regex nightmares. Just vibes and valid JSON.

---

## 🏗️ Architecture at a Glance

```
  [ React Frontend on Netlify ]
            │
            │  GET /model/{subject}
            ▼
  ┌─────────────────────────────┐
  │     FastAPI Application     │
  │  ┌───────────────────────┐  │
  │  │  Subject Validator    │  │   ← Only allows whitelisted subjects
  │  └──────────┬────────────┘  │
  │             │               │
  │  ┌──────────▼────────────┐  │
  │  │   Prompt Assembler    │  │   ← Injects subject into master prompt
  │  └──────────┬────────────┘  │
  │             │               │
  │  ┌──────────▼────────────┐  │
  │  │    Groq SDK Client    │  │   ← Hits Groq's LPU™ at warp speed
  │  └──────────┬────────────┘  │
  │             │               │
  │  ┌──────────▼────────────┐  │
  │  │  JSON Response Layer  │  │   ← Returns clean MCQ array
  │  └───────────────────────┘  │
  └─────────────────────────────┘
            │
            ▼
  [ Structured MCQ JSON Array ]
```

---

## 🚀 The Star of the Show: Groq SDK Integration

Here's the honest pitch — the AI integration is the whole point of this backend, and it's built to be fast, clean, and **zero post-processing required**.

### Why Groq over the usual suspects?

| Feature | Groq LPU™ | Traditional GPU Inference |
|---|---|---|
| Latency | ⚡ Ultra-low | 🐢 Variable |
| Throughput | 🚀 High tokens/sec | Moderate |
| Consistency | 🎯 Predictable | Can spike |
| Cost Efficiency | 💰 Optimized | Can get expensive |

### The Prompt Engineering Strategy

The real flex here isn't just "call AI and pray." The system uses **instruction-level prompt engineering** that enforces a strict JSON schema *inside the prompt itself* — no Pydantic parsing layer needed, no `json.loads` wrapped in ten try/catches.

```python
# The Groq client setup — clean, secure, minimal
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# The magic: structured output via prompt contract
response = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": prompt + instructions  # subject + JSON schema rules
        }
    ],
    model="<configured-model>"   # advanced Groq-available model
)
```

**What the prompt contract enforces:**
- Returns a **raw JSON array** — no markdown, no preamble, no "Sure! Here are your questions:"
- Each object follows a strict schema: `question`, `options[]`, `correct_answer`
- Pedagogically sound distractors — wrong answers that actually make you think
- Subject-specific language accuracy (you won't get a Python question with Java syntax)

---

## 📡 API Reference

### `GET /`
Health check. Returns a welcome message. Also useful for "is this thing on?" moments at 3 AM.

---

### `GET /model/{subject}`

The main event. Give it a subject, get back 10 MCQs.

**Path Parameter:**

| Parameter | Type | Description |
|---|---|---|
| `subject` | `string` | The topic to generate questions for |

**Supported Subjects:**

```
HTML  •  CSS  •  JAVA SCRIPT  •  TYPE SCRIPT  •  REACT  •  PYTHON  •  JAVA
```

**Example Request:**
```bash
curl https://your-api.fastapi.cloud/model/PYTHON
```

**Example Response:**
```json
[
  {
    "question": "Which of the following is used to define a function in Python?",
    "options": ["func", "def", "define", "function"],
    "correct_answer": "def"
  },
  ...9 more questions
]
```

**Error Response (invalid subject):**
```json
{
  "detail": "Subject not supported. Choose from: HTML, CSS, ..."
}
```

---

## 📬 Email Integration: Resend SDK
 
Most portfolio projects skip feedback entirely. This one doesn't.
 
The `/feedback` endpoint is powered by the **[Resend SDK](https://resend.com)** — a developer-first email API that makes sending transactional emails feel like it should have always been this easy.
 
```
[ User submits feedback on frontend ]
            │
            │  POST /feedback  { name, email, message }
            ▼
  ┌──────────────────────────────┐
  │   Pydantic validates schema  │   ← Name, email, feedback — all typed
  └──────────────┬───────────────┘
                 │
  ┌──────────────▼───────────────┐
  │     Resend SDK fires email   │   ← Templated HTML email, not plain text
  └──────────────┬───────────────┘
                 │
                 ▼
  📥 Lands in Sudarshan's inbox — formatted, readable, actionable
```
 
**Why Resend over nodemailer / SMTP config hell?**
 
```
✅  Three lines to send a production email — seriously
✅  Developer-first API, no SMTP credentials to cry over
✅  Custom HTML email templates — inbox looks 🔥, not like a 2003 alert
✅  Reliable deliverability — doesn't end up in spam
✅  Secure API key via os.environ — no hardcoded secrets
```
 
```
 
The email itself isn't a raw text dump — it's a **fully styled HTML template** with a gradient header, structured info blocks, and clean typography. Because if someone took the time to write feedback, they deserve a proper confirmation, and the developer deserves a readable inbox.
 
---
```
 
```

## 🌩️ Deployment: FastAPI Cloud

This backend is deployed on **[FastAPI Cloud](https://fastapi.tiangolo.com/deployment/)** — the official cloud platform by the FastAPI team themselves. Not some random PaaS with questionable cold starts.

```
Why FastAPI Cloud?

✅  Built and maintained by the creators of FastAPI
✅  Zero-config deployment for FastAPI apps
✅  Optimized runtime environment — no fighting with Dockerfile nonsense
✅  Scales seamlessly with the Groq SDK's throughput
✅  Native ASGI support — async all the way down

```
```
The backend is configured with a **production-grade CORS policy** to communicate securely with the frontend hosted on Netlify, ensuring no unauthorized origins can hit the AI generation endpoint.

---

## 🛠️ Tech Stack

| Layer | Technology | Why |
|---|---|---|
| **Framework** | FastAPI | Async, type-safe, fast. The trifecta. |
| **AI Engine** | Groq SDK | LPU™ = laughably fast inference |
| **Runtime** | Python 3.12+ | Latest stable, best type support |
| **Deployment** | FastAPI Cloud | Official. Managed. Zero drama. |
| **Secret Management** | `os.environ` | Classic, secure, universally understood |
| **CORS** | FastAPI Middleware | Production-hardened origin policy |
| **Email** | Resend SDK | Transactional email, developer-first API |
---


## 🔗 Project Links

| | Link |
|---|---|
| 🌐 **Live Frontend** | [quizmindai.netlify.app](https://quizmindai.netlify.app) |


---

<div align="center">

**Built with obsessive attention to AI response quality.**
*Part of the QuizeMind-AI ecosystem — where students actually enjoy studying (allegedly).*

**— Sudarshan Tambe**

</div>
