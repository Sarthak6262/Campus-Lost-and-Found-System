"""
Root entrypoint for cloud platforms (Embarko/Railpack, Render, Railway) and direct Python execution.
Exports `app` for `uvicorn main:app` and also supports `python main.py`.
"""
import os
import uvicorn

from app.main import app  # noqa: F401

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8002))
    uvicorn.run(app, host="0.0.0.0", port=port)
