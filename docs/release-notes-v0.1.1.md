# Cam-Wise v0.1.1 — prepared, not published

Regular Home Assistant integration release for Cam-Wise Desktop 0.1.24 beta.
Integration and Desktop versions are independent. The historical v0.1.0-beta.1
developer preview remains immutable.

- Explicit Desktop-approved, revocable pairing and authorized HA camera access.
- Recording contract 2 on both peers; incompatible versions block automatic
  video input while retaining pairings and existing settings.
- Ring camera selection avoids duplicate Live view choices when one Last
  recording source is known. Both entities must remain authorized. Manufacturer
  recording access and entitlement are still required.
- Reolink capture times use explicit device clock/timezone/DST metadata. Invalid
  or ambiguous times are skipped. Older five-part FILE sources are blocked for
  automatic videos; the general HA minimum remains 2025.2.0.
- Existing recordings only: no stream, new recording, snapshot substitute or
  archive backfill. Model processing and Review stay in Desktop; accepted is not
  processed. Other brands are not certified by synthetic tests.

Supported HA boundaries: 2025.2.0 and 2026.10.1. See [compatibility](compatibility.md)
for exact evidence, provider limitations and outstanding release checks.

Back up HA and pause automatic input before upgrading. Keep existing entries and
mappings; legacy entries require explicit Reconfigure and pairing approval.
See [installation](installation.md). HTTP remains unencrypted and requires a
trusted network restricted to the intended HA/Desktop hosts.

HACS selection/install of the regular tag and beta-to-regular upgrade must be
verified after the approved release exists, before catalogue submission.
These prepared notes do not authorize any public operation.
