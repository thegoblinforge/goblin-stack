import os, tempfile, unittest
os.environ["TASKS_FILE"] = os.path.join(tempfile.mkdtemp(), "t.json")
from tasks import core, store

class T(unittest.TestCase):
    def setUp(self):
        if os.path.exists(store.PATH): os.remove(store.PATH)
    def test_add_list(self):
        core.add("a", 2); core.add("b", 1)
        self.assertEqual([t["title"] for t in core.list_tasks()], ["b", "a"])
    def test_done_hidden(self):
        i = core.add("a"); core.complete(i)
        self.assertEqual(core.list_tasks(), [])
if __name__ == "__main__":
    unittest.main()
