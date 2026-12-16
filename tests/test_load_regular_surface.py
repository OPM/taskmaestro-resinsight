"""Tests for LoadRegularSurface."""

from __future__ import annotations

from pathlib import Path

import pytest
import rips
from taskmaestro import ExecutionContext

from taskmaestro_resinsight.models import (
    LoadRegularSurfaceInput,
    RegularSurface,
    RipsInstance,
)
from taskmaestro_resinsight.surface.load_regular_surface import LoadRegularSurface


class TestLoadRegularSurface:
    @pytest.fixture(autouse=True)
    def _clean_surfaces(self, rips_instance_model: RipsInstance):
        def clear() -> None:
            folder = rips_instance_model.value.project.surface_folder()
            for surface in folder.descendants(rips.SurfaceInterface):
                surface.delete()

        clear()
        yield
        clear()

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

    def test_auto_rename_keeps_existing_surface(
        self,
        ctx: ExecutionContext,
        rips_instance_model: RipsInstance,
        regular_surface_path: str,
    ) -> None:
        self._load(rips_instance_model, regular_surface_path, None, ctx)
        self._load(
            rips_instance_model,
            regular_surface_path,
            rips.NameConflictPolicy.AUTO_RENAME,
            ctx,
        )

        names = self._surface_names(rips_instance_model)
        assert len(names) == 2
        assert len(set(names)) == 2

    def test_fail_raises_on_existing_surface(
        self,
        ctx: ExecutionContext,
        rips_instance_model: RipsInstance,
        regular_surface_path: str,
    ) -> None:
        self._load(rips_instance_model, regular_surface_path, None, ctx)

        with pytest.raises(rips.RipsError, match="already exists"):
            self._load(
                rips_instance_model,
                regular_surface_path,
                rips.NameConflictPolicy.FAIL,
                ctx,
            )

        assert len(self._surface_names(rips_instance_model)) == 1

    @pytest.mark.parametrize("policy", [None, rips.NameConflictPolicy.OVERWRITE])
    def test_overwrite_replaces_existing_surface(
        self,
        ctx: ExecutionContext,
        rips_instance_model: RipsInstance,
        regular_surface_path: str,
        policy: rips.NameConflictPolicy | None,
    ) -> None:
        self._load(rips_instance_model, regular_surface_path, None, ctx)
        self._load(rips_instance_model, regular_surface_path, policy, ctx)

        assert len(self._surface_names(rips_instance_model)) == 1

    @staticmethod
    def _load(
        resinsight: RipsInstance,
        path: str,
        policy: rips.NameConflictPolicy | None,
        ctx: ExecutionContext,
    ) -> RegularSurface:
        kwargs = {} if policy is None else {"if_exists": policy}
        return LoadRegularSurface().run(
            LoadRegularSurfaceInput(resinsight=resinsight, path=Path(path), **kwargs),
            ctx,
        )

    @staticmethod
    def _surface_names(resinsight: RipsInstance) -> list[str]:
        folder = resinsight.value.project.surface_folder()
        return [
            s.surface_user_description
            for s in folder.descendants(rips.SurfaceInterface)
        ]
