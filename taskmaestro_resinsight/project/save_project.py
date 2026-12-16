"""Task: Save the current ResInsight project."""

from __future__ import annotations

from taskmaestro import ExecutionContext, Task

from ..models import RipsInstance, SaveProjectInput


class SaveProject(Task[SaveProjectInput, RipsInstance]):
    """Save the current project and pass through the ResInsight connection."""

    name = "save_project"

    def run(self, input: SaveProjectInput, ctx: ExecutionContext) -> RipsInstance:
        destination = str(input.path) if input.path is not None else ""
        ctx.logger.info(
            "Saving ResInsight project to %s",
            destination or "the current project file",
        )
        input.resinsight.value.project.save(destination)
        ctx.logger.info("Saved ResInsight project")
        return input.resinsight
