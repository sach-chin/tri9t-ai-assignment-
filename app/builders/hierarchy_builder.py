class HierarchyBuilder:

    def __init__(self):

        self.root = {
            "node_type": "document",
            "title": "",
            "level": 0,
            "content": [],
            "children": []
        }

        self.stack = []

    def build(self, classified_blocks):

        for block in classified_blocks:

            # -------------------------
            # Document Title
            # -------------------------
            if block["type"] == "title":

                self.root["title"] = block["text"]

                continue

            # -------------------------
            # Heading
            # -------------------------
            if block["type"] == "heading":

                node = {
                    "node_type": "heading",
                    "title": block["text"],
                    "level": block["level"],
                    "content": [],
                    "children": []
                }

                while (
                    self.stack
                    and self.stack[-1]["level"] >= node["level"]
                ):
                    self.stack.pop()

                if self.stack:
                    self.stack[-1]["children"].append(node)
                else:
                    self.root["children"].append(node)

                self.stack.append(node)

            # -------------------------
            # Paragraph / List / Table
            # -------------------------
            else:

                if self.stack:

                    self.stack[-1]["content"].append({
                        "node_type": block["type"],
                        "text": block["text"]
                    })

        return self.root