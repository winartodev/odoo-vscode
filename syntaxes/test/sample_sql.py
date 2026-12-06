from odoo import fields, models


class Sample(models.Model):
    _name = "sample.model"

    _sql_constraints = [
        ("name_uniq", "unique(name)", "Name must be unique"),
        ("qty_pos", """CHECK(qty >= 0)""", "Qty must be positive"),
    ]

    _name_idx = models.Index("(name)")
    _name_unique = models.Constraint("UNIQUE(name)", "Name must be unique")

    def run(self):
        self.env.cr.execute("SELECT id FROM res_partner WHERE active = %s", (True,))
        self._cr.execute("""
            SELECT id, name
              FROM res_partner
             WHERE company_id = %(company)s
        """, {"company": 1})
        query = "SELECT 1"
        self.env.cr.execute(query)  # not highlighted: no string literal
        self.env.cr.executemany(
            # comment between
            "INSERT INTO t (a) VALUES (%s)", [(1,)],
        )
        other = "SELECT not highlighted"
