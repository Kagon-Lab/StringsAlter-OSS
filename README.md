# Strings∀lter — Open Research

**Physical modeling · Digital signal processing · Reproducible audio computation**

An open-source research companion to Strings∀lter, a string-instrument modeling project by Kagon Lab, Japan. The goal is to lower barriers to high-quality music production and make selected audio research reproducible and reusable.

[日本語](docs/README.ja.md) · [Model and limitations](docs/model.md) · [Roadmap](ROADMAP.md)

## What is available today

This initial public repository provides a dependency-free Python reference implementation of a plucked-string modal synthesizer, WAV rendering, a reproducible local benchmark, and automated tests. It is a newly authored educational baseline, **not an extraction of the private production engine**. No proprietary production source, QIRE internals, commercial samples, or plugin binaries are included.

The wider Strings∀lter project pursues electric guitar, acoustic guitar and piano physical modeling, including string stiffness, excitation, pickup and body response, deterministic reproduction and computational efficiency. These are broader research directions, not features claimed for this public reference implementation. The product's intended distribution model is free access to all core features, with optional paid presets. This repository is independently MIT-licensed.

## Quick start

Python 3.9+; no dependencies.

```sh
python3 -m unittest discover -s tests -v
python3 -m src.modal_string --output demo.wav --frequency 110 --seconds 2
python3 -m src.benchmark
```

The WAV is generated locally, without recorded samples. The benchmark measures offline Python rendering, not production-plugin real-time performance. Results vary by machine.

## Contributions

Issues and pull requests for the public reference implementation are welcome: numerical tests, model documentation, accessibility and performance measurement. Include Python version, platform and reproduction steps. See [CONTRIBUTING.md](CONTRIBUTING.md).

The public project is newly established; no external adoption, production performance figures or OpenAI endorsement are claimed. Kagon Lab intends to develop and maintain it as a genuine reusable research resource.

## License

MIT, for the contents of this public repository only. It does not grant rights to the separate production engine, trademarks or third-party assets.
