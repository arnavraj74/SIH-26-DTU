# Spatial Governance Specification

> Authority: [canonical-contracts.md](canonical-contracts.md) §2–§3, [SRS](srs.md) §27.4, [system-architecture.md](system-architecture.md) §Processing decisions
> Status: Phase 0 — Canonical Contract Decision Package
> Decision: DR-028, DR-029, DR-037

## 1. Canonical Bounding Box

There is exactly ONE bounding-box representation in the system:

```text
BoundingBox {
    x_min:  number    # left edge
    y_min:  number    # top edge
    x_max:  number    # right edge
    y_max:  number    # bottom edge
    coordinate_space: string  # "pixel_frame" or "normalized_frame"
}
```

**Status:** LOCKED (DR-028)

### Constraints

| Coordinate space | Valid ranges |
|---|---|
| `pixel_frame` | `0 ≤ x_min < x_max ≤ frame_width`, `0 ≤ y_min < y_max ≤ frame_height` |
| `normalized_frame` | `0.0 ≤ x_min < x_max ≤ 1.0`, `0.0 ≤ y_min < y_max ≤ 1.0` |

### Forbidden Representations

- ❌ `[x, y, width, height]` — explicitly prohibited by [SRS](srs.md) §Core engineering rules and [canonical-contracts.md](canonical-contracts.md) §2
- ❌ `[x1, y1, x2, y2]` as an unnamed array — use named fields only
- ❌ Centre-point + dimensions (`cx, cy, w, h`)
- ❌ Any module-specific bounding-box convention

## 2. Coordinate Spaces

Three coordinate spaces are defined. Status: LOCKED (DR-029).

### `pixel_frame`

| Property | Value |
|---|---|
| Origin | Top-left corner of the **unrotated decoded frame** |
| X axis | Rightward (increasing x = rightward) |
| Y axis | Downward (increasing y = downward) |
| Units | Pixels (integers for bounding boxes; sub-pixel precision permitted for points if declared) |
| Reference frame | The decoded frame BEFORE any UI rotation; `orientation_degrees` in `FrameContext` is metadata, not a coordinate transform |

### `normalized_frame`

| Property | Value |
|---|---|
| Origin | Same as `pixel_frame` (top-left) |
| X axis | Rightward |
| Y axis | Downward |
| Units | Decimal in inclusive range `[0.0, 1.0]` relative to frame dimensions |
| Conversion | `x_norm = x_pixel / frame_width`, `y_norm = y_pixel / frame_height` |

Normalized coordinates are explicitly identified by `coordinate_space: "normalized_frame"`.

### `geographic`

| Property | Value |
|---|---|
| Format | GeoJSON WGS84 |
| Units | Longitude (x) / Latitude (y) in decimal degrees |
| Usage | Optional `geographic_location` field on Camera or Zone; never substituted for image coordinates |
| Status | Optional. Not required for analytics hand-off |

**Critical rule:** Pixel and normalized coordinates are NEVER compared or mixed without an explicit approved transformation. Geographic coordinates are NEVER substituted for image coordinates.

## 3. Zone Geometry

### Polygon (zone_type: `area`)

- Ordered list of vertices forming a closed, **non-self-intersecting** polygon
- Minimum 3 vertices
- Vertices use the zone's declared `coordinate_space`
- The polygon is implicitly closed (last vertex connects to first)

### Line / Fence (zone_type: `line` or `fence`)

- Ordered list of vertices forming a polyline
- Minimum 2 vertices
- Vertices use the zone's declared `coordinate_space`
- A `fence` is semantically a directional crossing boundary; a `line` is a simpler trigger line

### Zone Versioning

| Property | Value | Status |
|---|---|---|
| `zone_version` | Monotonically increasing integer per `zone_id` | LOCKED (DR-037) |
| Immutability | A published zone version is immutable; updates create a new version | LOCKED |
| Retrospective rewrite | Prior intrusion events retain the `zone_version` against which they were evaluated; updating a zone does NOT alter prior event history | LOCKED |

### Zone Coordinate Space Rules

- Every zone declares its `coordinate_space` at creation
- Zone evaluation MUST use the zone's declared coordinate space
- If an observation's coordinate space differs from the zone's, the evaluating module must perform an explicit, documented coordinate transformation
- Hard-coding zone geometry in analytics source code is **FORBIDDEN** (SRS §32)

## 4. Points

A `Point` is a single coordinate:

```text
Point {
    x: number
    y: number
    coordinate_space: string
}
```

Used within zone geometry vertices and optionally for centroid/position references.

## 5. Conversion Rules

| Conversion | Rule |
|---|---|
| pixel → normalized | `x_norm = x_pixel / frame_width`, `y_norm = y_pixel / frame_height` |
| normalized → pixel | `x_pixel = x_norm * frame_width`, `y_pixel = y_norm * frame_height` |
| pixel/normalized → geographic | Requires camera calibration data — **DEFERRED** (SRS §24.4) |
| geographic → pixel/normalized | Requires camera calibration data — **DEFERRED** |

Any conversion between coordinate spaces must be performed by the module responsible for the evaluation and must be documented in the module's configuration/provenance.

## 6. Forbidden Practices

- ❌ Using `[x, y, width, height]` anywhere in the system
- ❌ Mixing pixel and normalized coordinates without explicit conversion
- ❌ Substituting geographic coordinates for image coordinates
- ❌ Hard-coding zone geometry in analytics code
- ❌ Mutating a published zone version
- ❌ Altering prior intrusion events when a zone is updated
- ❌ Creating module-specific coordinate conventions
- ❌ Omitting `coordinate_space` from a spatial entity
