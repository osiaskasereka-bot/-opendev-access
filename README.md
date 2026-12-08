# OpenDev Access

**Offline-first software development for resource-constrained environments.**

OpenDev Access is an early-stage open-source initiative from the Democratic Republic of the Congo. Its goal is to help students, researchers and developers work despite expensive, intermittent or unavailable internet connectivity.

Repeated dependency downloads can consume scarce bandwidth. A broken connection can prevent an entire class from reproducing a software environment. Rather than replacing established package managers, this project aims to make their offline workflows easier to use.

## Current status

Experimental prototype. The initial Python CLI creates and verifies SHA-256 inventories of local wheelhouses. It does not download or resolve dependencies, authenticate publishers, resume transfers or operate a shared server yet. No adoption or bandwidth savings have been measured.

## Quick start

Python 3.10 or newer; no third-party dependencies for the inventory tool.

On a connected machine with a trusted, pinned requirements file and a Python environment compatible with the target:

```sh
python -m pip download --only-binary=:all: --dest wheelhouse -r requirements.txt
python opendev_access.py inventory wheelhouse
```

Transfer the wheelhouse, manifest and requirements file through a trusted channel. On the offline machine:

```sh
python opendev_access.py verify wheelhouse
python -m pip install --no-index --find-links=wheelhouse -r requirements.txt
```

Only proceed with installation if verification succeeds. The unsigned inventory checks consistency, not publisher identity or package safety. Independently authenticate the manifest and use reviewed, pinned requirements with pip hash-checking mode for stronger guarantees.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Roadmap

- Reproducible offline Python dependency bundles.
- Resumable and bandwidth-efficient transfers.
- Shared caches for small university and research networks.
- Offline technical documentation and bilingual guides.
- Security review, reproducible benchmarks and cross-platform testing.

See [ROADMAP.md](ROADMAP.md), [architecture](docs/architecture.md), [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

Apache License 2.0. See [LICENSE](LICENSE).
