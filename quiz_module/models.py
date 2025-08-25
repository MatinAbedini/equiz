from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.translation import gettext_lazy as _
from django.db import models

from account_module.models import Account
from uuid import uuid4

# Create your models here.

class Quiz(models.Model):
    title = models.CharField(verbose_name=_("title"), max_length=75, blank=False, null=False)
    creation_date = models.DateTimeField(verbose_name=_("creation date"), auto_now_add=True, db_index=True)
    modify_date = models.DateTimeField(verbose_name=_("modify date"), auto_now=True, db_index=True)
    is_delete = models.BooleanField(verbose_name=_("is / is'nt deleted"), default=False, db_index=True)
    uuid = models.UUIDField(verbose_name=_("uuid"), primary_key=False, default=uuid4, editable=False, db_index=True)

    created_by = models.ManyToManyField(
        "account_module.Account",
        related_name="created_quizzes",
        verbose_name=_("created by"),
        db_index=True
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _("Quiz")
        verbose_name_plural = _("Quizzes")


class Question(models.Model):
    question = models.TextField(verbose_name=_("question"), max_length=150, blank=False, null=False)
    first_answer = models.CharField(verbose_name=_("first answer"), max_length=25, blank=False, null=False)
    seconde_answer = models.CharField(verbose_name=_("seconde answer"), max_length=25, blank=False, null=False)
    third_answer = models.CharField(verbose_name=_("third answer"), max_length=25, blank=False, null=False)
    fourth_answer = models.CharField(verbose_name=_("fourth answer"), max_length=25, blank=False, null=False)

    correct_answer = models.IntegerField(
        verbose_name=_("correct answer"),
        default=1,
        db_index=True,
        choices=(
            (1, _("A")),
            (2, _("B")),
            (3, _("C")),
            (4, _("D")),
        ),
        validators=(MinValueValidator(1), MaxValueValidator(4))
    )

    quiz = models.ForeignKey(
        Quiz,
        related_name="questions",
        verbose_name=_("for quiz"),
        on_delete=models.CASCADE,
        null=True,
        db_index=True
    )

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = _("Quiz questions")
        verbose_name_plural = _("Quizzes questions")
