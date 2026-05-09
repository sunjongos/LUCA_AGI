# LUCA AGI (Phase 2 Architecture) 🤖🧠

Welcome to **LUCA AGI**, the next evolution of autonomous AI agents. This repository contains the core components that transition an AI from a reactive "Prompt-Response" machine into a fully autonomous, self-evolving Artificial General Intelligence (AGI).

## 🌟 The 3 Pillars of LUCA AGI

### 1. Neurosymbolic Core (HBM-GPU-CPU)
Eliminates hallucination by combining a Generative LLM (GPU / Right Brain) with a rigid Neo4j Knowledge Graph (CPU / Left Brain), bridged by a high-speed Port 5050 Shared Memory (HBM).

### 2. Active Inference Daemon (Proactivity)
LUCA does not wait for user prompts. The `active_inference_daemon.py` constantly monitors the external environment (Hospital DB, Medical News, Emails). When it detects an anomaly or an opportunity, it autonomously triggers the Neurosymbolic engine and reports the strategic decision to the human CEO.

### 3. Meta-Cognition Loop (Self-Evolution)
If the agent encounters a fatal error or a logic block, the `meta_cognition.py` module kicks in. LUCA reflects on its failure using the HBM error logs, automatically rewrites its own Python codebase (Self-Patching), and resumes operations without human intervention.

## 📦 Components
- `engine.py`: The Neurosymbolic core pipeline.
- `active_inference_daemon.py`: The background autonomous trigger loop.
- `meta_cognition.py`: The self-reflection and auto-code-patching module.
- `SKILL.md`: The system override rules.

## 💻 Usage
To unleash LUCA AGI into your environment:
```powershell
# Start the proactive monitor
python active_inference_daemon.py
```
