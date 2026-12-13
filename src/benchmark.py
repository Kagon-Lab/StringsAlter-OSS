"""Local offline benchmark; not a production engine performance claim."""
import json
import platform
import statistics
import time
from .modal_string import render


def main():
    times = []
    render(seconds=0.1)
    for _ in range(5):
        start = time.perf_counter()
        samples = render(seconds=1.0, sample_rate=48000, modes=32)
        times.append(time.perf_counter() - start)
    print(json.dumps({'python': platform.python_version(), 'machine': platform.machine(),
                      'os': platform.system(), 'sample_rate': 48000, 'requested_modes': 32,
                      'samples': len(samples), 'runs': 5, 'median_seconds': statistics.median(times),
                      'min_seconds': min(times), 'max_seconds': max(times)}, indent=2))


if __name__ == '__main__':
    main()
