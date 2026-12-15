"""
Page Replacement Algorithms:
FIFO, LRU and Optimal.

Includes frame-by-frame simulation history.
"""


def simulate_page_replacement(reference_string, frame_count, algorithm):

    if frame_count <= 0:
        raise ValueError("Frame count must be positive.")

    algorithm = algorithm.upper()

    if algorithm not in ("FIFO", "LRU", "OPTIMAL"):
        raise ValueError("Unsupported algorithm.")

    frames = []
    faults = 0
    hits = 0
    last_used = {}
    history = []

    for index, page in enumerate(reference_string):

        victim = None

        if page in frames:
            hits += 1
            last_used[page] = index
            status = "HIT"

        else:
            faults += 1
            status = "FAULT"

            if len(frames) < frame_count:
                frames.append(page)

            else:

                if algorithm == "FIFO":
                    victim = frames.pop(0)

                elif algorithm == "LRU":
                    victim = min(
                        frames,
                        key=lambda p: last_used[p]
                    )
                    frames.remove(victim)

                else:
                    future = reference_string[index + 1:]

                    next_uses = [
                        future.index(p) if p in future
                        else float("inf")
                        for p in frames
                    ]

                    victim = frames.pop(
                        next_uses.index(max(next_uses))
                    )

                frames.append(page)

            last_used[page] = index

        history.append({
            "step": index + 1,
            "page": page,
            "frames": frames.copy(),
            "status": status,
            "victim": victim
        })

    return {
        "faults": faults,
        "hits": hits,
        "history": history,
        "fault_rate": (
            faults / len(reference_string) * 100
            if reference_string else 0
        ),
        "hit_rate": (
            hits / len(reference_string) * 100
            if reference_string else 0
        )
    }