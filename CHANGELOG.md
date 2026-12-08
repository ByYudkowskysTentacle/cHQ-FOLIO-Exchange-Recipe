# Changelog

Changes to this repository. Each recipe version's own changes are in its `changelog`.

## 2026-12-08
- `folio-chq-extract` is retired: `legacy/`, the byte-parity test and the legacy CI job are removed. FOLIO-Exchange made its first real delivery on 12 Nov 2026. The tool's last version is in commit `18b9767`.
- `tests/test_output.py` checks FOLIO-Exchange's files byte for byte against `tests/expected/`, saved on a fixed day when they still matched the legacy tool's. The mock FOLIO moved to `tests/mock_folio.py`.

## 2026-10-28
- Renamed from FOLIOHQ to cHQ FOLIO Exchange Recipe (`ByYudkowskysTentacle/cHQ-FOLIO-Exchange-Recipe` on GitHub). GitHub sends the old name's links, clones and API calls here.

## 2026-10-27
- FOLIOHQ became the home of the collectionHQ Academic recipe for FOLIO-Exchange and its documentation.
- `recipes/chq-academic/1.0.0.yaml`: the recipe, the source of the copy FOLIO-Exchange ships, with notes on changing it.
- `docs/setup.md`: from nothing to a weekly delivery with FOLIO-Exchange. `docs/layout.md`: every file, column and check, and where each value comes from in FOLIO.
- `examples/feeds/chq.yaml`, a commented feed file, and `examples/reference-eureka/`, a site that runs on FOLIO's public Eureka test system.
- Tests: the recipe validated by FOLIO-Exchange, the examples run against a mock FOLIO, the layout doc and the shipped copy checked against the recipe, and byte parity with the legacy tool.
- `folio-chq-extract` moved to `legacy/`, unchanged, as a fallback until FOLIO-Exchange's first real delivery.
