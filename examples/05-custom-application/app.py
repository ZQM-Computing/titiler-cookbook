"""05-custom-application -- extend TiTiler with a custom endpoint factory.

Written against TiTiler 0.25.0 (which depends on rio-tiler >=7.7,<8.0),
Python 3.11+. The stock COG endpoints come from ``TilerFactory``; the
custom ``/custom/band-summary`` endpoint delegates to rio-tiler's
``Reader.statistics()`` and returns only ``{bidx, min, max, mean}``.

Evidence boundary: this file is compile-checked and covered by the
repository's offline contract tests only. It is not runtime-validated in
CI -- no TiTiler server, COG, or network request is exercised there. Run
it against a synthetic COG (see ``inputs/generate_cog.py``) and record
the responses before treating the endpoint as proven.

Run locally, bound to loopback:

    uvicorn app:app --host 127.0.0.1 --port 8000

No credentials are used here. The COG URL is passed per request, which
makes this an SSRF surface if exposed: in any shared deployment,
restrict which URL schemes and hosts may be fetched, or do not expose
the application beyond loopback/private networks.
"""

from fastapi import APIRouter, FastAPI, HTTPException, Query
from rio_tiler.io import Reader
from titiler.core.factory import TilerFactory

# Stock TiTiler COG endpoints, mounted unchanged.
app = FastAPI(title="TiTiler custom application (pattern 05)")
cog = TilerFactory()
app.include_router(cog.router, prefix="/cog")

# Custom router: our own endpoints living beside the stock ones.
custom = APIRouter(prefix="/custom", tags=["custom"])


@custom.get("/ping")
def ping():
    """Prove the custom router is mounted."""
    return {"status": "ok", "app": "titiler-custom-pattern-05"}


@custom.get("/band-summary")
def band_summary(
    url: str = Query(..., description="URL or path of a COG readable by rio-tiler"),
    bidx: int = Query(1, ge=1, description="1-based band index"),
):
    """Reduced per-band summary from rio-tiler Reader statistics.

    Opens the dataset with ``rio_tiler.io.Reader`` and calls
    ``statistics()``, which returns a dict keyed by band name
    (``"b1"``, ``"b2"``, ...) of ``BandStatistics`` models carrying
    ``min``/``max``/``mean`` fields. Only the requested band's three
    values are returned. Note that rio-tiler computes statistics over a
    decimated preview by default (as does TiTiler's stock statistics
    endpoint), so treat the result as a summary, not an exact full-
    resolution census.

    Errors are explicit, never zero-filled: an out-of-range band index
    is a 400, an unreadable dataset or a band with no valid pixels is
    a 422. The submitted URL is not echoed back in error details.
    """
    try:
        with Reader(url) as src:
            band_count = src.dataset.count
            if bidx > band_count:
                raise HTTPException(
                    status_code=400,
                    detail=f"bidx {bidx} out of range: dataset has {band_count} band(s)",
                )
            stats = src.statistics()
    except HTTPException:
        raise
    except Exception as exc:  # unreadable URL, non-raster payload, GDAL errors
        raise HTTPException(
            status_code=422,
            detail=f"could not read raster statistics: {type(exc).__name__}",
        ) from exc

    # rio-tiler keys statistics by band name ("b1"); older shapes used the
    # bare index ("1"). Accept both, but never substitute another band.
    band = stats.get(f"b{bidx}") or stats.get(str(bidx))
    if band is None:
        raise HTTPException(
            status_code=422,
            detail=f"no statistics returned for band {bidx}",
        )
    if not getattr(band, "valid_pixels", None):
        raise HTTPException(
            status_code=422,
            detail=f"band {bidx} has no valid pixels",
        )
    return {"bidx": bidx, "min": band.min, "max": band.max, "mean": band.mean}


app.include_router(custom)
