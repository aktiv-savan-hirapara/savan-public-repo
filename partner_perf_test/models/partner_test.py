import time
from odoo import models, fields


class PartnerPerformanceTest(models.Model):
    _inherit = "res.partner"

    old_id = fields.Char()
    old_id_ref = fields.Char()

    def run_performance_test(self, limit=10000):
        partners = self.search([], limit=limit)

        # Reset values
        partners.write({
            "old_id": False,
            "old_id_ref": False,
        })

        # Scenario 1: filtered + loop
        start = time.perf_counter()

        partners_to_update = partners.filtered(
            lambda p: not p.old_id and not p.old_id_ref
        )

        for partner in partners_to_update:
            reference = str(partner.id)
            partner.write({
                "old_id": str(partner.id),
                "old_id_ref": reference,
            })

        scenario1_time = time.perf_counter() - start

        # Reset again
        partners.write({
            "old_id": False,
            "old_id_ref": False,
        })

        # Scenario 2: for + if
        start = time.perf_counter()

        for partner in partners:
            if not partner.old_id and not partner.old_id_ref:
                reference = str(partner.id)
                partner.write({
                    "old_id": str(partner.id),
                    "old_id_ref": reference,
                })

        scenario2_time = time.perf_counter() - start

        print(f"Scenario 1 (filtered + loop): {scenario1_time:.6f} sec")
        print(f"Scenario 2 (for + if): {scenario2_time:.6f} sec")

        return {
            "scenario1": scenario1_time,
            "scenario2": scenario2_time,
        }
