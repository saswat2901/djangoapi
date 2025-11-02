from django.db import models

class Course(models.Model):
	Name= models.CharField(max_length=200)
	Language= models.CharField(max_length=200)
	Price= models.CharField(max_length=200)


	def __str__ (self):
		return self.Name