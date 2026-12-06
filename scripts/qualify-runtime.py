#!/usr/bin/env python3
"""Check CPU ML image architecture/imports/operations; no model download or network.

Usage: python /ops/qualify-runtime.py --expected-arch amd64|arm64
Outputs bounded runtime/version proof; changes no application or external data.
Run inside the exact candidate image with network disabled and bounded resources.
"""
import argparse
import importlib
import importlib.metadata
import json
from pathlib import Path
import struct
import subprocess
import sys


def elf_machine(path):
    """Return ELF e_machine, independently of container platform labels."""
    with Path(path).open("rb") as handle:
        header = handle.read(20)
    assert header[:4] == b"\x7fELF", "Runtime file is not ELF"
    return struct.unpack("<H", header[18:20])[0]


def main():
    """Require native CPU binaries, compatible imports and deterministic tensor math."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expected-arch", required=True, choices=["amd64", "arm64"])
    expected = parser.parse_args().expected_arch
    machine = {"amd64": 62, "arm64": 183}[expected]
    assert elf_machine(sys.executable) == machine, "Python binary architecture mismatch"
    import torch
    assert elf_machine(torch._C.__file__) == machine, "Torch binary architecture mismatch"
    assert torch.__version__ == "2.11.0+cpu"
    assert torch.version.cuda is None and not torch.cuda.is_available(), "Unexpected GPU runtime"
    value = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
    assert torch.equal(value @ value, torch.tensor([[7.0, 10.0], [15.0, 22.0]]))
    modules = ["sentence_transformers", "transformers", "regex", "langchain_huggingface", "chromadb", "langchain", "langchain_community", "langchain_core", "langchain_openai", "langchain_chroma"]
    for name in modules:
        importlib.import_module(name)
    subprocess.run([sys.executable, "-m", "pip", "check"], check=True)
    print(json.dumps({"architecture": expected, "pythonElfMachine": machine, "torchElfMachine": machine, "python": sys.version.split()[0], "torch": torch.__version__, "cpuTensorOperation": True, "cudaRuntimeAbsent": True, "dependencyImports": len(modules), "pipCheckPassed": True, "modelDownloaded": False, "networkRequired": False}))


if __name__ == "__main__":
    main()
