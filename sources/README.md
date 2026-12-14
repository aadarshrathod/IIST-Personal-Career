# Source Register

Original sources are preserved. Generated notes and exports must not replace them.

## Resume

- Relative path: `rough/Aadarsh Tech.pdf`
- SHA-256: `E85BF6C3BD0FDF88BB808764E535FAD6005489FA0390262B9609A7200AA8CEC8`
- Pages: 1
- Metadata title: Aadarsh Rathod - Resume
- Reviewed: 2026-12-12
- Review result: text extraction succeeded with a PDF parser; rendered page was visually readable with no obvious clipping or overlap.
- Embedded-link check: email mailto link and `https://github.com/aadarshrathod`; no LinkedIn hyperlink found.
- Use: source for the initial profile only. It is not a public-sharing approval.

## Future sources

Add each PDF, DOCX, PPT, notebook, or web source with its original path, source date if known, hash where practical, and the profile/wiki pages that cite it. Do not delete or overwrite the original.

## IIST LunarLander training source

- Original download URL: `https://iist.softinator.org/downloads/IIST-LunarLander-Demo.zip`
- Preserved local archive: `training/lunar-lander/source/IIST-LunarLander-Demo.zip`
- Archive SHA-256: `A7DE4AC2EC6D8E743B4DE275CD26E3CA5C21D5B4922EC5F06D49CC41D58A5DEA`
- Extracted raw source is preserved under `training/lunar-lander/source/official-extracted/`.
- Required files were present: `train.py`, `cloud_bridge.py`, `requirements-cloud.txt`, `README-CLOUD.md`, and `IIST-LunarLander-Colab.ipynb`.
- Matching source hashes used by the notebook: `train.py` `706EB4E5BE525B67F0DFD2C86DA2DA546645B1C00A4FFC172E6CFDFAABF7150A`; `cloud_bridge.py` `9E55F9324623AF860CFEDD9B7A00830A0441D28F01366B80B873927F250F54A1`; Colab notebook `EB1C566CDD4EB6266A307974DBE72C230A080585F4C7FEBCB2CD6B720D87DE7D`.
- The cloud snapshot is generated separately at `training/lunar-lander/output/training-snapshot.zip`; its manifest contains only the three training source files and metadata.

## Verified cloud training result

- Supplied result bundle: `training/lunar-lander/output/cloud-20261214-083131-d2e21d-results.zip`
- Result bundle SHA-256: `08C4C60D9DDEACE1D9C56D35F41075B8F33AB7BB4438080672A043409D42E7A2`
- Restored run: `training/lunar-lander/runs/cloud-20261214-083131-d2e21d/`
- Snapshot lineage: `477715ED3E32A308A3637BAEE666BD08800B1C99979CE216BF47B11D88C2DE7E`
- Receipt SHA-256: `748BE5F6A2DE923908B7D854FED39714B2B1CE1BB106FBAC4930DAD1AE63BE67`
- Receipt result: `LunarLander-v3`, CPU, training seed `42`, requested `500,000` steps, actual `501,760` steps, 10 evaluation seeds, random mean `-187.2260`, starting-policy mean `-698.4163`, trained mean `221.4895`.
- Saved model SHA-256: `model.zip` `1A0A060DAB6DDA2355E49AB5DBB38D5E9A478108701B9104959324D8481A2356`; starting model `24F417B355A61C2207812EC7C725E8BC0CB2B0846B2D5BDB9DD24052D38E637C`.
- Replay SHA-256 and readability: `random.gif` `F9FCD517B40F8EEB38D6DD9C687812811AAA7288A865843C4FADCFF1838CB606` (23 frames), `trained.gif` `206C327DF62A92209750C959DEFDD39941CD82580B8710BD930A11F715EF8AAE` (168 frames); both are readable 450x300 GIFs.
- Aadarsh reported Google Colab as the source. The receipt records a completed Linux cloud run but does not itself encode the hosted provider; local Windows re-evaluation was not bit-exact and was not substituted for the cloud receipt.
