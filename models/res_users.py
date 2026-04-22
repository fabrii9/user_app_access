from odoo import fields, models


class ResUsers(models.Model):
    _inherit = 'res.users'

    restrict_app_access = fields.Boolean(
        string='Restringir acceso a módulos',
        default=False,
        help='Si está activo, el usuario solo verá las aplicaciones seleccionadas abajo.',
    )
    allowed_app_ids = fields.Many2many(
        comodel_name='ir.ui.menu',
        relation='res_users_allowed_apps_rel',
        column1='user_id',
        column2='menu_id',
        string='Aplicaciones permitidas',
        domain=[('parent_id', '=', False)],
        help='Seleccione las aplicaciones que este usuario puede ver. '
             'Solo aplica si "Restringir acceso a módulos" está activado.',
    )

    def write(self, vals):
        result = super().write(vals)
        if 'allowed_app_ids' in vals or 'restrict_app_access' in vals:
            # Invalidar la caché de menús para que los cambios tomen efecto
            self.env['ir.ui.menu'].clear_caches()
        return result
