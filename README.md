# Cam-Wise for Home Assistant

Connect existing Home Assistant cameras to Cam-Wise Desktop for local processing
and Review. Camera images, recordings, datasets and AI models remain local.
The integration supplies status entities and explicitly authorized camera access;
it does not add camera streams, create recordings or supply AI models.

## Requirements

- Home Assistant 2025.2.0 or newer; tested boundaries: 2025.2.0 and 2026.10.1.
- Cam-Wise Desktop **0.1.24 beta**, with recording contract **2**, for paired
  automatic recording input. Desktop and integration versions are independent.
- The manufacturer's integration working in HA and its required recording entitlement.
- A trusted home network. Pairing needs explicit Desktop approval and is revocable.
  HTTP is unencrypted: restrict access to intended hosts; no internet/guest access.

## Install with HACS

Regular **v0.1.1** is being prepared; it is not published yet. The available
**v0.1.0-beta.1** is an older developer preview without the paired recording workflow.
Do not select it as a substitute for this release. After v0.1.1 is published:

1. In **HACS > Custom repositories**, add
   `https://github.com/Cam-Wise/cam-wise-home-assistant` as **Integration**.
2. Download **v0.1.1**, then restart HA. Beta visibility is not needed for a regular
   release. Official catalogue inclusion is a separate step.
3. Open **Settings > Devices & services > Add integration > Cam-Wise**.
4. In Desktop's Home Assistant settings, enable the connection on your trusted
   network. Select its discovered installation in HA, compare the code and approve
   it in Desktop. Use the displayed address/paired-listener port if discovery fails;
   an HA container's `127.0.0.1` is not your Windows PC.

See [installation and upgrades](docs/installation.md) and
[compatibility](docs/compatibility.md) for evidence and limitations.

## Choose cameras and recordings

1. Keep the manufacturer's camera integration connected in HA.
2. Choose **Configure > Choose other entities > Cameras for recorded videos** in
   the Cam-Wise HA integration to authorize cameras.
3. In Desktop, select the authorized HA camera and check its recording metadata.
   Enable automatic reception only when you intend to process recordings.
4. Choose the active model in Desktop. Accepted input is not a guaranteed detection
   or Review item: check Background Tasks and the processing result.

**Ring:** keep both Live view and Last recording authorized for the same doorbell.
When one Last recording source is known, Desktop hides the duplicate Live view
picker choice. Live view still provides needed authorization; do not remove it
because it is hidden. Missing availability or HTTP 403 requires checking HA access
and the Ring recording entitlement, not repeated triggers.

**Reolink:** automatic videos require capture/end metadata and valid device clock,
timezone and DST settings. HA 2025.2.0's tested five-part FILE sources are blocked
for automatic recording input. HA 2026.10.1's seven-part sources work when clock
validation succeeds. General integration support on HA 2025.2.0 remains available.
Ambiguous DST times are skipped rather than guessed.

Activation admits at most one newest completed recording, then new captures only,
after a 30-second stability observation. Reconnection is not archive backfill.
Use one delivery route per physical camera. See [recorded video input](docs/recorded-video-input.md).

## Status and recovery

Status, Review queue and Attention required entities report Desktop state.
Keep existing entry IDs, camera mappings and settings on upgrade. Legacy unpaired
entries need explicit **Reconfigure** and pairing approval; they are not silently
moved. Back up HA before upgrading. Reapprove revoked pairings through HA's
reauthentication flow; retain the entry instead of recreating it for reconnects.
Removing HA entries does not delete Desktop datasets, models or Review history.

## Support and licence

Use [GitHub Issues](https://github.com/Cam-Wise/cam-wise-home-assistant/issues).
Do not post credentials, media or unreviewed logs. See [troubleshooting](docs/troubleshooting.md),
[security](SECURITY.md) and [contributing](CONTRIBUTING.md). Integration software is
MIT licensed; Desktop and brand terms are separate: [LICENSE](LICENSE), [licensing](docs/licensing.md).
