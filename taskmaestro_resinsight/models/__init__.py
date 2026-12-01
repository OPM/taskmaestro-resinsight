"""Pydantic models for ResInsight tasks."""

from __future__ import annotations

import datetime
import pathlib
from typing import Literal

import rips
from pydantic import BaseModel, ConfigDict, Field, field_validator
from taskmaestro import ObjectModel


class Vec3(BaseModel):
    """Three-dimensional vector with x, y, and z components."""

    x: float
    y: float
    z: float


class RipsInstance(ObjectModel[rips.Instance]):
    """Active connection to a running ResInsight application."""


class FilePath(BaseModel):
    """A file path provided via config."""

    path: str


class GridCase(ObjectModel[rips.Reservoir]):
    """Loaded Eclipse reservoir grid case."""


class RegularSurface(ObjectModel[rips.Surface]):
    """Loaded regular surface file."""


class Polygon(ObjectModel[rips.Polygon]):
    """Imported polygon."""


class GridView(ObjectModel[rips.View]):
    """Grid view on a loaded Eclipse case."""


class ConfigureGridViewInput(BaseModel):
    """Cell result and time step to display in a grid view."""

    grid_view: GridView
    result_type: Literal[
        "DYNAMIC_NATIVE",
        "STATIC_NATIVE",
        "SOURSIMRL",
        "GENERATED",
        "INPUT_PROPERTY",
        "FORMATION_NAMES",
        "ALLAN_DIAGRAMS",
        "FLOW_DIAGNOSTICS",
        "INJECTION_FLOODING",
    ]
    result_variable: str = Field(min_length=1)
    time_step: int = Field(default=0, ge=0)


class WellPath(ObjectModel[rips.WellPath]):
    """Imported well trajectory."""


class SelectEclipseCaseInput(BaseModel):
    """Input for SelectEclipseCase: RipsInstance from upstream, case selected via config."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    resinsight: RipsInstance
    case: GridCase = Field(description="Case to use")


class SelectWellPathInput(BaseModel):
    """Input for SelectWellPath: RipsInstance from upstream, well path selected via config."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    resinsight: RipsInstance
    grid_case: GridCase
    well_path: WellPath = Field(description="Well path to use")


class LoadModelInput(BaseModel):
    """Input for LoadModel: RipsInstance from upstream, path from config."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    resinsight: RipsInstance
    path: pathlib.Path = Field(description="Path to the .EGRID file to load")


class OpenProjectInput(BaseModel):
    """Input for opening a ResInsight project file."""

    resinsight: RipsInstance
    path: pathlib.Path = Field(description="Path to the .rsp project file")

    @field_validator("path", mode="before")
    @classmethod
    def _reject_empty_path(cls, value: object) -> object:
        if str(value) in ("", "."):
            raise ValueError("path must not be empty")
        return value


class SaveProjectInput(BaseModel):
    """Input for saving the current ResInsight project."""

    resinsight: RipsInstance
    path: pathlib.Path | None = Field(
        default=None,
        description="Destination .rsp path; omit to save to the current project file",
    )

    @field_validator("path", mode="before")
    @classmethod
    def _reject_empty_path(cls, value: object) -> object:
        if value is not None and str(value) in ("", "."):
            raise ValueError("omit path to save to the current project file")
        return value


class ExitResult(BaseModel):
    """Confirmation that the ResInsight exit command was sent."""

    exited: bool


class LoadWellPathInput(BaseModel):
    """Input for LoadWellPath: RipsInstance + grid_case from upstream, path from config."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    resinsight: RipsInstance
    grid_case: GridCase
    path: pathlib.Path = Field(
        description="Path to the .dev well-trajectory file to load"
    )
    well_key: str = Field(default="", description="Key for mapped well-path imports")


class CreateWellPathInput(BaseModel):
    """Reference point and targets for a modeled well path."""

    resinsight: RipsInstance
    name: str = Field(min_length=1, description="Name of the well path")
    reference_point: Vec3
    targets: list[Vec3] = Field(min_length=1)


class LoadRegularSurfaceInput(BaseModel):
    """Input for LoadRegularSurface: RipsInstance + path from config."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    resinsight: RipsInstance
    path: pathlib.Path = Field(description="Path to the regular surface file to load")
    if_exists: rips.NameConflictPolicy = Field(
        default=rips.NameConflictPolicy.OVERWRITE,
        description="How to handle an existing surface with the same name",
    )


class LoadPolygonInput(BaseModel):
    """Input for LoadPolygon: RipsInstance + path from config."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    resinsight: RipsInstance
    path: pathlib.Path = Field(
        description="Path to the polygon file (*.pol, *.dat, *.txt, *.csv)"
    )
    name: str | None = Field(
        default=None,
        min_length=1,
        description="Name of the polygon folder; defaults to the file name",
    )
    if_exists: rips.NameConflictPolicy = Field(
        default=rips.NameConflictPolicy.OVERWRITE,
        description="How to handle an existing polygon folder with the same name",
    )


class ImportGridPropertyInput(BaseModel):
    """Input for ImportGridProperty: RipsInstance, case, and property paths."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    resinsight: RipsInstance
    grid_case: GridCase
    paths: list[pathlib.Path] = Field(
        description="Paths to grid property files to load"
    )


class AddPerforationInput(BaseModel):
    """Input for AddPerforation: RipsInstance + well from upstream, MD range from config."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    resinsight: RipsInstance
    well_path: WellPath
    event_date: datetime.date = Field(description="Perforation event date")
    start_md: float
    end_md: float


class PerforationOutput(ObjectModel[rips.WellPath]):
    """Output of AddPerforation: perforation interval details."""

    start_md: float
    end_md: float
