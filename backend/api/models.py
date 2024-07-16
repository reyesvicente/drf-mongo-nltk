from djongo import models


class ExtractedData(models.Model):
    email = models.EmailField(unique=True)
    nouns = models.JSONField()
    verbs = models.JSONField()
    file = models.FileField(upload_to='uploads/')

    def __str__(self):
        return self.email