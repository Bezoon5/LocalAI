# LocalAI Workbench: Complete Windows installation guide

**Target PC:** Windows, 32GB RAM, NVIDIA RTX 5060 Ti 16GB, 100GB+ free storage.

**Important:** This repository is a freshly reconstructed, lightweight LocalAI application and Windows build project. It is not a byte-for-byte reproduction of the earlier v8 development kit. It includes local chat, stored history, document extraction/indexing, user-added memory, and optional manually selected Claude Opus 5.5. It does **not** include v8's workflow planner, code-change agent, GPU dashboard, or iterative review script. See README.md for scope.

## Part A: Install the local AI engine (Ollama)

1. Connect your Windows PC to the internet for first-time setup.
2. Open https://ollama.com/download/windows and download Ollama for Windows.
3. Run the installer and launch Ollama. It normally runs in the background, serving a local API at `http://127.0.0.1:11434`.
4. If needed, update your NVIDIA driver using https://www.nvidia.com/Download/index.aspx.
5. Open **Start > PowerShell**.
6. Type `ollama --version` and press Enter. If Windows cannot find Ollama, close PowerShell, restart Ollama and open a new PowerShell window.
7. Download your first local model:

       ollama pull qwen3:8b

   Wait for the download to finish. This can take several minutes or longer depending on your internet connection.
8. Confirm the model is present:

       ollama list

9. Test a local conversation:

       ollama run qwen3:8b

   Type `Hello, please introduce yourself.` and press Enter. Type `/bye` to exit.
10. Optional: download a larger model for more complex questions:

       ollama pull qwen3:14b

   It may be slower and memory use depends on quantisation and context length.
11. Verify GPU activity while the model responds: open **Task Manager > Performance > GPU** or run `nvidia-smi` in PowerShell. If `nvidia-smi` is not recognised, check NVIDIA driver installation.

## Part B: Install the LocalAI desktop application

### Simplest route: GitHub Actions creates the EXE

1. Create a new GitHub repository, e.g. `LocalAI-Workbench`.
2. Download and extract the supplied ZIP. **Upload the contents of the `LocalAI-Workbench` folder to the root of the repository**, not the ZIP itself.
3. Ensure the hidden `.github/workflows/windows-build.yml` file is included. It must be in that exact directory structure.
4. On GitHub, select **Add file > Upload files**, select the project files and folders, then **Commit changes**. If the workflow folder does not appear, upload it separately using GitHub Desktop or Git.
5. Open the repository's **Actions** tab. If GitHub asks you to enable workflows, review and enable them.
6. Select **Build LocalAI Windows EXE**, click **Run workflow**, and wait for the job to finish.
7. Open the completed run. Under **Artifacts**, download **LocalAIWorkbench-Windows-EXE**. If the Windows runner has Inno Setup 6, an optional installer artifact may also appear.
8. Extract the artifact ZIP, then double-click `LocalAIWorkbench.exe`. Windows SmartScreen may show a warning because the EXE is unsigned. Only run software you built and trust.
9. Keep Ollama running, select `qwen3:8b` in the model selector, type a question and click **Send**.

### Alternative: build locally on Windows

1. Install **Python 3.12 (64-bit)** from https://www.python.org/downloads/windows/. Use Python 3.12 specifically for the included batch file.
2. During installation, select the Python launcher (`py`) if offered. Close and reopen PowerShell.
3. Check Python: `py -3.12 --version`.
4. Extract the source ZIP and open the `LocalAI-Workbench` folder.
5. Double-click `build_windows.bat`. It creates a virtual environment, installs dependencies, runs tests and builds the executable.
6. After successful completion, open `dist` and run `LocalAIWorkbench.exe`.
7. Optional: install Inno Setup 6 from https://jrsoftware.org/isinfo.php, open `installer.iss` and click **Compile**. The setup EXE appears under `installer_output`.

## Part C: Daily offline use

1. Launch Ollama on Windows if it is not already running.
2. Open LocalAI Workbench.
3. Choose a **local model** (e.g. `qwen3:8b`), not Claude Opus 5.5.
4. Ask questions, start new conversations or index supported documents.
5. You can disconnect the internet. Chat requests to Ollama use `127.0.0.1` and do not need internet after model download.
6. Do not select **Claude Opus 5.5 (Cloud)** if you want strict offline operation. It requires internet and explicit approval for every request.

## Part D: Optional Claude Opus 5.5 (cloud, not offline)

1. Obtain an Anthropic API key and ensure your account has API access and billing configured.
2. Open Windows **Edit environment variables for your account**.
3. Add a new **user variable** named `ANTHROPIC_API_KEY` with your secret key as its value.
4. Restart LocalAI Workbench.
5. Manually select **Claude Opus 5.5 (Cloud)**. Review the confirmation carefully. Conversation history, stored memories and matching document excerpts are transmitted to Anthropic if you approve.
6. Never put API keys into GitHub, screenshots or chat messages. A Claude subscription does not necessarily cover API billing.

## Part E: Troubleshooting

| Problem | Check |
|---|---|
| No local models appear | Run `ollama list`, check Ollama is running, click **Refresh models**. |
| Ollama unavailable | Open Ollama from Start menu. Try `http://127.0.0.1:11434` in a browser; it should indicate the server is running. |
| Python not found | Install Python 3.12, reopen terminal and run `py -3.12 --version`. |
| Build fails | Check internet, disk space, Python version and full error output from the batch file. |
| Slow response | Use `qwen3:8b` before trying `qwen3:14b`; close GPU-heavy apps. |
| PDF produces no text | The PDF may be scanned. This version has no OCR. |
| Claude error | Check API key, network, model access and API billing. |
| Windows warns about EXE | The self-built executable is unsigned. Verify its source and build before running. |

## Privacy and limitations

- Chat history, memory and indexed document text are stored unencrypted at `%USERPROFILE%\.localai_workbench\chats.sqlite` unless `LOCALAI_DATA_DIR` is set.
- Do not index confidential workplace documents unless permitted by your organisation.
- The installer and EXE have **not** been compiled or tested on your specific Windows PC in this environment.
- Ollama and model weights are **not** bundled into the app installer.
- The first setup needs internet; local AI chat can be offline afterward.
