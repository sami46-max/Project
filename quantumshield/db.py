"""Phase 5.3: SQLite logging of every session."""
import sqlite3, datetime

DB = "quantumshield.db"


def _conn():
    c = sqlite3.connect(DB)
    c.execute("""CREATE TABLE IF NOT EXISTS sessions(
        id INTEGER PRIMARY KEY AUTOINCREMENT, time TEXT, n_qubits INTEGER,
        eve INTEGER, sifted INTEGER, qber REAL, accepted INTEGER, key_len INTEGER)""")
    return c


def log(r):
    with _conn() as c:
        c.execute("INSERT INTO sessions(time,n_qubits,eve,sifted,qber,accepted,key_len) VALUES(?,?,?,?,?,?,?)",
                  (datetime.datetime.now().strftime("%H:%M:%S"), r["n_qubits"], int(r["eve"]),
                   r["sifted_len"], round(r["qber"], 4), int(r["accepted"]), len(r["alice_key"])))


def history(limit=10):
    with _conn() as c:
        rows = c.execute("SELECT time,n_qubits,eve,qber,accepted,key_len FROM sessions ORDER BY id DESC LIMIT ?",
                         (limit,)).fetchall()
    return [dict(time=a, n=b, eve=bool(e), qber=q, accepted=bool(ac), key_len=k) for a, b, e, q, ac, k in rows]
