# 0016: Ollama ships with its Vulkan backend; ROCm only on AMD GPUs

Status: accepted, 2026-12-29 (Operation Second Boot, P0 installation speed).

## Context
The first timed install (577170b, QEMU/KVM, 4 vCPU, 6 GB) spent 524 of its
685 Anaconda seconds copying the system: 16.4 GB in 261,508 files at about
30 MB/s. ROCm and its Ollama backend were 5.8 GB of that, 36% (rootfs
manifest: usr/lib64/rocm 2.7 GB, librocsolver 1.1 GB, usr/lib/ollama 1.1 GB,
rocblas 0.8 GB). Fedora's `ollama` is a metapackage that requires
`ollama-base` (the program and its service), `ollama-rocm` and
`ollama-vulkan` (Fedora ollama.spec, f45 branch). ROCm serves AMD GPUs only;
ADR 0007 put Ollama in the image, not ROCm.

## Decision
The Desktop profile installs `ollama-base` and `ollama-vulkan` (Vulkan
acceleration on AMD, Intel and NVIDIA). A `gpu.amd` conditional adds
`ollama-rocm`, so an AMD machine gets it from its first plan on the real
hardware (image builds plan with no particular hardware).

## Consequences
- Every install copies about 5 GB less; the saving is to be measured by the
  next timed install, not assumed.
- AMD machines download ROCm after installation (network needed for that
  part only); until then Ollama uses Vulkan.
- Systems that installed the metapackage keep it: the planner reports it as
  no longer managed and never removes it silently.
- Re-check when Fedora moves Ollama to its next packaging (the f45 spec
  already has an alternative build that drops the split subpackages).
