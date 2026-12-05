"""Minimal REST client for the BioSim server (endpoints as documented in the BioSim README, commit 9a45d55).
Standard library only."""
import json
import urllib.request


class BioSimClient:
    def __init__(self, base_url="http://localhost:8009"):
        self.base = base_url.rstrip("/") + "/api/simulation"

    def _req(self, method, path, body=None, ctype="application/json"):
        data = None
        if body is not None:
            data = body.encode() if isinstance(body, str) else json.dumps(body).encode()
        r = urllib.request.Request(self.base + path, data=data, method=method)
        if data is not None: r.add_header("Content-Type", ctype)
        with urllib.request.urlopen(r, timeout=60) as resp:
            txt = resp.read().decode()
            return json.loads(txt) if txt else {}

    def list(self): return self._req("GET", "")
    def start(self, xml_text): return self._req("POST", "/start", xml_text, "text/plain")["simId"]
    def state(self, sim): return self._req("GET", f"/{sim}")
    def module(self, sim, name): return self._req("GET", f"/{sim}/modules/{name}")
    def tick(self, sim): return self._req("POST", f"/{sim}/tick")["ticks"]
    def log(self, sim): return self._req("GET", f"/{sim}/log")

    def set_consumer(self, sim, module, rtype, rates, connections=None):
        b = {"desiredFlowRates": list(rates)}
        if connections is not None: b["connections"] = list(connections)
        return self._req("POST", f"/{sim}/modules/{module}/consumers/{rtype}", b)

    def set_producer(self, sim, module, rtype, rates, connections=None):
        b = {"desiredFlowRates": list(rates)}
        if connections is not None: b["connections"] = list(connections)
        return self._req("POST", f"/{sim}/modules/{module}/producers/{rtype}", b)

    def malfunction(self, sim, module, intensity="SEVERE_MALF", length="TEMPORARY_MALF", tick_to_occur=None):
        b = {"intensity": intensity, "length": length}
        if tick_to_occur is not None: b["tickToOccur"] = int(tick_to_occur)
        return self._req("POST", f"/{sim}/modules/{module}/malfunctions", b)["malfunctionID"]

    def malfunctions(self, sim, module): return self._req("GET", f"/{sim}/modules/{module}/malfunctions")
    def clear_malfunctions(self, sim, module): return self._req("DELETE", f"/{sim}/modules/{module}/malfunctions")
