import os
import uvicorn

if __name__ == "__main__":
    # Railway automatically forwards external port to internal 8001
    port = 8001
    print(f"🚀 Starting server on port {port}")
    uvicorn.run("server:app", host="0.0.0.0", port=port, log_level="info")

