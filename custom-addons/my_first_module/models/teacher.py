from odoo import models, fields

class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher'

    name = fields.Char(string='Nama Lengkap', required=True)
    email = fields.Char(string='Email', required=True)

    course_ids = fields.One2many('school.course', 'teacher_id', string="Mata Kuliah Diampu")