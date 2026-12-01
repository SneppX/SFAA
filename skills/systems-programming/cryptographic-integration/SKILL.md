---
name: cryptographic-integration
description: Integrate established cryptographic protocols and libraries without inventing primitives or weakening security defaults.
license: CC-BY-4.0
metadata:
  id: cryptographic-integration
  version: "1.0.0"
---

# Cryptographic Integration

1. Define required security properties and threat model.
2. Select maintained, reviewed libraries and established protocols.
3. Use secure randomness, vetted key formats, and authenticated encryption.
4. Define key generation, storage, rotation, revocation, and recovery.
5. Avoid custom primitives, nonce reuse, insecure modes, and hard-coded secrets.
6. Test interoperability, invalid inputs, downgrade resistance, and failure handling.
7. Document algorithm agility and migration requirements.

Never design custom cryptography. Seek specialist review for novel protocols or high-assurance systems.
