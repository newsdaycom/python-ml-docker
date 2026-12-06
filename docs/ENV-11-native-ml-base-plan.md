# ENV-11 native CPU ML base qualification

Fresh origin/main base: d2dfbfba0717fa942f1b9ba023db8b479089d829.
The corporate production replacement must use genuine ARM artifacts where supported.
The deployed RAG base252c8f44 is a single-platform manifest; relabelling AMD64 layers
as ARM is invalid. The authoritative source is newsdaycom/python-ml-docker.

First capture deployed Python/package versions without reading secrets or business
data. Pin the observed stack where both CPU architectures support it; document any
compatibility change requiring qualification. Keep CUDA/GPU runtime ownership
separate. Adopt the canonical Python template builder before builds; image identity
is the service-specific configuration, not a fork of builder logic. Use immutable
unique tags/index digests without replacing cpu-latest or existing consumers.

Qualify actual ELF architectures, CPU-only torch imports/operations, ML dependency
compatibility and service RAG tests on both target platforms. Native Stage and
normal Solr/Qdrant/remote-embedding execution remain distinct gates. Canonical
publication follows accepted source and clean main; RAG selects a new base only
in its own qualified source release. No active application/base tag changes are
part of this discovery checkpoint. Preserve existing base/artifacts for rollback.

Both actual candidate platforms pass Python/Torch ELF62/183, CPU-only tensor math,
all ten dependency imports and pip check. No models or network used. ARM is QEMU;
downstream native Stage and RAG workflows remain gates. Direct package versions
and Python3.12.13 match observed deployment; transitive resolution is qualified
per artifact rather than assumed byte-identical. See ENV-11-candidate-qualification.json.
