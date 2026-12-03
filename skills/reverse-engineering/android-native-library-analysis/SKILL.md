---
name: android-native-library-analysis
description: Analyze authorized Android APK native libraries, ABI packaging, JNI boundaries, ELF metadata, and native behavior.
license: CC-BY-4.0
metadata:
  id: android-native-library-analysis
  version: "0.1.0"
---

# Android Native Library Analysis

## Scope
Inspect APKs and native libraries that the requester owns or is authorized to assess. Preserve package provenance.

## Workflow
1. Record APK hash, package identifier, version, signing-certificate fingerprint, and acquisition source.
2. Inventory DEX files, native libraries, ABI directories, manifests, permissions, and exported components.
3. Identify ELF architecture, symbols, imports, relocations, JNI entry points, and native dependencies.
4. Map Java/Kotlin-to-JNI boundaries and review input validation, memory ownership, and error handling.
5. Analyze native control flow and security-sensitive operations using static methods first.
6. If runtime inspection is necessary, use an isolated emulator and synthetic accounts.
7. Report findings with library paths, offsets, ABI context, and reproducible validation.

## Deliverables
Package inventory, native-library map, JNI boundary analysis, security observations, and limitations.

## Safety boundaries
Do not repackage or redistribute third-party apps, bypass payment or licensing checks, extract credentials, or access services without authorization.
