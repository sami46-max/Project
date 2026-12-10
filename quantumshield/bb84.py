"""BB84 quantum key distribution simulation (Phases 2 and 3)."""
import random

THRESHOLD = 0.11          # QBER above this means an eavesdropper is present
SAMPLE_FRACTION = 0.30    # share of sifted bits sacrificed to estimate QBER


def run_bb84(n_qubits=512, eve=False, rng=None):
    """Simulate one BB84 session and return every intermediate result."""
    rng = rng or random.SystemRandom()
    # Phase 2.1  Alice: random bits and random bases (0 = rectilinear, 1 = diagonal)
    a_bits = [rng.randint(0, 1) for _ in range(n_qubits)]
    a_bases = [rng.randint(0, 1) for _ in range(n_qubits)]

    # Phase 2.2  Quantum channel, with optional Eve (intercept-resend attack)
    sent_bits, sent_bases = a_bits, a_bases
    if eve:
        e_bases = [rng.randint(0, 1) for _ in range(n_qubits)]
        # Wrong basis -> random result; Eve then resends in HER basis
        sent_bits = [b if eb == ab else rng.randint(0, 1)
                     for b, ab, eb in zip(a_bits, a_bases, e_bases)]
        sent_bases = e_bases

    # Phase 2.3  Bob: measures with his own random bases
    b_bases = [rng.randint(0, 1) for _ in range(n_qubits)]
    b_bits = [s if sb == bb else rng.randint(0, 1)
              for s, sb, bb in zip(sent_bits, sent_bases, b_bases)]

    # Phase 3.1  Sifting: keep positions where Alice's and Bob's bases match
    keep = [i for i in range(n_qubits) if a_bases[i] == b_bases[i]]
    a_sift = [a_bits[i] for i in keep]
    b_sift = [b_bits[i] for i in keep]

    # Phase 3.2  QBER: compare a random sample, then discard those public bits
    k = max(1, int(len(keep) * SAMPLE_FRACTION))
    sample = set(rng.sample(range(len(keep)), k))
    errors = sum(a_sift[i] != b_sift[i] for i in sample)
    qber = errors / k
    a_key = [b for i, b in enumerate(a_sift) if i not in sample]
    b_key = [b for i, b in enumerate(b_sift) if i not in sample]

    # Phase 3.3  Decision
    accepted = qber <= THRESHOLD
    return {
        "n_qubits": n_qubits, "eve": eve, "sifted_len": len(keep),
        "sample_size": k, "errors": errors, "qber": qber,
        "threshold": THRESHOLD, "accepted": accepted,
        "alice_key": a_key if accepted else [], "bob_key": b_key if accepted else [],
        "preview": [{"alice_bit": a_bits[i], "alice_basis": a_bases[i],
                     "bob_basis": b_bases[i], "bob_bit": b_bits[i],
                     "match": a_bases[i] == b_bases[i]} for i in range(min(16, n_qubits))],
    }
