"""Tests for LoadPolygon."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import Mock

import pytest
import rips
from taskmaestro import ExecutionContext

from taskmaestro_resinsight.models import LoadPolygonInput, Polygon, RipsInstance
from taskmaestro_resinsight.polygon.load_polygon import LoadPolygon


@pytest.fixture
def polygon_path(tmp_path: Path) -> Path:
    path = tmp_path / "square.csv"
    path.write_text("0,0,0\n10,0,0\n10,10,0\n0,10,0\n")
    return path


class TestLoadPolygon:
    def test_name(self) -> None:
        assert LoadPolygon.name == "load_polygon"

    def test_run_passes_arguments_to_rips(
        self, ctx: ExecutionContext, polygon_path: Path
    ) -> None:
        collection = Mock()
        collection.import_polygon_file.return_value = Mock(spec=rips.Polygon)
        instance = Mock(spec=rips.Instance)
        instance.project = Mock(spec=rips.Project)
        instance.project.descendants.return_value = [collection]

        result = LoadPolygon().run(
            LoadPolygonInput(
                resinsight=RipsInstance(value=instance),
                path=polygon_path,
                name="square",
                if_exists=rips.NameConflictPolicy.AUTO_RENAME,
            ),
            ctx,
        )

        collection.import_polygon_file.assert_called_once_with(
            file_name=str(polygon_path),
            name="square",
            on_name_conflict=rips.NameConflictPolicy.AUTO_RENAME,
        )
        assert result.value is collection.import_polygon_file.return_value

    def test_run_fails_without_polygon_collection(
        self, ctx: ExecutionContext, polygon_path: Path
    ) -> None:
        instance = Mock(spec=rips.Instance)
        instance.project = Mock(spec=rips.Project)
        instance.project.descendants.return_value = []

        with pytest.raises(RuntimeError, match="polygon collection"):
            LoadPolygon().run(
                LoadPolygonInput(
                    resinsight=RipsInstance(value=instance), path=polygon_path
                ),
                ctx,
            )

    @pytest.mark.skipif(
        not hasattr(rips.PolygonCollection, "import_polygon_file"),
        reason="installed rips has no PolygonCollection.import_polygon_file",
    )
    def test_run_imports_polygon(
        self,
        ctx: ExecutionContext,
        rips_instance_model: RipsInstance,
        polygon_path: Path,
    ) -> None:
        result = LoadPolygon().run(
            LoadPolygonInput(
                resinsight=rips_instance_model, path=polygon_path, name="square"
            ),
            ctx,
        )

        assert isinstance(result, Polygon)
        assert result.value.name == "square"
