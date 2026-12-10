# Installation and upgrades

## HACS

Regular v0.1.1 is prepared but not published. Once published, add
`https://github.com/Cam-Wise/cam-wise-home-assistant` as an Integration under
HACS Custom repositories, select v0.1.1 and download it. Restart HA, then add
Cam-Wise in Settings > Devices & services. Beta visibility is not needed.
Default-catalogue inclusion is a separate approval. The historical v0.1.0-beta.1
preview does not provide contract-2 recording input.

HACS installs only `custom_components/cam_wise/` in HA's configuration directory.
For manual installation, copy that directory from the chosen release, without
nesting `cam_wise/cam_wise`, and restart HA. No private Desktop source is required.

## Connect and authorize

Use Desktop 0.1.24 beta for paired recording contract 2. Enable its HA connection
on a trusted network, discover it in HA or enter the displayed address and paired
port, compare the code, approve it in Desktop and complete the HA form. Discovery
is optional. Do not guess the port or use HA's loopback address for another host.

Pairing tokens authorize this bounded integration, not the general Desktop API.
They are saved in HA configuration: protect backups. HTTP is unencrypted; restrict
firewall access to trusted peers. No internet/guest network access.

Choose cameras under Configure > Choose other entities > Cameras for recorded
videos. Ring needs Live view and Last recording authorization together. Review
Desktop's metadata check before enabling input. Reolink needs supported FILE
metadata and a valid device clock; see [README](../README.md).

## Upgrade from the developer preview

1. Back up HA configuration including `.storage`, and retain the prior component.
2. Pause automatic input in Desktop before replacing integration files.
3. Select the approved regular version in HACS, download and restart HA.
4. Keep the existing entry: its unique ID, entity IDs, mappings and options should
   remain. Do not remove/recreate the entry as part of the update.
5. Legacy unpaired entries need explicit Reconfigure and Desktop approval before
   using the paired listener. Updating code alone does not grant recording access.
6. Confirm contract 2 on both peers, permissions and status before resuming input.
   An older/incompatible peer blocks video input.

Actual HACS selection of the unpublished tag and a genuine released-version upgrade
remain post-release checks. Local source/lifecycle checks are separate evidence;
see [compatibility](compatibility.md).

## Reload, recovery and removal

Reload preserves saved entry data/options and entity IDs. Runtime waits are not
durable across reload; accepted intake is not proof of completed processing.
For changed addresses use Reconfigure; a different Desktop ID is rejected.
For revoked credentials use reauthentication and explicit approval.

For rollback, pause input and restore the backed-up component and HA configuration
together, then restart. Rolling both peers back to pre-contract 2 is not a proven
safe automatic-recording recovery. Do not delete mappings or Desktop data.

To remove, delete the HA entry, remove the component through HACS and restart HA.
Desktop account/camera data, datasets, models and Review are separate.
