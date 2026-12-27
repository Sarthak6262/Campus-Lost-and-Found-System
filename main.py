"""
Root entrypoint for cloud platforms (Embarko, Render, Railway) and direct Python execution.
Reads PORT from environment (defaults to 8002 locally) and binds 0.0.0.0.
"""
import os
import uvicorn

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8002))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port)
