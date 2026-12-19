# Kaggle notebook setup (GPU T4 x2)

Run one cell at a time. Internet must be **on** for setup, then turned **off** before any attacker bot runs.

1. **Check the GPUs:** `!nvidia-smi` (should list two Tesla T4, 15 GB each). ✅ Dec 19
2. **Install Ollama** (needs zstd first):
   ```
   !apt-get install -y zstd
   !curl -fsSL https://ollama.com/install.sh | sh
   ```
   The "Unable to detect NVIDIA/AMD GPU" warning is harmless (no `lspci` on Kaggle). ✅ Dec 19
3. **Start one Ollama server per GPU:**
   ```python
   import subprocess, os, time
   for gpu, port in [(0, 11434), (1, 11435)]:
       env = dict(os.environ, CUDA_VISIBLE_DEVICES=str(gpu), OLLAMA_HOST=f"127.0.0.1:{port}")
       subprocess.Popen(["ollama", "serve"], env=env,
                        stdout=open(f"/kaggle/working/ollama{gpu}.log", "w"), stderr=subprocess.STDOUT)
   time.sleep(8)
   !curl -s localhost:11434/api/version; echo; curl -s localhost:11435/api/version
   ```
   GPU 0 (port 11434) = attacker model. GPU 1 (port 11435) = defender model.
4. **Download a model:** `!ollama pull qwen3:8b` (both servers share the same model folder).
5. **Speed test:**
   ```
   !OLLAMA_HOST=127.0.0.1:11434 ollama run qwen3:8b --verbose "In two sentences, what is a honeypot?" 2>&1 | tail -12
   !OLLAMA_HOST=127.0.0.1:11435 ollama run qwen3:8b --verbose "In two sentences, what is a honeypot?" 2>&1 | tail -12
   !nvidia-smi
   ```

## Results

| Date | Model | GPU | Eval rate (tokens/s) | GPU memory used |
|---|---|---|---|---|
| Dec 19 | qwen3:8b | 0 | [TBD] | [TBD] |
| Dec 19 | qwen3:8b | 1 | [TBD] | [TBD] |
