import subprocess, time, urllib.request
def start(port=8009):
    srv = subprocess.Popen(["java", "-jar", "/home/claude/biosim/target/biosim-2.0.0-jar-with-dependencies.jar", "--host", "127.0.0.1", "--port", str(port)], stdout=open("server.log", "w"), stderr=subprocess.STDOUT)
    for i in range(90):
        try: urllib.request.urlopen(f"http://127.0.0.1:{port}/api/simulation", timeout=2).read(); return srv
        except Exception: time.sleep(2)
    srv.terminate(); raise SystemExit("server did not start")
