# Installation and runtime prerequisites

## Required runtime

The README identifies TiTiler 0.25.0, Python 3.11+, a COG input, and Bash. The patterns are design-only; the contract workflow does not launch TiTiler or validate tile, STAC, or statistics responses.

Use the official [TiTiler installation documentation](https://developmentseed.org/titiler/) and select the package extras required by the pattern (core, extensions, or application). Create a dedicated Python 3.11+ virtual environment, pin the exact TiTiler 0.25.0-compatible package set, and record resolved versions. Do not assume installing a single `titiler` meta-package provides every subpackage referenced by the example entrypoint `titiler.application.main:app`.

Verify the selected package environment without exposing a service:

```bash
python --version
python -m pip show titiler-core titiler-application
```

The exact installed distribution names depend on the selected TiTiler extra/package set; confirm them against the upstream release documentation before using this check.

## Optional local service

A local COG is required for tile patterns. Create it using the COG cookbook and synthetic data. If launching the API for a disposable test, bind to loopback only and validate expected endpoints against the exact installed release. Do not connect to a production object store or expose an unauthenticated tile server.

**Status: runtime prerequisites and version target documented; package set, service startup, and all endpoint behavior remain unverified.**
