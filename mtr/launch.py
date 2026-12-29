"""Launch the local UI only after the server answers. Never open an unrelated port."""
import argparse
import socket
import threading
import webbrowser
from time import sleep

import httpx
import uvicorn


def main(check):
    host = "127.0.0.1"
    with socket.socket() as sock:
        try:
            sock.bind((host, 8000))
        except OSError:
            sock.bind((host, 0))
        port = sock.getsockname()[1]
        url = f"http://{host}:{port}"
        server = uvicorn.Server(uvicorn.Config("mtr.server:app", host=host, port=port))
        worker = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        worker.start()
        try:
            for _ in range(200):
                if server.started:
                    break
                if not worker.is_alive():
                    raise RuntimeError("Server stopped during startup")
                sleep(0.1)
            else:
                raise TimeoutError("Server did not start within 20 seconds")
            with httpx.Client(base_url=url, trust_env=False) as client:
                client.get("/").raise_for_status()
                pages = client.get("/api/pages").raise_for_status().json()
                if "https://demo.test/cookies" not in pages:
                    raise RuntimeError("Missing cookies scenario")
            print(f"PatternLens ready at {url}", flush=True)
            if not check:
                print("Leave this window open. Press Ctrl+C here to stop.")
                webbrowser.open(url)
                while worker.is_alive():
                    worker.join(0.5)
        except KeyboardInterrupt:
            pass
        finally:
            server.should_exit = True
            worker.join(5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    main(parser.parse_args().check)
