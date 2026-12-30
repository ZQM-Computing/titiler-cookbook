# TiTiler Cookbook — design patterns for cloud-native raster APIs

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)


## Purpose and scope

A **TiTiler cookbook** for serving cloud-native rasters as dynamic map tiles, STAC endpoints, and statistics APIs. Fleet observations recorded for TiTiler 0.25.0 include `/healthz` and `/redoc` checks on Node-1 and Node-3 as of October 2026; these observations do not validate the cookbook's six example patterns. All six patterns remain design-only pending their own runtime evidence. Verify current fleet versions and validate each pattern against your own data, software versions, and operating environment before adopting it.

Geospatial developers and cloud engineers who store imagery as Cloud Optimized GeoTIFFs and want on-the-fly tiles, previews, and band statistics instead of a tile cache.

## Status

**Status:** Active, public — six pattern drafts documented (design-only, gate 1 target; runtime validation pending). The contract workflow checks example inventory, required entrypoints, Python compilation, and shell syntax; it does not launch TiTiler or verify tile, STAC, or statistics responses.

**What this repository is:** TiTiler patterns — COG tile serving, rescaling, STAC-backed endpoints, and statistics, against local files and object storage.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently. Automated checks cover only the paths and environments configured in its workflows; they do not establish production readiness or operational certification.

## Installation

See [docs/installation.md](docs/installation.md) for software setup, platform prerequisites, and verification boundaries.

## Prerequisites

- Python 3.11+ with `titiler-application[server]==0.25.0` in an isolated virtual environment; entry `titiler.application.main:app` (see installation guide)
- Python 3.11+
- Rasterio for the synthetic COG generators
- `curl` for endpoint probes
- A COG to serve (see [cog-cookbook](https://github.com/ZQM-Computing/cog-cookbook) for creating one)
- Bash

## Quickstart

<badge color="warning">No runtime-validated quickstart</badge>

All six patterns are documented as design-only, gate 1 targets. The repository currently provides pattern READMEs and entrypoint files, but its contract checks do not launch TiTiler or verify a tile, STAC, or statistics response. There is therefore no end-to-end command that this README can honestly present as a verified quickstart. Begin by reviewing [pattern 01](examples/01-cog-tiles/README.md) and its explicit evidence/gate requirements; do not treat the documented commands or expected responses as recorded runtime results. No cleanup or deployment workflow is certified here.

## Examples / Patterns

### Patterns

| # | Example | Status | What it demonstrates |
|---|---------|--------|----------------------|
| 01 | [01-cog-tiles](examples/01-cog-tiles/README.md) | Written — design-only, gate 1 target | Serving a local COG as XYZ tiles, with `/cog/info` and tile endpoints |
| 02 | [02-rescaling](examples/02-rescaling/README.md) | Written — design-only, gate 1 target | Rescaling float rasters (`rescale` parameters) so tiles render instead of failing |
| 03 | [03-stac-endpoints](examples/03-stac-endpoints/README.md) | Written — design-only, gate 1 target | STAC-backed tile and statistics endpoints against a pgSTAC catalog |
| 04 | [04-statistics](examples/04-statistics/README.md) | Written — design-only, gate 1 target | Band statistics and histograms over a window, without reading the whole raster |
| 05 | [05-custom-application](examples/05-custom-application/README.md) | Written — design-only, gate 1 target | Extending the TiTiler application with a custom endpoint factory |
| 06 | [06-full-workflow](examples/06-full-workflow/README.md) | Written — design-only, gate 1 target | End-to-end: COG → catalog → tiles → statistics |

### Repository layout

```text
titiler-cookbook/
├── examples/
│   ├── 01-cog-tiles/
│   ├── 02-rescaling/
│   ├── 03-stac-endpoints/
│   ├── 04-statistics/
│   ├── 05-custom-application/
│   └── 06-full-workflow/
├── README.md
└── LICENSE
```

## Validation

### Validation

The contract workflow checks that the six expected example directories, README files, and shell/application entrypoints exist, and that shell examples use fail-fast settings. It does not start TiTiler, generate or serve a COG, call the endpoints, validate returned tiles, or exercise STAC/statistics behavior. The example-level evidence labels remain design-only; fleet health/documentation observations do not validate these cookbook patterns. A pattern should be promoted only after its own version-pinned runtime test records endpoint status, response content type, and expected data result.

## Coordinate reference systems and spatial semantics

### Coordinate reference systems and spatial semantics

COG assets retain their source raster CRS and georeferencing; do not assume all inputs use EPSG:4326. Record the COG's declared CRS, bounds, transform, resolution, and nodata behavior before requesting tiles or statistics. Tile endpoints commonly use a web tile matrix, which is distinct from the raster's native CRS. Confirm the specific TiTiler endpoint's reprojection behavior and output coordinate semantics before interpreting bounds, distances, or pixel sizes. No CRS transformation is validated by the current contract checks.

## Data provenance and licensing

### Data provenance and licensing

Pattern 01 describes a 64×64 synthetic raster generated at runtime; it is not shipped as authoritative imagery. Other patterns remain design-only and do not establish a real imagery ingest or hosted catalog. For real COGs or STAC assets, retain provider, acquisition date, source license, asset URL/checksum, native CRS, processing lineage, and access restrictions. Repository code is MIT-licensed; TiTiler, Rasterio/GDAL, STAC components, cloud providers, and datasets retain their own terms.

## Performance and operational limits

### Performance and operational limits

No pattern has runtime performance evidence. The design descriptions do not establish tile latency, raster read amplification, overview selection, remote object-store throughput, cache behavior, concurrent request capacity, memory use, or statistics accuracy at scale. Measure with representative COG dimensions, tiling/overview structure, compression, remote storage, and workload before making performance claims. The roadmap items are not implemented capabilities.

## Security

### Security

Treat COG URLs, STAC asset hrefs, query parameters, and remote storage credentials as untrusted input. Before deploying any future endpoint, restrict allowed URL schemes/hosts and outbound network access, prevent credentials from appearing in logs or committed examples, and use scoped cloud credentials. Protect service endpoints with an appropriate authentication and authorization boundary, apply request/resource limits, and avoid exposing private imagery metadata. These are deployment requirements, not controls proven by the current repository tests.

## Relationships

### Relationships

- **Raster input documentation:** [COG cookbook](https://github.com/ZQM-Computing/cog-cookbook) covers COG creation and validation; no runtime dependency is provisioned by this repository.
- **Catalog integration target:** [pgSTAC cookbook](https://github.com/ZQM-Computing/pgstac-cookbook) documents the planned STAC catalog pairing; that end-to-end workflow remains design-only.
- **Catalog concepts:** [STAC cookbook](https://github.com/ZQM-Computing/stac-cookbook) covers item/catalog metadata and is a documentation relationship.
- **Documentation relationship:** [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks) is an index, not a runtime dependency.

### More from this series

- [cog-cookbook](https://github.com/ZQM-Computing/cog-cookbook) — Cloud Optimized GeoTIFF creation, validation, TiTiler serving, xarray integration
- [pgstac-cookbook](https://github.com/ZQM-Computing/pgstac-cookbook) — STAC catalogs in PostGIS, stac-fastapi APIs, bulk ingest
- [stac-cookbook](https://github.com/ZQM-Computing/stac-cookbook) — STAC catalog creation, item validation, search API, bulk ops

## Maintenance

### Maintenance

Maintained independently by ZQM Computing. The documented target is TiTiler 0.25.0 with Python 3.11+; the six cookbook patterns remain design-only and their runtime behavior is unverified. Fleet health/documentation observations recorded for Node-1 and Node-3 are dated October 2026 and should be rechecked before use. Update version claims only with current runtime evidence.

### Roadmap

- First pattern pass: COG tiles + rescaling (01, 02)
- Second pass: STAC endpoints + statistics (03, 04), paired with pgstac-cookbook
- Custom application pass (05) once the fleet's TiTiler deployment patterns are written up

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## License

MIT — see [LICENSE](LICENSE). Third-party software and datasets retain their own terms.
