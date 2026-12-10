# Problem 8.3 - Audit, Timestamp and Soft-Delete Mixins for Hospital Billing (Hard)
#
# What we have to do:
#     Compliance requires every hospital invoice to be audited on save,
#     stamped with a creation time, and checked for soft-delete before
#     persisting.
#
#     Build cooperative mixins:
#         - AuditMixin, TimestampMixin, SoftDeleteMixin, and Base
#         - Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base)
#     Each save() appends its step to self.log and calls super().save().
#     Print the Method Resolution Order (MRO) and the final inv.log.
#
#     Sample Input :
#         inv = Invoice(invoice_id=77)
#         inv.save()
#         print([c.__name__ for c in Invoice.__mro__])
#         print(inv.log)
#     Sample Output:
#         ['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']
#         ['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
#
# Hint:
#     - Python follows the C3 linearization MRO from left to right.
#     - When every mixin calls super().save(), execution flows smoothly
#       through AuditMixin -> TimestampMixin -> SoftDeleteMixin -> Base.


class Base:
    def __init__(self) -> None:
        self.log: list[str] = []

    def save(self) -> None:
        # Final step at the bottom of the MRO chain
        self.log.append("base:persisted")


class AuditMixin(Base):
    def save(self) -> None:
        self.log.append("audit:begin")
        super().save()


class TimestampMixin(Base):
    def save(self) -> None:
        self.log.append("timestamp:set")
        super().save()


class SoftDeleteMixin(Base):
    def save(self) -> None:
        self.log.append("softdelete:check")
        super().save()


class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base):
    def __init__(self, invoice_id: int) -> None:
        super().__init__()
        self.invoice_id = invoice_id


# Sample run from the problem statement
if __name__ == "__main__":
    inv = Invoice(invoice_id=77)
    inv.save()
    print([c.__name__ for c in Invoice.__mro__])
    print(inv.log)
