##收藏的类


class Collection:
    def __init__(self, collect_id, user_id, resource_id, create_time):
        self.collect_id = collect_id
        self.user_id = user_id
        self.resource_id = resource_id
        self.create_time = create_time

    def to_dict(self):
        return {
            "collect_id": self.collect_id,
            "user_id": self.user_id,
            "resource_id": self.resource_id,
            "create_time": self.create_time
        }