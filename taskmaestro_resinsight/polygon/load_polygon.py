"""Task: Import a polygon file from disk."""

from __future__ import annotations

import rips
from taskmaestro import ExecutionContext, Task

from ..models import LoadPolygonInput, Polygon


class LoadPolygon(Task[LoadPolygonInput, Polygon]):
    """Import a polygon file and return the first polygon in it."""

    name = "load_polygon"

    def run(self, input: LoadPolygonInput, ctx: ExecutionContext) -> Polygon:
        ctx.logger.info("Loading polygon from '%s'", input.path)
        collections = input.resinsight.value.project.descendants(rips.PolygonCollection)
        if not collections:
            raise RuntimeError("ResInsight project has no polygon collection")
        polygon = collections[0].import_polygon_file(
            file_name=str(input.path),
            name=input.name or "",
            on_name_conflict=input.if_exists,
        )
        ctx.logger.info("Loaded polygon")
        return Polygon(value=polygon)
