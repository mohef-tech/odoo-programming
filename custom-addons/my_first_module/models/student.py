from odoo import models, fields

class Student(models.Model):
    _name = 'school.student'
    _description = 'Student'

    name = fields.Char(string='Nama Lengkap', required=True)
    email = fields.Char(string='Email', required=True)
    age = fields.Integer(string='Umur', required=True)