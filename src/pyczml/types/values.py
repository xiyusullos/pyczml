"""CZML property types and graphics objects — all dataclasses."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .base import CzmlBase
from .enums import (
    ArcType,
    ClassificationType,
    ClockRange,
    ClockStep,
    ColorBlendMode,
    CornerType,
    ExtrapolationType,
    HeightReference,
    HorizontalOrigin,
    InterpolationAlgorithm,
    LabelStyle,
    SensorVolumePortionToDisplay,
    ShadowMode,
    StripeOrientation,
    VerticalOrigin,
)


# ─────────────────────────────────────────────────────────
# Section 1: Simple scalar properties
# ─────────────────────────────────────────────────────────

@dataclass
class Boolean(CzmlBase):
    boolean: bool | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class Double(CzmlBase):
    number: float | list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class String(CzmlBase):
    string: str | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class Uri(CzmlBase):
    uri: str | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class Integer(CzmlBase):
    number: int | list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Font(CzmlBase):
    font: str | None = None
    reference: str | None = None
    delete: bool | None = None


# ─────────────────────────────────────────────────────────
# Section 2: Enum-based properties
# ─────────────────────────────────────────────────────────

@dataclass
class HorizontalOriginProp(CzmlBase):
    horizontalOrigin: HorizontalOrigin | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class VerticalOriginProp(CzmlBase):
    verticalOrigin: VerticalOrigin | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class HeightReferenceProp(CzmlBase):
    heightReference: HeightReference | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class LabelStyleProp(CzmlBase):
    labelStyle: LabelStyle | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class ArcTypeProp(CzmlBase):
    arcType: ArcType | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class CornerTypeProp(CzmlBase):
    cornerType: CornerType | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class ShadowModeProp(CzmlBase):
    shadowMode: ShadowMode | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class StripeOrientationProp(CzmlBase):
    stripeOrientation: StripeOrientation | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class ClassificationTypeProp(CzmlBase):
    classificationType: ClassificationType | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class ColorBlendModeProp(CzmlBase):
    colorBlendMode: ColorBlendMode | None = None
    reference: str | None = None
    delete: bool | None = None


@dataclass
class SensorVolumePortionToDisplayProp(CzmlBase):
    portionToDisplay: SensorVolumePortionToDisplay | None = None
    reference: str | None = None
    delete: bool | None = None


# ─────────────────────────────────────────────────────────
# Section 3: Complex value properties (interpolatable)
# ─────────────────────────────────────────────────────────

@dataclass
class Color(CzmlBase):
    rgba: list[int] | list[list[float]] | None = None
    rgbaf: list[float] | list[list[float]] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Position(CzmlBase):
    referenceFrame: str | None = None
    cartesian: list[float] | None = None
    cartographicRadians: list[float] | None = None
    cartographicDegrees: list[float] | None = None
    cartesianVelocity: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Orientation(CzmlBase):
    unitQuaternion: list[float] | None = None
    reference: str | None = None
    velocityReference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class AlignedAxis(CzmlBase):
    unitCartesian: list[float] | None = None
    unitSpherical: list[float] | None = None
    reference: str | None = None
    velocityReference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class EyeOffset(CzmlBase):
    cartesian: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class PixelOffset(CzmlBase):
    cartesian2: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class NearFarScalar(CzmlBase):
    nearFarScalar: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class BoundingRectangle(CzmlBase):
    boundingRectangle: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class DistanceDisplayCondition(CzmlBase):
    distanceDisplayCondition: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class BoxDimensions(CzmlBase):
    cartesian: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class EllipsoidRadii(CzmlBase):
    cartesian: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class ViewFrom(CzmlBase):
    cartesian: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class BackgroundPadding(CzmlBase):
    cartesian2: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Repeat(CzmlBase):
    cartesian2: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class LineCount(CzmlBase):
    cartesian2: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class LineThickness(CzmlBase):
    cartesian2: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class LineOffset(CzmlBase):
    cartesian2: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Translation(CzmlBase):
    cartesian: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Rotation(CzmlBase):
    unitQuaternion: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Scale(CzmlBase):
    cartesian: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Articulation(CzmlBase):
    number: float | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Direction(CzmlBase):
    spherical: list[float] | None = None
    unitSpherical: list[float] | None = None
    cartesian: list[float] | None = None
    unitCartesian: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class RectangleCoordinates(CzmlBase):
    wsen: list[float] | None = None
    wsenDegrees: list[float] | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class Shape(CzmlBase):
    cartesian2: list[float] | list[list[float]] | None = None
    delete: bool | None = None


@dataclass
class DoubleList(CzmlBase):
    array: list[float] | None = None
    references: list[str] | None = None
    delete: bool | None = None


@dataclass
class PositionList(CzmlBase):
    referenceFrame: str | None = None
    cartesian: list[float] | None = None
    cartographicRadians: list[float] | None = None
    cartographicDegrees: list[float] | None = None
    references: list[str] | None = None
    delete: bool | None = None


@dataclass
class PositionListOfLists(CzmlBase):
    cartesian: list[list[float]] | None = None
    cartographicRadians: list[list[float]] | None = None
    cartographicDegrees: list[list[float]] | None = None
    references: list[list[str]] | None = None
    delete: bool | None = None


@dataclass
class DirectionList(CzmlBase):
    spherical: list[float] | None = None
    unitSpherical: list[float] | None = None
    cartesian: list[float] | None = None
    unitCartesian: list[float] | None = None
    delete: bool | None = None


# ─────────────────────────────────────────────────────────
# Section 4: Material types
# ─────────────────────────────────────────────────────────

@dataclass
class SolidColorMaterial(CzmlBase):
    color: Color | None = None


@dataclass
class ImageMaterial(CzmlBase):
    image: Uri | None = None
    repeat: Repeat | None = None
    color: Color | None = None
    transparent: Boolean | None = None


@dataclass
class GridMaterial(CzmlBase):
    color: Color | None = None
    cellAlpha: Double | None = None
    lineCount: LineCount | None = None
    lineThickness: LineThickness | None = None
    lineOffset: LineOffset | None = None


@dataclass
class StripeMaterial(CzmlBase):
    orientation: StripeOrientationProp | None = None
    evenColor: Color | None = None
    oddColor: Color | None = None
    offset: Double | None = None
    repeat: Double | None = None


@dataclass
class CheckerboardMaterial(CzmlBase):
    evenColor: Color | None = None
    oddColor: Color | None = None
    repeat: Repeat | None = None


@dataclass
class PolylineOutlineMaterial(CzmlBase):
    color: Color | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None


@dataclass
class PolylineArrowMaterial(CzmlBase):
    color: Color | None = None


@dataclass
class PolylineGlowMaterial(CzmlBase):
    color: Color | None = None
    glowPower: Double | None = None
    taperPower: Double | None = None


@dataclass
class PolylineDashMaterial(CzmlBase):
    color: Color | None = None
    gapColor: Color | None = None
    dashLength: Double | None = None
    dashPattern: Integer | None = None


@dataclass
class Material(CzmlBase):
    solidColor: SolidColorMaterial | None = None
    image: ImageMaterial | None = None
    grid: GridMaterial | None = None
    stripe: StripeMaterial | None = None
    checkerboard: CheckerboardMaterial | None = None


@dataclass
class PolylineMaterial(CzmlBase):
    solidColor: SolidColorMaterial | None = None
    polylineOutline: PolylineOutlineMaterial | None = None
    polylineArrow: PolylineArrowMaterial | None = None
    polylineDash: PolylineDashMaterial | None = None
    polylineGlow: PolylineGlowMaterial | None = None
    image: ImageMaterial | None = None
    grid: GridMaterial | None = None
    stripe: StripeMaterial | None = None
    checkerboard: CheckerboardMaterial | None = None


# ─────────────────────────────────────────────────────────
# Section 5: Graphics objects
# ─────────────────────────────────────────────────────────

@dataclass
class Billboard(CzmlBase):
    show: Boolean | None = None
    image: Uri | None = None
    scale: Double | None = None
    pixelOffset: PixelOffset | None = None
    eyeOffset: EyeOffset | None = None
    horizontalOrigin: HorizontalOriginProp | None = None
    verticalOrigin: VerticalOriginProp | None = None
    heightReference: HeightReferenceProp | None = None
    color: Color | None = None
    rotation: Double | None = None
    alignedAxis: AlignedAxis | None = None
    sizeInMeters: Boolean | None = None
    width: Double | None = None
    height: Double | None = None
    scaleByDistance: NearFarScalar | None = None
    translucencyByDistance: NearFarScalar | None = None
    pixelOffsetScaleByDistance: NearFarScalar | None = None
    imageSubRegion: BoundingRectangle | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    disableDepthTestDistance: Double | None = None


@dataclass
class Label(CzmlBase):
    show: Boolean | None = None
    text: String | None = None
    font: Font | None = None
    style: LabelStyleProp | None = None
    scale: Double | None = None
    showBackground: Boolean | None = None
    backgroundColor: Color | None = None
    backgroundPadding: BackgroundPadding | None = None
    pixelOffset: PixelOffset | None = None
    eyeOffset: EyeOffset | None = None
    horizontalOrigin: HorizontalOriginProp | None = None
    verticalOrigin: VerticalOriginProp | None = None
    heightReference: HeightReferenceProp | None = None
    fillColor: Color | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    translucencyByDistance: NearFarScalar | None = None
    pixelOffsetScaleByDistance: NearFarScalar | None = None
    scaleByDistance: NearFarScalar | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    disableDepthTestDistance: Double | None = None


@dataclass
class Point(CzmlBase):
    show: Boolean | None = None
    pixelSize: Double | None = None
    heightReference: HeightReferenceProp | None = None
    color: Color | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    scaleByDistance: NearFarScalar | None = None
    translucencyByDistance: NearFarScalar | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    disableDepthTestDistance: Double | None = None


@dataclass
class Model(CzmlBase):
    show: Boolean | None = None
    gltf: Uri | None = None
    scale: Double | None = None
    minimumPixelSize: Double | None = None
    maximumScale: Double | None = None
    incrementallyLoadTextures: Boolean | None = None
    runAnimations: Boolean | None = None
    shadows: ShadowModeProp | None = None
    heightReference: HeightReferenceProp | None = None
    silhouetteColor: Color | None = None
    silhouetteSize: Double | None = None
    color: Color | None = None
    colorBlendMode: ColorBlendModeProp | None = None
    colorBlendAmount: Double | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    nodeTransformations: NodeTransformations | None = None
    articulations: Articulations | None = None


@dataclass
class Path(CzmlBase):
    show: Boolean | None = None
    leadTime: Double | None = None
    trailTime: Double | None = None
    width: Double | None = None
    resolution: Double | None = None
    material: PolylineMaterial | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None


@dataclass
class Polygon(CzmlBase):
    show: Boolean | None = None
    positions: PositionList | None = None
    holes: PositionListOfLists | None = None
    arcType: ArcTypeProp | None = None
    height: Double | None = None
    heightReference: HeightReferenceProp | None = None
    extrudedHeight: Double | None = None
    extrudedHeightReference: HeightReferenceProp | None = None
    stRotation: Double | None = None
    granularity: Double | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    perPositionHeight: Boolean | None = None
    closeTop: Boolean | None = None
    closeBottom: Boolean | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    classificationType: ClassificationTypeProp | None = None
    zIndex: Integer | None = None


@dataclass
class Polyline(CzmlBase):
    show: Boolean | None = None
    positions: PositionList | None = None
    arcType: ArcTypeProp | None = None
    width: Double | None = None
    granularity: Double | None = None
    material: PolylineMaterial | None = None
    followSurface: Boolean | None = None
    shadows: ShadowModeProp | None = None
    depthFailMaterial: PolylineMaterial | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    clampToGround: Boolean | None = None
    classificationType: ClassificationTypeProp | None = None
    zIndex: Integer | None = None


@dataclass
class PolylineVolume(CzmlBase):
    show: Boolean | None = None
    positions: PositionList | None = None
    shape: Shape | None = None
    cornerType: CornerTypeProp | None = None
    granularity: Double | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None


@dataclass
class Ellipse(CzmlBase):
    show: Boolean | None = None
    semiMajorAxis: Double | None = None
    semiMinorAxis: Double | None = None
    height: Double | None = None
    heightReference: HeightReferenceProp | None = None
    extrudedHeight: Double | None = None
    extrudedHeightReference: HeightReferenceProp | None = None
    rotation: Double | None = None
    stRotation: Double | None = None
    granularity: Double | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    numberOfVerticalLines: Integer | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    classificationType: ClassificationTypeProp | None = None
    zIndex: Integer | None = None


@dataclass
class Ellipsoid(CzmlBase):
    show: Boolean | None = None
    radii: EllipsoidRadii | None = None
    innerRadii: EllipsoidRadii | None = None
    minimumClock: Double | None = None
    maximumClock: Double | None = None
    minimumCone: Double | None = None
    maximumCone: Double | None = None
    heightReference: HeightReferenceProp | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    stackPartitions: Integer | None = None
    slicePartitions: Integer | None = None
    subdivisions: Integer | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None


@dataclass
class Box(CzmlBase):
    show: Boolean | None = None
    dimensions: BoxDimensions | None = None
    heightReference: HeightReferenceProp | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None


@dataclass
class Corridor(CzmlBase):
    show: Boolean | None = None
    positions: PositionList | None = None
    width: Double | None = None
    height: Double | None = None
    heightReference: HeightReferenceProp | None = None
    extrudedHeight: Double | None = None
    extrudedHeightReference: HeightReferenceProp | None = None
    cornerType: CornerTypeProp | None = None
    granularity: Double | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    classificationType: ClassificationTypeProp | None = None
    zIndex: Integer | None = None


@dataclass
class Cylinder(CzmlBase):
    show: Boolean | None = None
    length: Double | None = None
    topRadius: Double | None = None
    bottomRadius: Double | None = None
    heightReference: HeightReferenceProp | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    numberOfVerticalLines: Integer | None = None
    slices: Integer | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None


@dataclass
class Rectangle(CzmlBase):
    show: Boolean | None = None
    coordinates: RectangleCoordinates | None = None
    height: Double | None = None
    heightReference: HeightReferenceProp | None = None
    extrudedHeight: Double | None = None
    extrudedHeightReference: HeightReferenceProp | None = None
    rotation: Double | None = None
    stRotation: Double | None = None
    granularity: Double | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None
    classificationType: ClassificationTypeProp | None = None
    zIndex: Integer | None = None


@dataclass
class Wall(CzmlBase):
    show: Boolean | None = None
    positions: PositionList | None = None
    minimumHeights: DoubleList | None = None
    maximumHeights: DoubleList | None = None
    granularity: Double | None = None
    fill: Boolean | None = None
    material: Material | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    shadows: ShadowModeProp | None = None
    distanceDisplayCondition: DistanceDisplayCondition | None = None


@dataclass
class Tileset(CzmlBase):
    show: Boolean | None = None
    uri: Uri | None = None
    maximumScreenSpaceError: Double | None = None


# ─────────────────────────────────────────────────────────
# Section 6: Extension graphics objects (AGI)
# ─────────────────────────────────────────────────────────

@dataclass
class ConicSensor(CzmlBase):
    show: Boolean | None = None
    innerHalfAngle: Double | None = None
    outerHalfAngle: Double | None = None
    minimumClockAngle: Double | None = None
    maximumClockAngle: Double | None = None
    radius: Double | None = None
    showIntersection: Boolean | None = None
    intersectionColor: Color | None = None
    intersectionWidth: Double | None = None
    showLateralSurfaces: Boolean | None = None
    lateralSurfaceMaterial: Material | None = None
    showEllipsoidSurfaces: Boolean | None = None
    ellipsoidSurfaceMaterial: Material | None = None
    showEllipsoidHorizonSurfaces: Boolean | None = None
    ellipsoidHorizonSurfaceMaterial: Material | None = None
    showDomeSurfaces: Boolean | None = None
    domeSurfaceMaterial: Material | None = None
    portionToDisplay: SensorVolumePortionToDisplayProp | None = None
    environmentConstraint: Boolean | None = None
    showEnvironmentOcclusion: Boolean | None = None
    environmentOcclusionMaterial: Material | None = None
    showEnvironmentIntersection: Boolean | None = None
    environmentIntersectionColor: Color | None = None
    environmentIntersectionWidth: Double | None = None
    showThroughEllipsoid: Boolean | None = None
    showViewshed: Boolean | None = None
    viewshedVisibleColor: Color | None = None
    viewshedOccludedColor: Color | None = None
    viewshedResolution: Integer | None = None


@dataclass
class CustomPatternSensor(CzmlBase):
    show: Boolean | None = None
    directions: DirectionList | None = None
    radius: Double | None = None
    showIntersection: Boolean | None = None
    intersectionColor: Color | None = None
    intersectionWidth: Double | None = None
    showLateralSurfaces: Boolean | None = None
    lateralSurfaceMaterial: Material | None = None
    showEllipsoidSurfaces: Boolean | None = None
    ellipsoidSurfaceMaterial: Material | None = None
    showEllipsoidHorizonSurfaces: Boolean | None = None
    ellipsoidHorizonSurfaceMaterial: Material | None = None
    showDomeSurfaces: Boolean | None = None
    domeSurfaceMaterial: Material | None = None
    portionToDisplay: SensorVolumePortionToDisplayProp | None = None
    environmentConstraint: Boolean | None = None
    showEnvironmentOcclusion: Boolean | None = None
    environmentOcclusionMaterial: Material | None = None
    showEnvironmentIntersection: Boolean | None = None
    environmentIntersectionColor: Color | None = None
    environmentIntersectionWidth: Double | None = None
    showThroughEllipsoid: Boolean | None = None
    showViewshed: Boolean | None = None
    viewshedVisibleColor: Color | None = None
    viewshedOccludedColor: Color | None = None
    viewshedResolution: Integer | None = None


@dataclass
class RectangularSensor(CzmlBase):
    show: Boolean | None = None
    xHalfAngle: Double | None = None
    yHalfAngle: Double | None = None
    radius: Double | None = None
    showIntersection: Boolean | None = None
    intersectionColor: Color | None = None
    intersectionWidth: Double | None = None
    showLateralSurfaces: Boolean | None = None
    lateralSurfaceMaterial: Material | None = None
    showEllipsoidSurfaces: Boolean | None = None
    ellipsoidSurfaceMaterial: Material | None = None
    showEllipsoidHorizonSurfaces: Boolean | None = None
    ellipsoidHorizonSurfaceMaterial: Material | None = None
    showDomeSurfaces: Boolean | None = None
    domeSurfaceMaterial: Material | None = None
    portionToDisplay: SensorVolumePortionToDisplayProp | None = None
    environmentConstraint: Boolean | None = None
    showEnvironmentOcclusion: Boolean | None = None
    environmentOcclusionMaterial: Material | None = None
    showEnvironmentIntersection: Boolean | None = None
    environmentIntersectionColor: Color | None = None
    environmentIntersectionWidth: Double | None = None
    showThroughEllipsoid: Boolean | None = None
    showViewshed: Boolean | None = None
    viewshedVisibleColor: Color | None = None
    viewshedOccludedColor: Color | None = None
    viewshedResolution: Integer | None = None


@dataclass
class Fan(CzmlBase):
    show: Boolean | None = None
    directions: DirectionList | None = None
    radius: Double | None = None
    perDirectionRadius: Boolean | None = None
    material: Material | None = None
    fill: Boolean | None = None
    outline: Boolean | None = None
    outlineColor: Color | None = None
    outlineWidth: Double | None = None
    numberOfRings: Integer | None = None


@dataclass
class Vector(CzmlBase):
    show: Boolean | None = None
    color: Color | None = None
    direction: Direction | None = None
    length: Double | None = None
    minimumLengthInPixels: Double | None = None


# ─────────────────────────────────────────────────────────
# Section 7: Helper types
# ─────────────────────────────────────────────────────────

@dataclass
class Clock(CzmlBase):
    currentTime: str | None = None
    multiplier: float | None = None
    range: ClockRange | None = None
    step: ClockStep | None = None


@dataclass
class NodeTransformation(CzmlBase):
    translation: Translation | None = None
    rotation: Rotation | None = None
    scale: Scale | None = None


@dataclass
class NodeTransformations(CzmlBase):
    pass


@dataclass
class Articulations(CzmlBase):
    pass


@dataclass
class CustomProperty(CzmlBase):
    boolean: bool | None = None
    boundingRectangle: list[float] | None = None
    cartesian: list[float] | None = None
    cartographicRadians: list[float] | None = None
    cartographicDegrees: list[float] | None = None
    cartesian2: list[float] | None = None
    unitCartesian: list[float] | None = None
    spherical: list[float] | None = None
    unitSpherical: list[float] | None = None
    rgba: list[int] | None = None
    rgbaf: list[float] | None = None
    colorBlendMode: ColorBlendMode | None = None
    cornerType: CornerType | None = None
    heightReference: HeightReference | None = None
    horizontalOrigin: HorizontalOrigin | None = None
    labelStyle: LabelStyle | None = None
    number: float | None = None
    nearFarScalar: list[float] | None = None
    unitQuaternion: list[float] | None = None
    shadowMode: ShadowMode | None = None
    string: str | None = None
    stripeOrientation: StripeOrientation | None = None
    wsen: list[float] | None = None
    wsenDegrees: list[float] | None = None
    uri: str | None = None
    verticalOrigin: VerticalOrigin | None = None
    reference: str | None = None
    delete: bool | None = None
    epoch: str | None = None
    interpolationAlgorithm: InterpolationAlgorithm | None = None
    interpolationDegree: int | None = None
    forwardExtrapolationType: ExtrapolationType | None = None
    forwardExtrapolationDuration: float | None = None
    backwardExtrapolationType: ExtrapolationType | None = None
    backwardExtrapolationDuration: float | None = None


@dataclass
class CustomProperties(CzmlBase):
    pass


# ─────────────────────────────────────────────────────────
# Section 8: Packet (top-level CZML object)
# ─────────────────────────────────────────────────────────

@dataclass
class Packet(CzmlBase):
    _allow_shorthand = False

    id: str | None = None
    delete: bool | None = None
    name: str | None = None
    parent: str | None = None
    description: String | None = None
    clock: Clock | None = None
    version: str | None = None
    availability: str | list[str] | None = None
    position: Position | None = None
    orientation: Orientation | None = None
    viewFrom: ViewFrom | None = None
    billboard: Billboard | None = None
    label: Label | None = None
    point: Point | None = None
    model: Model | None = None
    path: Path | None = None
    polygon: Polygon | None = None
    polyline: Polyline | None = None
    polylineVolume: PolylineVolume | None = None
    ellipse: Ellipse | None = None
    ellipsoid: Ellipsoid | None = None
    box: Box | None = None
    corridor: Corridor | None = None
    cylinder: Cylinder | None = None
    rectangle: Rectangle | None = None
    tileset: Tileset | None = None
    wall: Wall | None = None
    agi_conicSensor: ConicSensor | None = None
    agi_customPatternSensor: CustomPatternSensor | None = None
    agi_rectangularSensor: RectangularSensor | None = None
    agi_fan: Fan | None = None
    agi_vector: Vector | None = None
