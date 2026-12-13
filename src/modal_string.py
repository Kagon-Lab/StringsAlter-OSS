"""Deterministic, offline modal reference for a plucked string."""
import argparse
import math
import struct
import wave


def render(frequency=110.0, seconds=2.0, sample_rate=48000, modes=32,
           pluck=0.2, observe=0.73, stiffness=0.0001, loss=1.5,
           high_loss=0.015, gain=0.7):
    vals = (frequency, seconds, pluck, observe, stiffness, loss, high_loss, gain)
    if not all(math.isfinite(v) for v in vals):
        raise ValueError("parameters must be finite")
    if not (isinstance(sample_rate, int) and 8000 <= sample_rate <= 192000
            and isinstance(modes, int) and 1 <= modes <= 256
            and 0 < frequency < 0.45 * sample_rate and 0 < seconds <= 10
            and 0 < pluck < 1 and 0 < observe < 1
            and 0 <= stiffness <= 1 and 0 <= loss <= 1000
            and 0 <= high_loss <= 1000 and 0 <= gain <= 1):
        raise ValueError("parameters outside supported range")
    count = round(seconds * sample_rate)
    if count < 1:
        raise ValueError("duration shorter than one sample")
    out = [0.0] * count
    for n in range(1, modes + 1):
        f = frequency * n * math.sqrt((1 + stiffness*n*n)/(1 + stiffness))
        if f >= 0.45 * sample_rate:
            break
        amp = gain * math.sin(math.pi*n*pluck) * math.sin(math.pi*n*observe)/(n*n)
        angle = 2 * math.pi * f / sample_rate
        decay = math.exp(-(loss + high_loss*n*n)/sample_rate)
        z = complex(amp, 0.0)
        step = decay * complex(math.cos(angle), math.sin(angle))
        for i in range(count):
            out[i] += z.real
            z *= step
    return out


def write_wav(path, samples, sample_rate):
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        w.writeframes(b''.join(struct.pack('<h', round(32767 * max(-1, min(1, s)))) for s in samples))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', default='demo.wav')
    p.add_argument('--frequency', type=float, default=110.0)
    p.add_argument('--seconds', type=float, default=2.0)
    p.add_argument('--sample-rate', type=int, default=48000)
    p.add_argument('--modes', type=int, default=32)
    a = p.parse_args()
    write_wav(a.output, render(a.frequency, a.seconds, a.sample_rate, a.modes), a.sample_rate)
    print(a.output)


if __name__ == '__main__':
    main()
