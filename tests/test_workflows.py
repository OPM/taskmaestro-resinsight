"""Tests for workflows exposed through package entry points."""

from taskmaestro import (
    Workflow,
    get_registered_task,
    get_registered_workflow,
    registered_task_names,
    registered_workflow_names,
)

from taskmaestro_resinsight.app.connect_to_resinsight import ConnectToResInsight
from taskmaestro_resinsight.app.exit_resinsight import ExitResInsight
from taskmaestro_resinsight.app.launch_resinsight import LaunchResInsight
from taskmaestro_resinsight.completion.add_full_length_perforation import (
    AddFullLengthPerforation,
    AddFullLengthPerforations,
)
from taskmaestro_resinsight.completion.add_perforation import AddPerforation
from taskmaestro_resinsight.completion.export_completions import (
    ExportCollectedCompletions,
    ExportCompletions,
)
from taskmaestro_resinsight.polygon.load_polygon import LoadPolygon
from taskmaestro_resinsight.project.close_project import CloseProject
from taskmaestro_resinsight.project.import_grid_property import ImportGridProperty
from taskmaestro_resinsight.project.load_model import LoadModel
from taskmaestro_resinsight.project.open_project import OpenProject
from taskmaestro_resinsight.project.save_project import SaveProject
from taskmaestro_resinsight.project.select_eclipse_case import SelectEclipseCase
from taskmaestro_resinsight.surface.load_regular_surface import LoadRegularSurface
from taskmaestro_resinsight.view.configure_grid_view import ConfigureGridView
from taskmaestro_resinsight.view.create_grid_view import CreateGridView
from taskmaestro_resinsight.wellpath.create_well_path import CreateWellPath
from taskmaestro_resinsight.wellpath.load_well_path import LoadWellPath
from taskmaestro_resinsight.wellpath.select_well_path import SelectWellPath
from taskmaestro_resinsight.workflows import resinsight_completions

EXPECTED_TASKS = {
    "resinsight.completion.add_perforation": AddPerforation,
    "resinsight.completion.add_full_length_perforation": AddFullLengthPerforation,
    "resinsight.completion.add_full_length_perforations": AddFullLengthPerforations,
    "resinsight.project.close_project": CloseProject,
    "resinsight.view.configure_grid_view": ConfigureGridView,
    "resinsight.app.connect": ConnectToResInsight,
    "resinsight.view.create_grid_view": CreateGridView,
    "resinsight.wellpath.create_well_path": CreateWellPath,
    "resinsight.app.exit": ExitResInsight,
    "resinsight.completion.export_completions": ExportCompletions,
    "resinsight.completion.export_collected_completions": ExportCollectedCompletions,
    "resinsight.app.launch": LaunchResInsight,
    "resinsight.project.import_grid_property": ImportGridProperty,
    "resinsight.project.load_model": LoadModel,
    "resinsight.polygon.load_polygon": LoadPolygon,
    "resinsight.surface.load_regular_surface": LoadRegularSurface,
    "resinsight.wellpath.load_well_path": LoadWellPath,
    "resinsight.project.open_project": OpenProject,
    "resinsight.project.save_project": SaveProject,
    "resinsight.project.select_eclipse_case": SelectEclipseCase,
    "resinsight.wellpath.select_well_path": SelectWellPath,
}


def test_task_entry_points_are_discoverable() -> None:
    assert EXPECTED_TASKS.keys() <= registered_task_names()
    for name, task in EXPECTED_TASKS.items():
        assert get_registered_task(name) is task


def test_workflow_entry_point_is_discoverable() -> None:
    assert "resinsight.completions" in registered_workflow_names()
    assert get_registered_workflow("resinsight.completions") is resinsight_completions


def test_registered_completions_workflow() -> None:
    assert isinstance(resinsight_completions, Workflow)
    assert resinsight_completions.name == "resinsight_completions"
    assert resinsight_completions.result_task_name == "export_completions"
    assert [name for name, _ in resinsight_completions.topological_order()] == [
        "connect_to_resinsight",
        "select_eclipse_case",
        "select_well_path_1",
        "add_perf_1",
        "select_well_path_2",
        "add_perf_2",
        "export_completions",
    ]
