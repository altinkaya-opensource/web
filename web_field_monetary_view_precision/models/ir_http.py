# Copyright 2022 Yiğit Budak (https://github.com/yibudak)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import models


class Http(models.AbstractModel):
    _inherit = "ir.http"

    def get_currencies(self):
        """
        Override of ir.http.get_currencies to specify view precision to the currencies.
        """
        currencies = super().get_currencies()
        for currency in self.env["res.currency"].browse(currencies):
            currencies[currency.id]["digits"] = [69, currency.view_precision]
        return currencies
