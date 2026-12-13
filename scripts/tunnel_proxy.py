"""Internet for a cluster without it: a tiny HTTPS proxy reached through `ssh -R`.

Run it on a machine that has internet (here: nibbler) and forward a port of the cluster's
transfer node to it; programs on that node then download through it (uv, hf, git):

    python3 scripts/tunnel_proxy.py 18457 &                                # 1. nibbler
    ssh -N -R 127.0.0.1:41873:127.0.0.1:18457 marenostrum                  # 2. nibbler (keep open)
    export HTTPS_PROXY=http://127.0.0.1:41873 https_proxy=http://127.0.0.1:41873   # 3. on transfer1

Only CONNECT to port 443 of the domains in ALLOW is relayed. The forwarded port is open to
every user logged into the same transfer node; the allowlist means they cannot use it to
reach arbitrary hosts or the network behind this machine. Stop both when you are done.
Python standard library only. See docs/guides/Scripts and clusters.md.
"""

import asyncio
import sys
import time

ALLOW = (
    "pypi.org", "files.pythonhosted.org",                      # Python packages
    "github.com", "objects.githubusercontent.com",            # uv, standalone CPython, git
    "release-assets.githubusercontent.com", "codeload.github.com", "astral.sh",
    "huggingface.co", "hf.co",                                # models (incl. *.hf.co CDN / xet)
    "wheels.vllm.ai", "download.pytorch.org",                 # vLLM nightly wheels, CUDA-specific torch
)


def allowed(host: str) -> bool:
    host = host.lower().rstrip(".")
    return any(host == d or host.endswith("." + d) for d in ALLOW)


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


async def pipe(reader, writer):
    try:
        while data := await reader.read(1 << 16):
            writer.write(data)
            await writer.drain()
    except (ConnectionError, asyncio.CancelledError):
        pass
    finally:
        try:
            writer.close()
        except Exception:
            pass


async def handle(reader, writer):
    try:
        head = await asyncio.wait_for(reader.readuntil(b"\r\n\r\n"), 30)
    except Exception:
        writer.close()
        return
    line = head.split(b"\r\n", 1)[0].decode("latin-1")
    parts = line.split()
    if len(parts) != 3 or parts[0] != "CONNECT":
        log(f"DENY (not CONNECT) {line[:120]}")
        writer.write(b"HTTP/1.1 405 Method Not Allowed\r\n\r\n")
        writer.close()
        return
    host, _, port = parts[1].rpartition(":")
    if port != "443" or not allowed(host):
        log(f"DENY {parts[1]}")
        writer.write(b"HTTP/1.1 403 Forbidden\r\n\r\n")
        writer.close()
        return
    try:
        up_r, up_w = await asyncio.wait_for(asyncio.open_connection(host, 443), 30)
    except Exception as e:
        log(f"FAIL {parts[1]}: {e}")
        writer.write(b"HTTP/1.1 502 Bad Gateway\r\n\r\n")
        writer.close()
        return
    log(f"OK   {parts[1]}")
    writer.write(b"HTTP/1.1 200 Connection established\r\n\r\n")
    await writer.drain()
    await asyncio.gather(pipe(reader, up_w), pipe(up_r, writer))


async def main(bind: str, port: int):
    server = await asyncio.start_server(handle, bind, port)
    log(f"listening on {bind}:{port}; allowed: {', '.join(ALLOW)}")
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 18457
    asyncio.run(main("127.0.0.1", port))
