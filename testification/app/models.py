from django.db import models

class TestMother(models.Model):
    title = models.CharField(max_length=255)

    def __str__(self):
        return self.title

class Question(models.Model):
    question_text = models.TextField()
    answer_a = models.TextField()
    answer_b = models.TextField()
    answer_c = models.TextField()
    answer_d = models.TextField()

    mother = models.ForeignKey(TestMother, on_delete=models.CASCADE)

    def __str__(self):
        return self.question_text
