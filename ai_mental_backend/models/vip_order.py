##vip订单的类


class VipOrder:
    def __init__(
        self, order_id, user_id, amount, status,
        payment_method=None, paid_at=None, expire_at=None, created_at=None
    ):
        self.order_id = order_id
        self.user_id = user_id
        self.amount = amount
        self.status = status  # pending / paid / refunded
        self.payment_method = payment_method
        self.paid_at = paid_at
        self.expire_at = expire_at
        self.created_at = created_at

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "user_id": self.user_id,
            "amount": self.amount,
            "status": self.status,
            "paid_at": self.paid_at,
            "expire_at": self.expire_at
        }