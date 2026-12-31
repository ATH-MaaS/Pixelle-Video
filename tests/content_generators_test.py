from pathlib import Path
from runpy import run_path


async def test_paragraph_mode_trims_edges_and_preserves_internal_newlines():
    # Load the helper without starting the video service in pixelle_video.__init__.
    utils = Path(__file__).resolve().parents[1] / "pixelle_video" / "utils"
    split_script = run_path(str(utils / "content_generators.py"))["split_narration_script"]
    script = "  first line\ncontinued line  \n\n  second line  \n"

    assert await split_script(script) == ["first line\ncontinued line", "second line"]
