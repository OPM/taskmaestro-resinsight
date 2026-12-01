"""Tests for LoadRegularSurface."""

from __future__ import annotations

from pathlib import Path

import rips
from taskmaestro import ExecutionContext

from taskmaestro_resinsight.load_regular_surface import LoadRegularSurface
from taskmaestro_resinsight.models import (
    LoadRegularSurfaceInput,
    RegularSurface,
    RipsInstance,
)


class TestLoadRegularSurface:
    def test_name(self) -> None:
        assert LoadRegularSurface.name == "load_regular_surface"

    def test_run_imports_regular_surface(
        self,
        ctx: ExecutionContext,
        rips_instance_model: RipsInstance,
        regular_surface_path: str,
    ) -> None:
        result = LoadRegularSurface().run(
            LoadRegularSurfaceInput(
                resinsight=rips_instance_model,
                path=Path(regular_surface_path),
            ),
            ctx,
        )

        assert isinstance(result, RegularSurface)
        assert result.value is not None

    def test_run_with_name_and_conflict_policy(
        self,
        ctx: ExecutionContext,
        rips_instance_model: RipsInstance,
        regular_surface_path: str,
    ) -> None:
        result = LoadRegularSurface().run(
            LoadRegularSurfaceInput(
                resinsight=rips_instance_model,
                path=Path(regular_surface_path),
                name="my_surface",
                if_exists=rips.NameConflictPolicy.AUTO_RENAME,
            ),
            ctx,
        )

        assert isinstance(result, RegularSurface)
        assert result.value.surface_user_description == "my_surface"
