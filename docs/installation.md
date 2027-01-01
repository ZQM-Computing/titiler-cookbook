# Installation and runtime prerequisites

## Supported Python and package baseline

The cookbook targets TiTiler 0.25.0 and Python 3.11+. The exact upstream tag `developmentseed/titiler@v0.25.0` declares:
- `titiler-application==0.25.0` as the FastAPI application distribution.
- `titiler-core==0.25.0`, `titiler-extensions==0.25.0`, and `titiler-mosaic==0.25.0` as application dependencies.
- `rio-tiler>=7.7,<8.0`, `rasterio`, `fastapi>=0.108.0`, and related runtime dependencies in the core package.
- The `server` extra on `titiler-application` supplies `uvicorn[standard]>=0.12.0`.

Source evidence: [upstream application pyproject.toml at v0.25.0](https://github.com/developmentseed/titiler/blob/v0.25.0/src/titiler/application/pyproject.toml), [core pyproject.toml](https://github.com/developmentseed/titiler/blob/v0.25.0/src/titiler/core/pyproject.toml), and [extensions pyproject.toml](https://github.com/developmentseed/titiler/blob/v0.25.0/src/titiler/extensions/pyproject.toml).

The cookbook itself has no lockfile or dependency manifest. Use a dedicated virtual environment and install the application distribution with the server extra:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install "titiler-application[server]==0.25.0"
python -m pip install rasterio
python -m pip check
python -c "import rasterio; from titiler.application.main import app; print('Rasterio', rasterio.__version__); print('TiTiler application import OK')"
```

The explicit Rasterio install supports the cookbook's synthetic COG generators; it is already a transitive TiTiler core dependency, but declaring it directly makes the generator's requirement visible. The upstream application package pins its TiTiler subpackages to 0.25.0; transitive libraries such as Rasterio and FastAPI are not fully locked by this cookbook. Capture `python -m pip freeze` for any test evidence. Do not install an unpinned `titiler` metapackage or mix packages from another TiTiler release line.

On Windows, use a supported Python 3.11+ installation and create/activate the venv with PowerShell commands; the checked-in examples are Bash scripts and therefore require WSL2 or Git Bash. macOS/Linux can use the Bash commands above. Native GDAL/Rasterio wheels and their platform support must be resolved by pip for the selected Python/OS/architecture; do not combine unrelated system GDAL libraries with an incompatible Rasterio wheel.

## Start a disposable local service

The stock app entry point is `titiler.application.main:app`. Bind to loopback only for local cookbook tests:

```bash
uvicorn titiler.application.main:app --host 127.0.0.1 --port 8000
```

In another terminal, verify:

```bash
curl --fail http://127.0.0.1:8000/healthz
curl --fail http://127.0.0.1:8000/redoc
```

Use `http://127.0.0.1:8000` as the local `TITILER_URL`. The examples use URL-based raster inputs. Do not expose an unauthenticated instance to a public interface: restrict permitted URL schemes/hosts and outbound network access to prevent server-side request forgery (SSRF), protect private imagery, and keep any object-store credentials out of URLs and logs. The loopback command is for disposable local tests, not a production deployment configuration.

## Pattern-specific dependencies

- **01 — COG tiles:** local COG; `curl`; Rasterio for `inputs/generate_cog.py`.
- **02 — Rescaling:** local float COG; `curl`; Rasterio for its generator.
- **03 — STAC endpoints:** TiTiler STAC extension (included by the application distribution's `titiler-extensions[cogeo,stac]` dependency), plus a separately provisioned pgSTAC 0.10.0 / stac-fastapi.pgstac 7.1.0 catalog. Catalog compatibility and endpoint payloads remain unverified.
- **04 — Statistics:** local multiband COG; `curl`; Rasterio for its generator.
- **05 — Custom application:** FastAPI/TiTiler app dependencies plus Uvicorn and rio-tiler (a TiTiler core dependency); its `band-summary` endpoint delegates to rio-tiler `Reader.statistics()` and returns `{bidx, min, max, mean}` for the requested band, with explicit 400/422 errors instead of fabricated values. It is compile-checked and contract-tested offline only, not runtime-validated in CI.
- **06 — Full workflow:** Rasterio, `curl`, optional `jq`, TiTiler, and a disposable pgSTAC/stac-fastapi catalog. The pattern POSTs a catalog item and mutates catalog state; use only a throwaway catalog/database and unique test collection/item IDs.

## Validation boundary

All six cookbook patterns are design-only. The upstream package metadata establishes the package names and declared dependency ranges, not a tested install in this cookbook. No package resolution, install, server startup, endpoint request, catalog write, or end-to-end test was performed in this audit.

**Status: exact TiTiler application distribution and 0.25.0 dependency relationship documented; Python transitive dependency lock, OS matrix, and all runtime behavior remain unverified.**
