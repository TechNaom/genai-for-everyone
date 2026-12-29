"""The outside sources of every lesson: original papers and official guides.

python tools/sources.py check   opens every link and compares its title
python tools/sources.py put     writes "Where this comes from" at the end of each lesson
"""
import html
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[1]
ax = lambda n: f"https://arxiv.org/abs/{n}"
claude = "https://platform.claude.com/docs/en/"
# short name: (link, words that must be in the title of the page, title to show, who)
LINKS = {
    "attention": (ax("1706.03762"), "Attention Is All You Need", "Attention Is All You Need", "Vaswani and others, 2017"),
    "gpt3": (ax("2005.14165"), "Language Models are Few-Shot Learners", "Language Models are Few-Shot Learners", "Brown and others, 2020"),
    "foundation": (ax("2108.07258"), "Opportunities and Risks of Foundation Models", "On the Opportunities and Risks of Foundation Models", "Stanford, 2021"),
    "bpe": (ax("1508.07909"), "Rare Words with Subword Units", "Neural Machine Translation of Rare Words with Subword Units", "Sennrich and others, 2015"),
    "instruct": (ax("2203.02155"), "follow instructions with human feedback", "Training language models to follow instructions with human feedback", "Ouyang and others, 2022"),
    "osaid": ("https://opensource.org/ai/open-source-ai-definition", "Open Source AI Definition", "The Open Source AI Definition", "Open Source Initiative"),
    "hub": ("https://huggingface.co/docs/hub/models-the-hub", "Model Hub", "The Model Hub", "Hugging Face documentation"),
    "modelcards": (ax("1810.03993"), "Model Cards for Model Reporting", "Model Cards for Model Reporting", "Mitchell and others, 2018"),
    "messages": (claude + "build-with-claude/working-with-messages", "Messages", "Using the Messages API", "Claude documentation"),
    "keys": ("https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html", "Secrets Management", "Secrets Management Cheat Sheet", "OWASP"),
    "hallusurvey": (ax("2311.05232"), "Survey on Hallucination in Large Language Models", "A Survey on Hallucination in Large Language Models", "Huang and others, 2023"),
    "truthful": (ax("2109.07958"), "TruthfulQA", "TruthfulQA: Measuring How Models Mimic Human Falsehoods", "Lin and others, 2021"),
    "nist": ("https://www.nist.gov/itl/ai-risk-management-framework", "AI Risk Management Framework", "AI Risk Management Framework", "NIST, the US standards institute"),
    "promptguide": (claude + "build-with-claude/prompt-engineering/overview", "Prompt engineering", "Prompt engineering overview", "Claude documentation"),
    "promptreport": (ax("2406.06608"), "The Prompt Report", "The Prompt Report: a survey of prompting techniques", "Schulhoff and others, 2024"),
    "cot": (ax("2201.11903"), "Chain-of-Thought Prompting", "Chain-of-Thought Prompting Elicits Reasoning", "Wei and others, 2022"),
    "stepbystep": (ax("2205.11916"), "Zero-Shot Reasoners", "Large Language Models are Zero-Shot Reasoners", "Kojima and others, 2022"),
    "selfcons": (ax("2203.11171"), "Self-Consistency", "Self-Consistency Improves Chain of Thought Reasoning", "Wang and others, 2022"),
    "selfrefine": (ax("2303.17651"), "Self-Refine", "Self-Refine: Iterative Refinement with Self-Feedback", "Madaan and others, 2023"),
    "schema": ("https://json-schema.org/learn/getting-started-step-by-step", "Creating your first schema", "Creating your first schema", "JSON Schema"),
    "structured": (claude + "build-with-claude/structured-outputs", "Structured outputs", "Structured outputs", "Claude documentation"),
    "rag": (ax("2005.11401"), "Retrieval-Augmented Generation", "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", "Lewis and others, 2020"),
    "middle": (ax("2307.03172"), "Lost in the Middle", "Lost in the Middle: How Language Models Use Long Contexts", "Liu and others, 2023"),
    "word2vec": (ax("1301.3781"), "Efficient Estimation of Word Representations", "Efficient Estimation of Word Representations in Vector Space", "Mikolov and others, 2013"),
    "sbert": (ax("1908.10084"), "Sentence-BERT", "Sentence-BERT", "Reimers and Gurevych, 2019"),
    "hnsw": (ax("1603.09320"), "Hierarchical Navigable Small World", "Approximate nearest neighbor search with HNSW graphs", "Malkov and Yashunin, 2016"),
    "chroma": ("https://docs.trychroma.com/docs/overview/introduction", "Chroma", "Chroma documentation", "Chroma"),
    "ragas": (ax("2309.15217"), "Automated Evaluation of Retrieval Augmented Generation", "Ragas: Automated Evaluation of Retrieval Augmented Generation", "Es and others, 2023"),
    "contextual": ("https://www.anthropic.com/news/contextual-retrieval", "Contextual Retrieval", "Introducing Contextual Retrieval", "Anthropic, 2024"),
    "agents": ("https://www.anthropic.com/engineering/building-effective-agents", "Building Effective", "Building effective agents", "Anthropic, 2024"),
    "react": (ax("2210.03629"), "ReAct", "ReAct: Synergizing Reasoning and Acting in Language Models", "Yao and others, 2022"),
    "toolformer": (ax("2302.04761"), "Toolformer", "Toolformer: Language Models Can Teach Themselves to Use Tools", "Schick and others, 2023"),
    "tooluse": (claude + "agents-and-tools/tool-use/overview", "Tool use", "Tool use", "Claude documentation"),
    "mcp": ("https://modelcontextprotocol.io/docs/getting-started/intro", "Model Context Protocol", "What is the Model Context Protocol?", "MCP documentation"),
    "reflexion": (ax("2303.11366"), "Reflexion", "Reflexion: Language Agents with Verbal Reinforcement Learning", "Shinn and others, 2023"),
    "autogen": (ax("2308.08155"), "AutoGen", "AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation", "Wu and others, 2023"),
    "mas": ("https://www.anthropic.com/engineering/multi-agent-research-system", "multi-agent research system", "How we built our multi-agent research system", "Anthropic, 2025"),
    "whyfail": (ax("2503.13657"), "Why Do Multi-Agent LLM Systems Fail", "Why Do Multi-Agent LLM Systems Fail?", "Cemri and others, 2025"),
    "n8n": ("https://docs.n8n.io/", "n8n", "n8n documentation", "n8n"),
    "checklist": (ax("2005.04118"), "Behavioral Testing of NLP models with CheckList", "Beyond Accuracy: Behavioral Testing of NLP Models with CheckList", "Ribeiro and others, 2020"),
    "judge": (ax("2306.05685"), "Judging LLM-as-a-Judge", "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", "Zheng and others, 2023"),
    "develop": (claude + "test-and-evaluate/develop-tests", "evaluations", "Define success and build evaluations", "Claude documentation"),
    "bertscore": (ax("1904.09675"), "BERTScore", "BERTScore: Evaluating Text Generation with BERT", "Zhang and others, 2019"),
    "owasp": ("https://genai.owasp.org/llm-top-10/", "LLM", "Top 10 risks for LLM applications", "OWASP"),
    "indirect": (ax("2302.12173"), "Indirect Prompt Injection", "Not what you've signed up for: Indirect Prompt Injection", "Greshake and others, 2023"),
    "authz": ("https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html", "Authorization", "Authorization Cheat Sheet", "OWASP"),
    "injection": ("https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html", "Prompt Injection Prevention", "LLM Prompt Injection Prevention Cheat Sheet", "OWASP"),
    "redteam": (ax("2202.03286"), "Red Teaming Language Models with Language Models", "Red Teaming Language Models with Language Models", "Perez and others, 2022"),
    "shades": ("https://proceedings.mlr.press/v81/buolamwini18a.html", "Gender Shades", "Gender Shades", "Buolamwini and Gebru, 2018"),
    "tradeoffs": (ax("1609.05807"), "Inherent Trade-Offs in the Fair Determination of Risk Scores", "Inherent Trade-Offs in the Fair Determination of Risk Scores", "Kleinberg and others, 2016"),
    "fairml": ("https://fairmlbook.org/", "Fairness and machine learning", "Fairness and Machine Learning, a free book", "Barocas, Hardt and Narayanan"),
    "wcag": ("https://www.w3.org/TR/WCAG22/", "Web Content Accessibility Guidelines", "Web Content Accessibility Guidelines 2.2", "W3C"),
    "factor": ("https://12factor.net/config", "Twelve-Factor", "The Twelve-Factor App: Config", "Adam Wiggins"),
    "flask": ("https://flask.palletsprojects.com/en/stable/quickstart/", "Quickstart", "Flask quickstart", "Flask documentation"),
    "caching": (claude + "build-with-claude/prompt-caching", "Prompt caching", "Prompt caching", "Claude documentation"),
    "frugal": (ax("2305.05176"), "FrugalGPT", "FrugalGPT: using LLMs while reducing cost", "Chen and others, 2023"),
    "routellm": (ax("2406.18665"), "RouteLLM", "RouteLLM: Learning to Route LLMs with Preference Data", "Ong and others, 2024"),
    "breaker": ("https://martinfowler.com/bliki/CircuitBreaker.html", "Circuit Breaker", "Circuit Breaker", "Martin Fowler"),
    "sremon": ("https://sre.google/sre-book/monitoring-distributed-systems/", "Monitoring", "Monitoring Distributed Systems", "Google, SRE Book"),
    "otel": ("https://opentelemetry.io/docs/specs/semconv/gen-ai/", "generative AI", "Common names for AI measurements", "OpenTelemetry"),
    "canary": ("https://sre.google/workbook/canarying-releases/", "Canar", "Canarying Releases", "Google, SRE Workbook"),
    "actions": ("https://docs.github.com/en/actions/get-started/quickstart", "GitHub Actions", "Quickstart for GitHub Actions", "GitHub documentation"),
    "revert": ("https://git-scm.com/docs/git-revert", "git-revert", "git revert", "Git documentation"),
    "postmortem": ("https://sre.google/sre-book/postmortem-culture/", "Postmortem Culture", "Postmortem Culture: Learning from Failure", "Google, SRE Book"),
    "debt": ("https://research.google/pubs/hidden-technical-debt-in-machine-learning-systems/", "Hidden Technical Debt", "Hidden Technical Debt in Machine Learning Systems", "Sculley and others, 2015"),
    "pair": ("https://pair.withgoogle.com/guidebook/", "Guidebook", "People + AI Guidebook", "Google"),
    "rules": ("https://developers.google.com/machine-learning/guides/rules-of-ml", "Rules of Machine Learning", "Rules of Machine Learning", "Martin Zinkevich, Google"),
    "legal": (ax("2405.20362"), "Hallucination-Free", "Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools", "Magesh and others, 2024"),
    "readme": ("https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes", "README", "About README files", "GitHub documentation"),
    "license": ("https://choosealicense.com/", "Choose", "Choose an open source license", "GitHub"),
}
# lesson: which source, and what the learner finds there
LESSONS = {
    "1-1": [("attention", "The paper behind today's language models."), ("foundation", "What such models can do, and what can go wrong.")],
    "1-2": [("attention", "How a model looks at all the words at once."), ("bpe", "How words are cut into pieces."), ("instruct", "How a model learns to follow what people ask.")],
    "1-3": [("osaid", "What \"open\" really means for an AI."), ("hub", "Where open models are shared."), ("modelcards", "The short description that every model should have.")],
    "1-4": [("messages", "How a program talks to a model."), ("keys", "How to keep a secret key secret.")],
    "1-5": [("hallusurvey", "Why models invent things, and what helps."), ("truthful", "A test that shows how models repeat common mistakes."), ("nist", "How companies think about the risks of AI.")],
    "1-6": [("promptguide", "What to try when an answer is not good."), ("nist", "How to name and weigh a risk.")],
    "2-1": [("promptguide", "The official advice, from simple to advanced."), ("promptreport", "A large collection of prompting techniques, with their names.")],
    "2-2": [("gpt3", "Shows that a few examples in the prompt can teach a task."), ("cot", "Shows that writing the steps helps with hard questions."), ("stepbystep", "The well-known words \"Let's think step by step\".")],
    "2-3": [("selfcons", "Ask several times and take the most common answer."), ("selfrefine", "Let the model improve its own answer."), ("cot", "The idea that both build on.")],
    "2-4": [("schema", "Write down the shape that your data must have."), ("structured", "Make a model answer in exactly that shape.")],
    "2-5": [("agents", "When a chain of small prompts is better than one big one."), ("promptreport", "The names of the techniques you combine.")],
    "2-6": [("promptguide", "Improve one thing at a time."), ("develop", "Decide first what a good answer is.")],
    "3-1": [("rag", "The paper that gave RAG its name."), ("middle", "Why a very long prompt is not always the answer.")],
    "3-2": [("word2vec", "The famous paper about words as numbers."), ("sbert", "The same for whole sentences.")],
    "3-3": [("hnsw", "How a search finds near neighbours without looking at everything."), ("chroma", "The guide of one vector database.")],
    "3-4": [("rag", "The original pipeline."), ("contextual", "A way to make the pieces easier to find."), ("chroma", "The commands you need.")],
    "3-5": [("middle", "Models can miss what stands in the middle."), ("ragas", "How to measure the search and the answer separately."), ("contextual", "One fix for pieces that lost their context.")],
    "3-6": [("rag", "The idea that you build today."), ("ragas", "What to measure when it is built.")],
    "4-1": [("agents", "The difference between a fixed workflow and an agent."), ("react", "Think, act, look, and again: the loop behind many agents.")],
    "4-2": [("tooluse", "How a model asks your program to run a tool."), ("toolformer", "An early paper about models that use tools."), ("mcp", "One common plug for many tools.")],
    "4-3": [("react", "Planning and acting in turns."), ("reflexion", "An agent that learns from its own mistakes."), ("agents", "When to stop, and when to ask a person.")],
    "4-4": [("autogen", "Several agents that talk to each other."), ("mas", "What worked and what did not in a real product."), ("whyfail", "The common ways in which such teams fail.")],
    "4-5": [("n8n", "The guide of one tool for building without code."), ("agents", "When a simple workflow is enough.")],
    "4-6": [("react", "The loop that you build today."), ("tooluse", "How to describe a tool well.")],
    "5-1": [("checklist", "Test a language model like software, one ability at a time."), ("develop", "From a goal to a set of tests.")],
    "5-2": [("judge", "How well an AI judge agrees with people, and where it is unfair."), ("bertscore", "Compare two texts by meaning, not by equal words."), ("develop", "Which way of grading fits which task.")],
    "5-3": [("owasp", "The list of the biggest risks."), ("indirect", "The paper about orders hidden inside a document."), ("authz", "How to check who may see what.")],
    "5-4": [("shades", "Face analysis worked much worse for some people than for others."), ("tradeoffs", "Why you cannot have every kind of fairness at once."), ("fairml", "The whole subject, step by step."), ("wcag", "How to build pages that everybody can use.")],
    "5-5": [("injection", "Practical defences, layer by layer."), ("owasp", "What you have to defend against."), ("redteam", "Let one model attack another to find the gaps.")],
    "5-6": [("nist", "A frame for your report."), ("owasp", "A list to pick your attacks from."), ("develop", "How to choose a goal that you can measure.")],
    "6-1": [("factor", "Why settings belong outside the code."), ("flask", "Your first service in a few lines.")],
    "6-2": [("caching", "Pay less for text that you send again and again."), ("frugal", "Use a cheap model first, and a costly one only when needed."), ("routellm", "How to choose the right model for each question.")],
    "6-3": [("breaker", "What to do when a service that you need is down."), ("osaid", "What to check before you call a model open."), ("routellm", "Two models behind one door.")],
    "6-4": [("sremon", "Which few numbers to watch first."), ("otel", "Common names, so that every tool understands your notes.")],
    "6-5": [("actions", "Run your tests by themselves at every change."), ("canary", "Give a change to a few users first."), ("revert", "How to go back safely.")],
    "6-6": [("factor", "Settings outside the code."), ("breaker", "The second model as a safety net."), ("sremon", "What a health check should tell you.")],
    "7-1": [("pair", "Begin with the person, not with the technology."), ("rules", "Start simple, and measure early.")],
    "7-2": [("postmortem", "How good teams write about failure without blame."), ("debt", "Why the model is only a small part of the system.")],
    "7-3": [("rules", "Get a simple version working from start to end first."), ("agents", "Add complexity only when it helps.")],
    "7-4": [("legal", "How often legal AI tools with RAG still invented things."), ("rag", "The method behind such tools."), ("pair", "How to let people check an AI.")],
    "7-5": [("rules", "Good material for system design questions."), ("debt", "What breaks after the demo.")],
    "7-6": [("readme", "What a good project page tells first."), ("license", "How others may use your work.")],
}
START, END = "<!-- sources -->", "<!-- /sources -->"


def check() -> int:
    missing = {k for rows in LESSONS.values() for k, _ in rows} ^ set(LINKS)
    head = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) link-check"}

    def one(item):
        name, (url, words, *_) = item
        try:
            r = httpx.get(url, headers=head, follow_redirects=True, timeout=25)
            t = re.search(r"<title[^>]*>(.*?)</title>", r.text, re.S | re.I)
            title = " ".join(html.unescape(t[1]).split()) if t else ""
            heads = " ".join(re.sub(r"<[^>]+>", " ", html.unescape(h)) for h in re.findall(r"<h[12][^>]*>(.*?)</h[12]>", r.text, re.S | re.I))
            seen = " ".join(f"{title} {heads}".split())  # some sites put another name on the tab
            return name, r.status_code, words.lower() in seen.lower(), seen[:160], str(r.url)
        except Exception as e:
            return name, 0, False, repr(e)[:90], url

    with ThreadPoolExecutor(6) as pool:
        rows = list(pool.map(one, LINKS.items()))
    bad = [r for r in rows if r[1] != 200 or not r[2]]
    for r in bad:
        print(*r, sep=" | ")
    print(f"{len(rows)} links, {len(bad)} to look at; names not matched: {missing or 'none'}")
    return bool(bad or missing)


def put() -> None:
    for n, rows in LESSONS.items():
        page = next((ROOT / "chapters").glob(f"session-{n}-*/lesson.html"))
        text = re.sub(rf"\n?{START}.*?{END}\n?", "", page.read_text(encoding="utf-8"), flags=re.S)
        items = "\n".join(f'    <li><a href="{LINKS[k][0]}">{html.escape(LINKS[k][2])}</a> <span>{html.escape(LINKS[k][3])}</span><br>{html.escape(say, quote=False)}</li>' for k, say in rows)
        block = f'\n{START}\n<section class="sources" id="sources">\n  <h2>Where this comes from</h2>\n  <p>Original papers and official guides. Read one when you want to know more.</p>\n  <ul>\n{items}\n  </ul>\n</section>\n{END}\n'
        at = text.rindex('<div class="chapter-nav">')
        at = text.rindex("\n", 0, at) + 1
        page.write_text(text[:at].rstrip("\n") + "\n" + block + "\n" + text[at:], encoding="utf-8", newline="\n")
    print(len(LESSONS), "lessons")


if __name__ == "__main__":
    sys.exit(check() if sys.argv[1:] != ["put"] else put())
