from django.db import models

class Equipment(models.Model):
    """
    Equipment available in rooms (projector, computers, etc.)
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    quantity_total = models.IntegerField(default=1, help_text="Total quantity available")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Equipment"
        verbose_name_plural = "Equipment"
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} (Qty: {self.quantity_total})"