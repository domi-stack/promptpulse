# ⚡ promptpulse

<p align="center">
  <img src="https://img.shields.io/badge/version-0.1.0-blueviolet?style=for-the-badge" />
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/python-3.9+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge" />
</p>

<p align="center">
  <b>Analyze, score and improve your prompts before sending them to any LLM.</b><br/>
  Stop wasting tokens on bad prompts. Get instant feedback from your terminal.
</p>

---

```bash
$ promptpulse analyze "Explain quantum computing"

  ⚡ promptpulse v0.1.0
  ─────────────────────────────────────────
  Score: 48/100  ⚠️  Needs improvement

  Issues found:
  ✗ Too vague — no target audience specified
  ✗ No output format requested
  ✗ Missing context or constraints

  Suggestions:
  → "Explain quantum computing to a 15-year-old using analogies.
     Keep it under 200 words and avoid technical jargon."

  Improved score: 91/100 ✅
  ─────────────────────────────────────────
```

## 🚀 Why promptpulse?

Prompts are the new code. Yet most developers send them raw, untested, and unoptimized — burning through rate limits and getting inconsistent results. **promptpulse** brings software engineering discipline to prompt writing:

- 📊 **Instant scoring** — know if your prompt is good before you send it
- 🔍 **Deep analysis** — detects vagueness, ambiguity, missing context, and more
- 💡 **Auto-suggestions** — rewrites your prompt to maximize clarity and output quality
- 🔌 **LLM-agnostic** — works with OpenAI, Anthropic, Mistral, Ollama, and any API
- 🖥️ **CLI-first** — plug it into your scripts, CI pipelines, or editor hooks

---

## 📦 Installation

```bash
pip install promptpulse
```

Or with pipx (recommended for CLI tools):

```bash
pipx install promptpulse
```

From source:

```bash
git clone https://github.com/domi-stack/promptpulse
cd promptpulse
pip install -e .
```

---

## ⚡ Quick start

### Analyze a prompt

```bash
promptpulse analyze "Write me a function"
```

### Analyze from file

```bash
promptpulse analyze --file my_prompt.txt
```

### Auto-improve mode

```bash
promptpulse improve "Summarize this article"
# Outputs an improved version ready to copy/paste
```

### Batch analysis

```bash
promptpulse batch prompts/*.txt --output report.json
```

### Watch mode (for iterative prompt writing)

```bash
promptpulse watch prompt.txt
# Re-analyzes on every file save
```

---

## 🧠 Scoring criteria

| Criterion         | Weight | Description                                      |
|-------------------|--------|--------------------------------------------------|
| Clarity           | 25%    | Is the intent unambiguous?                       |
| Specificity       | 20%    | Does it include enough context?                  |
| Output format     | 15%    | Is the expected output format defined?           |
| Audience          | 15%    | Is the target audience or tone specified?        |
| Constraints       | 15%    | Are limits (length, style, scope) stated?        |
| Actionability     | 10%    | Does it use clear action verbs?                  |

---

## 🔌 Python API

```python
from promptpulse import analyze, improve

result = analyze("Tell me about AI")
print(result.score)        # 42
print(result.issues)       # ['Too vague', 'No output format']
print(result.suggestions)  # ['Specify audience', ...]

better = improve("Tell me about AI")
print(better.prompt)       # Improved prompt string
print(better.score)        # 89
```

---

## 🔧 Configuration

Create a `promptpulse.toml` in your project root:

```toml
[analysis]
min_score = 70          # Fail CI if score is below this
language = "en"         # Prompt language hint
strict = false          # Enable strict mode (all criteria required)

[improve]
model = "claude-sonnet-4-20250514"   # Model used for auto-improvement
max_suggestions = 3

[output]
format = "pretty"       # pretty | json | minimal
color = true
```

---

## 🤖 CI/CD integration

Add promptpulse to your GitHub Actions workflow to enforce prompt quality:

```yaml
- name: Check prompt quality
  run: |
    pip install promptpulse
    promptpulse batch prompts/ --min-score 70 --fail-on-low
```

---

## 🗺️ Roadmap

- [ ] VS Code extension
- [ ] Support for system prompt analysis
- [ ] Multi-language prompts (ES, FR, DE...)
- [ ] Custom scoring rules via config
- [ ] Prompt history & diff tracking
- [ ] OpenTelemetry integration

---

## 🤝 Contributing

Contributions are very welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

```bash
git clone https://github.com/domi-stack/promptpulse
cd promptpulse
pip install -e ".[dev]"
pytest tests/
```

---

## 📄 License

MIT © [domi-stack](https://github.com/domi-stack)
