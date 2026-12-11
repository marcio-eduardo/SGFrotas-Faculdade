import os
import sys
import uvicorn

# Garante que o diretório raiz esteja no PYTHONPATH
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    reload_enabled = os.getenv("UVICORN_RELOAD", "true").strip().lower() in ("1", "true", "yes", "on")
    workers = int(os.getenv("UVICORN_WORKERS", "1"))

    mode_label = "DESENVOLVIMENTO (reload)" if reload_enabled else f"PRODUCAO ({workers} worker(s))"
    print(f"Iniciando SGFrotas FastAPI Server em {host}:{port} [{mode_label}]...", flush=True)
    print(f"Swagger UI disponível em: http://localhost:{port}/docs", flush=True)

    run_kwargs = {
        "host": host,
        "port": port,
        "reload": reload_enabled,
    }
    if not reload_enabled and workers > 1:
        run_kwargs["workers"] = workers

    uvicorn.run("backend.app.main:app", **run_kwargs)
