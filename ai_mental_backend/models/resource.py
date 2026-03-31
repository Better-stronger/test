##心理资料的类


class PsychologicalResource:
    def __init__(
        self, resource_id, title, resource_type,
        content, summary, tags, view_count=0
    ):
        self.resource_id = resource_id
        self.title = title
        self.resource_type = resource_type  # article/video
        self.content = content
        self.summary = summary
        self.tags = tags
        self.view_count = view_count

    def to_dict(self):
        return {
            "resource_id": self.resource_id,
            "title": self.title,
            "type": self.resource_type,
            "content": self.content,
            "summary": self.summary,
            "tags": self.tags,
            "view_count": self.view_count
        }