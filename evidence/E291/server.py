import subprocess, time, urllib.request
def start(port=8009, jar="biosim_fix10.jar", log="server.log", arrival_tick=0, food_scale=1.0):
    """Local BioSim REST server on 127.0.0.1 for computation only (no site preview). arrival_tick: M2T crew arrival extension (E-274)."""
    srv = subprocess.Popen(["java", f"-Dm2t.crewArrivalTick={int(arrival_tick)}", f"-Dm2t.foodScale={food_scale}", "-jar", jar, "--host", "127.0.0.1", "--port", str(port)], stdout=open(log, "w"), stderr=subprocess.STDOUT)
    for i in range(90):
        try: urllib.request.urlopen(f"http://127.0.0.1:{port}/api/simulation", timeout=2).read(); return srv
        except Exception: time.sleep(2)
    srv.terminate(); raise SystemExit("server did not start")
