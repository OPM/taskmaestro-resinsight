# taskmaestro-resinsight

taskmaestro tasks and example workflows for ResInsight.

## Installation

```bash
pip install taskmaestro-resinsight
```

`rips` must match the ResInsight build it talks to. To use the API from a local
ResInsight checkout instead of the released one on PyPI:

```bash
pip install -e /path/to/resinsight/GrpcInterface/Python
```

## Development setup

```bash
git clone https://github.com/OPM/taskmaestro-resinsight ~/src/taskmaestro-resinsight
cd ~/src/taskmaestro-resinsight

# install this repo and its test/lint tools (including Ruff 0.16+)
pip install -e ".[dev]"
```

## Discovering tasks and workflows

Installing the package registers its tasks and completions workflow through the
`taskmaestro.tasks` and `taskmaestro.workflows` entry-point groups. No source-tree scan,
`PYTHONPATH` change, or workflow-directory symlink is needed:

```python
from taskmaestro import (
    get_registered_workflow,
    registered_task_names,
    registered_workflow_names,
)

print(
    sorted(name for name in registered_task_names() if name.startswith("resinsight."))
)
# ['resinsight.completion.add_perforation', 'resinsight.app.connect', ...]

print(registered_workflow_names())
# {'resinsight.completions'}

workflow = get_registered_workflow("resinsight.completions")
print(workflow.to_mermaid())
```

The example in `workflows/resinsight_completions/workflow.yaml` also uses entry-point
identifiers such as `resinsight.app.connect` in its `task:` and `depends_on:` fields. It can
be loaded normally after installation:

```python
from taskmaestro import load_workflow_from_yaml

loaded = load_workflow_from_yaml(
    "workflows/resinsight_completions/workflow.yaml",
    "workflows/resinsight_completions/input.yaml",
)
```

Applications can use `registered_workflows()` as their workflow catalogue and avoid the
old convention of scanning `~/.taskmaestro/workflows`.

## Included operations

The package includes tasks for launching, connecting to, and exiting ResInsight; opening,
saving, and closing projects; loading cases, properties, surfaces, polygons, and well paths; creating
and configuring grid views; and creating or exporting well completions.

## Continuous integration

CI tests branches and pull requests against the latest ResInsight dev build and its
matching `rips` wheel from
[resinsight-builds `dev-latest`](https://github.com/CeetronSolutions/resinsight-builds/releases/tag/dev-latest).
Tagged releases (`v*`) are tested against the pinned ResInsight release.

## Running tests

```bash
RESINSIGHT_EXECUTABLE=/path/to/ResInsight pytest tests/ -v
```
