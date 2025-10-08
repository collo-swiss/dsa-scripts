class Node:
    def __init__(self, name: str):
        self.name = name
        self.children = []
        self.is_file = False
# "/a/b/file1"
class System:
    def __init__(self):
        self.root = Node('/')

    def traverse(self, path):
        if path == "/":
            return self.root, ""
        else:
            parts = path.split('/')
            parts.pop(0)
            current = self.root

            for each in parts:
                if each not in current.children:
                    return None, parts[-1]
                current = current.children[each]

        return current, parts[-1]
    
    def print_system(self):
        current = self.root

        path = ["/"]

        if not current.children:
            return "/"
        else:
            children = current.children
            while (len(children) > 0):
                child = children[0]
                path.append(child.name)
                current = child
                children = current.children
        
        final_path = "".join(path)
        print(final_path)
        return final_path

    def create_file(self, file):
        parts = file.split('/')
        parts.pop(0)

        current = self.root
        if not current.children:
            child = Node(parts[0])
            current.children.append(child)
            return

        for part in parts:
            while (current.name != part):
              child = current.children[0]
              current = child

            child = Node(part)
            print(child.name, part)
            current.children.append(child)
            break
            # while (child.name != part):
            #     current = child
            #     if not current.children:
            #         return
            #     child = current.children[0]

            # child = Node(part)
            # current.children.append(child)
        # for part in parts:
        #     child = Node(part)
        #     current.children.append(child)
        #     current = part
        return

    def read_file(self, file):
        pass

    def list_files(self, root):
        pass

    def delete_file(self, file):
        pass


def solution(queries: list[list[str]]) -> list:
    responses = []

    filesystem = System()
    for each in queries:
        query = each[0]
        param = each[1]

        match (query):
            case "CREATE":
                response = filesystem.create_file(param)
            # case "READ":
            #     response = filesystem.read_file(param)
            # case "LIST":
            #     response = filesystem.list_files(param)
            # case "DELETE":
            #     response = filesystem.delete_file(param)
        responses.append(response)
        print("current db: {}, query: {} and response: {}\n".format(filesystem.print_system(), query, response))
    return responses



queries = [
    ["CREATE", "/a"],
    ["CREATE", "/a/b"],
    ["CREATE", "/a/b/file1"],
    ["READ", "/a/b"],           # returns "true"
    ["READ", "/a/b/file1"],     # returns "true"
    ["LIST", "/a"],             # returns ["b"]
    ["LIST", "/a/b"],           # returns ["file1"]
    ["DELETE", "/a/b"],
    ["READ", "/a/b/file1"],     # returns "false"
    ["LIST", "/a"],             # returns []
]

solution(queries)