# Local Anti-Gravity Cloud Options

- **Conversation ID:** `9d57532a-4672-45c9-b260-7da341edb10b`
- **Last Modified:** `2026-12-02 00:43:56.4382089+00:00`
- **Total Turns Exported:** 2

---

## User

is there any option for anti gravity to work without internet locally in cloud any new feature added ???

---

## Assistant

Whether you can run **Google Antigravity** without internet—or shift work between your local machine and the cloud—depends on which Antigravity surface you use:

| Surface | Full Offline / No-Internet AI? | Where Code & Tools Run | Cloud / Remote Options |
| :--- | :--- | :--- | :--- |
| **Antigravity SDK** (Python) | **Yes** (`LiteRTAgentConfig` & `LocalOpenAIAgentConfig`) | Local machine (on-device GPU/NPU or local server) | Gemini API, Vertex AI / Express Mode |
| **Antigravity App / CLI (`agy`) / IDE** | **No** native offline LLM inference (requires API/cloud model connection) | Local machine by default (files, terminal, Git, MCP) | **Remote Agents** (Google cloud), **SSH Hosts**, **Remote Control**, **Enterprise / GCP** |

---

### 1. Working Without Internet / Locally (On-Device)

#### Antigravity Python SDK — True 100% Offline Support
If you want completely air-gapped, no-internet agent execution with zero API keys, use the **`google-antigravity`** Python SDK (local model support was added in `v0.1.7`–`v0.1.18` and expanded in `v0.1.24`, Nov 16, 2026):

1. **On-Device via LiteRT (`LiteRTAgentConfig`)** — Google's AI Edge runtime runs `.litertlm` checkpoints directly on your hardware (Apple Silicon Metal, NVIDIA CUDA, or NPU) with no internet once downloaded:
   ```bash
   pip install google-antigravity litert-lm
   litert-lm import \
     --from-huggingface-repo=litert-community/gemma-4-26B-A4B-it-litert-lm \
     gemma-4-26B-A4B-it-gpu.litertlm \
     gemma4-26b
   ```
   *(Gemma 4 26B A4B is ~16.8 GB and recommends 24 GB+ VRAM or unified memory.)*
   ```python
   import asyncio, os
   from google.antigravity import Agent, LiteRTAgentConfig

   async def main():
       config = LiteRTAgentConfig(
           model_path=os.path.expanduser("~/.litert-lm/models/gemma4-26b/model.litertlm")
       )
       async with Agent(config) as agent:
           res = await agent.chat("Inspect this directory for bugs.")
           async for token in res:
               print(token, end="", flush=True)

   asynci
<truncated 2968 bytes>
top App directly to your own **remote 64-bit Linux machine or cloud VM** via OpenSSH (`SSH Host...` or `--ssh-host=<host>`). Antigravity auto-installs its server on the host and keeps agents/terminals running remotely even if you close the window.
* **Remote Control** — *App & CLI (`agy remote-control start` / `/remote-control`)*:
  * Keeps everything running **locally on your workstation** while letting you drive and monitor sessions from any web browser or phone (including **split view** in CLI `v1.5.12`).
* **Google Cloud / Gemini Enterprise (`Pay As You Go`, ADC, VPC-SC)**:
  * Run through your own Google Cloud project with `AGY_ADC_AUTH=true` or SSO/BYOID, regional data residency (`global`, `us`, `eu`), and VPC Service Controls.

---

### 3. Other Notable New Features (Nov 2026)

Across **App `v2.30`–`v2.37`**, **CLI `v1.5.12`–`v1.5.16`**, and **SDK `v0.1.22`–`v0.1.24`**:
* **Gemini 4 Models & Orchestrator:** **Gemini 4 Neon** (512K context, 4 thinking levels including `Extra`/`xhigh`), **Gemini 4 Hydrogen**, **Gemini 4 Carbon**, and **Orchestrator** (automatically pairs a planner model with a faster executor model).
* **Dynamic Workflows (`/run-workflow`):** *App `v2.32.0`, SDK `v0.1.22–23`* — agents write and execute Python orchestration scripts to fan out parallel subagents and multi-step pipelines.
* **Swarms (`/swarm` & `/teamwork`):** Multi-agent collaboration on a shared message board with a live board overview (recently opened to business/enterprise accounts in `v2.33.0`).
* **Voice Mode (Gemini Live) & Knowledge Work Layout:** *App `v2.29–v2.30`*; `v2.36.0` carries spoken context from ended voice calls into local conversations.
* **Built-in Browser, PDF & Jupyter Notebook Viewer, MCP Apps, and Multi-turn `/btw` Side Questions** in the App.

For full release notes, check the [Antigravity Changelog](https://antigravity.google/docs/changelog), [Remote Agents docs](https://antigravity.google/docs/remote-agents), and [SDK Local Models docs](https://antigravity.google/docs/sdk/local-models).

---

