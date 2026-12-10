"""Phase 5.1: Flask API that connects every module."""
from flask import Flask, jsonify, render_template, request
import bb84, crypto_utils, db

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.post("/api/run")
def run():
    data = request.get_json(force=True)
    n = min(max(int(data.get("n_qubits", 512)), 64), 4096)
    message = (data.get("message") or "Hello Bob").strip()[:200]
    r = bb84.run_bb84(n, bool(data.get("eve")))
    out = {k: r[k] for k in ("n_qubits", "eve", "sifted_len", "sample_size", "errors",
                            "qber", "threshold", "accepted", "preview")}
    out["key_len"] = len(r["alice_key"])
    if r["accepted"]:
        token = crypto_utils.encrypt(r["alice_key"], message)
        out["ciphertext"] = token
        out["decrypted"] = crypto_utils.decrypt(r["bob_key"], token)
    db.log(r)
    return jsonify(out)


@app.get("/api/compare")
def compare():
    runs = min(int(request.args.get("runs", 20)), 100)
    res = {}
    for label, eve in (("without_eve", False), ("with_eve", True)):
        q = [bb84.run_bb84(512, eve)["qber"] for _ in range(runs)]
        res[label] = {"avg": sum(q) / runs, "min": min(q), "max": max(q)}
    res["threshold"] = bb84.THRESHOLD
    return jsonify(res)


@app.get("/api/history")
def history():
    return jsonify(db.history())


if __name__ == "__main__":
    app.run(debug=True)
