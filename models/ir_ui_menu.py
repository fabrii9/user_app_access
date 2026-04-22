from odoo import api, models


class IrUiMenu(models.Model):
    _inherit = 'ir.ui.menu'

    @api.model
    @api.returns('self')
    def get_user_roots(self):
        roots = super().get_user_roots()

        # El superusuario nunca tiene restricciones
        if self.env.su:
            return roots

        user = self.env.user

        # Si la restricción no está activada, comportamiento normal
        if not user.restrict_app_access:
            return roots

        # Leer las apps permitidas con sudo para evitar problemas de acceso
        allowed_ids = set(user.sudo().allowed_app_ids.ids)

        # Si la lista está vacía con restricción activa, no se muestra nada
        if not allowed_ids:
            return self.browse()

        return roots.filtered(lambda m: m.id in allowed_ids)
