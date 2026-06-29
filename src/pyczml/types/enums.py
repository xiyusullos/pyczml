"""All CZML enumeration types used as property values."""

from __future__ import annotations

from enum import StrEnum


class HorizontalOrigin(StrEnum):
    LEFT = "LEFT"
    CENTER = "CENTER"
    RIGHT = "RIGHT"


class VerticalOrigin(StrEnum):
    BASELINE = "BASELINE"
    BOTTOM = "BOTTOM"
    CENTER = "CENTER"
    TOP = "TOP"


class HeightReference(StrEnum):
    NONE = "NONE"
    CLAMP_TO_GROUND = "CLAMP_TO_GROUND"
    RELATIVE_TO_GROUND = "RELATIVE_TO_GROUND"


class LabelStyle(StrEnum):
    FILL = "FILL"
    OUTLINE = "OUTLINE"
    FILL_AND_OUTLINE = "FILL_AND_OUTLINE"


class ArcType(StrEnum):
    NONE = "NONE"
    GEODESIC = "GEODESIC"
    RHUMB = "RHUMB"


class CornerType(StrEnum):
    ROUNDED = "ROUNDED"
    MITERED = "MITERED"
    BEVELED = "BEVELED"


class ShadowMode(StrEnum):
    DISABLED = "DISABLED"
    ENABLED = "ENABLED"
    CAST_ONLY = "CAST_ONLY"
    RECEIVE_ONLY = "RECEIVE_ONLY"


class StripeOrientation(StrEnum):
    HORIZONTAL = "HORIZONTAL"
    VERTICAL = "VERTICAL"


class ClassificationType(StrEnum):
    TERRAIN = "TERRAIN"
    CESIUM_3D_TILE = "CESIUM_3D_TILE"
    BOTH = "BOTH"


class ColorBlendMode(StrEnum):
    HIGHLIGHT = "HIGHLIGHT"
    REPLACE = "REPLACE"
    MIX = "MIX"


class SensorVolumePortionToDisplay(StrEnum):
    COMPLETE = "COMPLETE"
    BELOW_ELLIPSOID_HORIZON = "BELOW_ELLIPSOID_HORIZON"
    ABOVE_ELLIPSOID_HORIZON = "ABOVE_ELLIPSOID_HORIZON"


# ── Clock enums ───────────────────────────────────────

class ClockRange(StrEnum):
    UNBOUNDED = "UNBOUNDED"
    CLAMPED = "CLAMPED"
    LOOP_STOP = "LOOP_STOP"


class ClockStep(StrEnum):
    TICK_DEPENDENT = "TICK_DEPENDENT"
    SYSTEM_CLOCK_MULTIPLIER = "SYSTEM_CLOCK_MULTIPLIER"
    SYSTEM_CLOCK = "SYSTEM_CLOCK"


# ── Interpolation enums ───────────────────────────────

class InterpolationAlgorithm(StrEnum):
    LINEAR = "LINEAR"
    LAGRANGE = "LAGRANGE"
    HERMITE = "HERMITE"


class ExtrapolationType(StrEnum):
    NONE = "NONE"
    HOLD = "HOLD"
    EXTRAPOLATE = "EXTRAPOLATE"
