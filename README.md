# Shared CPU ML base

This repository owns Newsday's reusable CPU embedding/vector dependencies. RAG
and CPU vectorization may reference a qualified immutable index. SQL now uses its
own lean Python base; it does not require this ML stack. GPU vectorization has
its separate GPU runtime owner and must not inherit this CPU image.

## Build and qualification

Use packaged `./build-image` with explicit ENV and a unique BUILD_TAG. The script
matches Python template324cd97 apart from its service image repository assignment.
It builds both native target platforms, records source metadata and distinguishes
local OCI qualification from clean committed publication. No mutable cpu-latest
tag is updated by this workflow; existing consumers retain their pinned base.

Python3.12.13 and direct ML versions match the observed deployed RAG runtime.
The Python base pins a genuine multi-platform index. Torch2.11.0+cpu comes from
[PyTorch's CPU index](https://download.pytorch.org/whl/cpu/torch/), which supplies
Linux ARM64 and AMD64 wheels for Python3.12. No CUDA runtime is installed. Other
direct packages remain on observed versions; transitive resolution must be
recorded and qualified on each immutable image, not assumed byte-identical.

Require actual ELF62/183 Python and native torch executable architecture,
CPU-only tensor operations, dependency import/compatibility checks and downstream
RAG tests before selecting this base. Local ARM emulation is not native Stage or
production performance acceptance. Existing model/queue/index/data owners remain
unchanged until downstream releases pass their own native/workflow gates.

Use BUILD_QUALIFICATION=1 with BUILD_OUTPUT=oci and an absolute BUILD_OUTPUT_PATH
outside Git for local candidates. Published images require a clean accepted source
revision. Never substitute docker/Compose builds for the packaged builder. Preserve
previous immutable artifacts for rollback; a base rollback does not revert data,
queues or externally managed models. See [the ENV-11 plan](docs/ENV-11-native-ml-base-plan.md).

The reusable `scripts/qualify-runtime.py --expected-arch amd64|arm64` runs inside
an exact candidate image with `--network none`. Bind it read-only at `/ops` for
qualification. It checks both Python and Torch ELF files, CPU-only tensor math,
all ten shared dependency imports and pip compatibility. It downloads no models
and reads no credentials. Capture full package versions with the accepted artifact.
