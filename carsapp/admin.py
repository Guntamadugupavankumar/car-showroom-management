from django.contrib import admin
from .models import company,products,productinteriorimgs,productexteriorimgs

# Register your models here.
admin.site.register(company)
admin.site.register(products)
admin.site.register(productinteriorimgs)
admin.site.register(productexteriorimgs)