from django.db import models


class Region(models.Model):
    name = models.CharField(max_length=255, unique=True)
    avg_salary = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.name


class Applicant(models.Model):
    full_name = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    email = models.CharField(max_length=255, blank=True, null=True)
    birthday = models.DateField(blank=True, null=True)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)

    def __str__(self):
        return self.full_name or f"Applicant {self.id}"


class CV(models.Model):
    text = models.TextField(blank=True, null=True)
    source = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    # поле text_tsv – генерируемое БД, в Django можно не описывать

    def __str__(self):
        return f"CV {self.id}"


class Resume(models.Model):
    vacancy = models.CharField(max_length=255, blank=True, null=True)
    salary = models.IntegerField(blank=True, null=True)
    additional_info = models.CharField(max_length=255, blank=True, null=True)
    applicant = models.ForeignKey(Applicant, on_delete=models.CASCADE)
    cv = models.ForeignKey(CV, on_delete=models.CASCADE)

    def __str__(self):
        return f"Resume {self.id} ({self.vacancy})"


class Skill(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class ResumeSkill(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("resume", "skill")


class Experience(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    company = models.CharField(max_length=255, blank=True, null=True)
    position = models.CharField(max_length=255, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    category = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.company} – {self.position}"


class Education(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    institution = models.CharField(max_length=255, blank=True, null=True)
    major = models.CharField(max_length=255, blank=True, null=True)
    level = models.CharField(max_length=255, blank=True, null=True)
    start_year = models.DateField(blank=True, null=True)
    end_year = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.institution} ({self.level})"


class Vacancy(models.Model):
    name = models.CharField(max_length=255)
    status = models.CharField(max_length=255, blank=True, null=True)
    category = models.CharField(max_length=255, blank=True, null=True)
    salary = models.IntegerField(blank=True, null=True)
    opened_at = models.DateField(blank=True, null=True)
    closed_at = models.DateField(blank=True, null=True)
    deadline = models.DateField(blank=True, null=True)
    region = models.ForeignKey(Region, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.name


class ResumeToVacancy(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("resume", "vacancy")


class SkillToVacancy(models.Model):
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("skill", "vacancy")


class Progress(models.Model):
    resume_to_vacancy = models.ForeignKey(ResumeToVacancy, on_delete=models.CASCADE)
    stage = models.CharField(max_length=255, blank=True, null=True)
    stage_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.stage} ({self.stage_date})"