"""python -m unittest, in this folder."""
import tempfile
import unittest
from pathlib import Path

from brain import Brain

EXAMPLES = Path(__file__).parents[1] / "examples"


class Test(unittest.TestCase):
    def test_the_examples_open(self):
        for f in EXAMPLES.glob("*.brain"):
            self.assertTrue(Brain.read(f).memories, f)

    def test_there_and_back(self):
        with tempfile.TemporaryDirectory() as d:
            b = Brain()
            b.data["x_mine"] = {"a": 1}
            picture = b.attach(EXAMPLES / "network.png", "A map")
            b.remember("The router is upstairs", files=[picture["id"]], model="example-model-8b")
            b.write(Path(d) / "a.brain")
            c = Brain.read(Path(d) / "a.brain")
            self.assertEqual(c.file(picture["id"]), (EXAMPLES / "network.png").read_bytes())
            self.assertEqual((c.data["x_mine"], c.memories[0]["model"]), ({"a": 1}, "example-model-8b"))

    def test_others_are_refused(self):
        with tempfile.TemporaryDirectory() as d:
            for bad in ('{"format": "recap.brain/9", "memories": []}', "[]", '{"memories": []}'):
                (Path(d) / "b.brain").write_text(bad)
                self.assertRaises(ValueError, Brain.read, Path(d) / "b.brain")


if __name__ == "__main__":
    unittest.main()
