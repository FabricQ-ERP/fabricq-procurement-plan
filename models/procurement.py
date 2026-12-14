from odoo import api, fields, models


class FabricqProcurement(models.Model):
    _name = 'fabricq.procurement'
    _description = 'Iepirkums'
    _order = 'plan_year desc, planned_date'
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string='Iepirkuma priekšmets', required=True, tracking=True)
    reference = fields.Char(string='Identifikācijas Nr.')
    plan_year = fields.Integer(string='Plāna gads')
    procedure = fields.Selection([('open', 'Atklāts konkurss'), ('negotiated', 'Sarunu procedūra'), ('small', 'Mazais iepirkums'), ('framework', 'Vispārīgā vienošanās'), ('other', 'Cits')], string='Procedūra')
    cpv_code = fields.Char(string='CPV kods')
    estimated_value = fields.Float(string='Paredzamā līgumcena, EUR')
    planned_date = fields.Date(string='Plānotā izsludināšana')
    user_id = fields.Many2one('res.users', string='Atbildīgais')
    state = fields.Selection([('planned', 'Plānots'), ('announced', 'Izsludināts'), ('evaluation', 'Vērtēšanā'), ('awarded', 'Līgums noslēgts'), ('cancelled', 'Pārtraukts')], string='Statuss', default='planned')
