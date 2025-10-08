class FileSystemNode:
    def __init__(self, name: str):
        self.name = name
        self.children = {}  # key: name, value: FileSystemNode
        self.is_file = False  # mark whether this node is a file or directory

class FileSystem:
    def __init__(self):
        self.root = FileSystemNode("/")

    def _get_node(self, path: str) -> FileSystemNode | None:
        if path == "/":
            return self.root

        parts = [p for p in path.strip("/").split("/") if p]
        current = self.root

        for part in parts:
            if part not in current.children:
                return None
            current = current.children[part]

        return current

    def _traverse(self, path: str) -> tuple[FileSystemNode | None, str]:
        """Traverse to the parent node of the given path. Returns (parent_node, last_part)."""
        if path == "/":
            return self.root, ""

        parts = [p for p in path.strip("/").split("/") if p]
        current = self.root

        for part in parts[:-1]:
            if part not in current.children:
                return None, parts[-1]
            current = current.children[part]

        return current, parts[-1]

    def create(self, path: str):
        parent, name = self._traverse(path)
        if parent is None:
            return  # parent path doesn't exist
        if name in parent.children:
            return  # already exists
        parent.children[name] = FileSystemNode(name)

    def read(self, path: str) -> str:
        node = self._get_node(path)
        return "true" if node else "false"

    def delete(self, path: str):
        parent, name = self._traverse(path)
        if parent and name in parent.children:
            del parent.children[name]

    def list_dir(self, path: str) -> list:
        node = self._get_node(path)
        if node and not node.is_file:
            return sorted(node.children.keys())
        return []

    

fs = FileSystem()
fs.create("/a")
fs.create("/a/b")
fs.create("/a/b/file1")
print(fs.read("/a/b"))         # "true"
print(fs.read("/a/b/file1"))   # "true"
print(fs.list_dir("/a"))       # ["b"]
print(fs.list_dir("/a/b"))     # ["file1"]
fs.delete("/a/b")
print(fs.read("/a/b/file1"))   # "false"
print(fs.list_dir("/a"))