# Human-in-the-loop-scientific-solver

**Hilss** is a Codex skill for exploring scientific questions, checking mathematical arguments and testing proposed solutions. It works in the researcher's language.

## Try a question

> Hilss, we doubled both batch size and the interval between model updates. Runtime fell by 30%, but local stress errors grew. What can we infer, and which two runs would separate the effects? Discuss only.

> Hilss，帮我检查这个递推模型的稳定性推导。指出最弱的假设，给出一个能检验它的反例。

## Install

Clone into your personal Codex skills directory. Choose the command for your shell.

**PowerShell**

```powershell
git clone https://github.com/yanglangyuan/Human-in-the-loop-scientific-solver.git "$HOME/.codex/skills/hilss"
```

**macOS or Linux**

```sh
git clone https://github.com/yanglangyuan/Human-in-the-loop-scientific-solver.git ~/.codex/skills/hilss
```

Start a new Codex session and type `$hilss` with your question. You can also address it by name with `Hilss`. If you installed by cloning, update with `git pull --ff-only` from the cloned directory.

## Choose a mode

| Mode | What to ask for |
| --- | --- |
| Explore | Compare competing mechanisms, look for contrary evidence and identify a low-cost test. |
| Derive | Check assumptions, units, limiting cases and the scope of a mathematical claim. |
| Solve | Implement a change in a project and compare it with a matched baseline. |

For discussion only, say so explicitly. Ask to save a research record to use the optional [project journal](references/journal.md). Its Python helper requires Python 3.9+ and uses the standard library. Store research records outside this public repository.

See the [skill instructions](SKILL.md) and [source map and third-party notices](references/provenance.md).
