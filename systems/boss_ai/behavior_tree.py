class BTNode:
    def tick(self, context): return "FAILURE"

class Selector(BTNode):
    def __init__(self, children): self.children = children
    def tick(self, context):
        for child in self.children:
            status = child.tick(context)
            if status != "FAILURE": return status
        return "FAILURE"
