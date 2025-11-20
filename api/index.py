import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")


def get_client_ip(request: Request):
    """
    Extract client IP including through Vercel proxy.
    """
    # Preferred header set by Vercel
    ip = request.headers.get("x-forwarded-for")

    if ip:
        # Could contain multiple IPs. Use the first one.
        ip = ip.split(",")[0].strip()
    else:
        ip = request.client.host

    return ip


@app.get("/")
async def root(request: Request):
    client_ip = get_client_ip(request)

    logging.info(f"Request received from IP: {client_ip}")

    data = {"message": "Hello from FastAPI on Vercel!", "client_ip": client_ip}

    return JSONResponse(data)


handler = app
