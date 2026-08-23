from odoo import models, fields

class Course(models.Model):
    _name = 'school.course'
    _description = 'Course'

    name = fields.Char(string='Nama Mata Kuliah', required=True)

    teacher_id = fields.Many2one('school.teacher', string="Dosen Pengampu")

    student_ids = fields.Many2many('school.student', string="Mahasiswa terdaftar")