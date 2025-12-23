from django.contrib import admin

from account.models import CustomUser
from market.market_models.customer import Customer
from market.market_models.seller import Seller

admin.site.register(CustomUser)