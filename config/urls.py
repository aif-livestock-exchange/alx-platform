"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

admin.site.site_header = 'AIF Livestock Exchange'
admin.site.site_title = 'ALX Command Center'
admin.site.index_title = 'Sales and Network Operations'

from django.views.generic import TemplateView
urlpatterns.insert(0, path('', TemplateView.as_view(template_name='marketplace/alx_home.html'), name='alx_home'))

from marketplace.registration import register_farm
urlpatterns.insert(0, path('register-farm/', register_farm, name='register_farm'))

from marketplace.buyer_portal import buyer_request
urlpatterns.insert(0, path('buyer-request/', buyer_request, name='alx_buyer_request'))

from django.urls import path
from marketplace.market_intelligence import market_intelligence
urlpatterns += [path("market-intelligence/", market_intelligence)]

from django.urls import path
from marketplace.profitability import profitability_calculator
urlpatterns += [path("profitability/", profitability_calculator)]

from marketplace.price_index import livestock_price_index
from django.urls import path
urlpatterns += [path("price-index/", livestock_price_index)]

from django.urls import path as alx_path
from marketplace.alx_price_report import report_price
urlpatterns = [*urlpatterns, alx_path('report-price/', report_price, name='alx_report_price')]


from django.urls import path as alx_market_path
from marketplace.livestock_marketplace import livestock_marketplace
urlpatterns = [*urlpatterns, alx_market_path(
    "livestock-marketplace/",
    livestock_marketplace,
    name="alx_livestock_marketplace"
)]


from django.urls import path as alx_photo_path
from marketplace.listing_photos import listing_photo
urlpatterns = [*urlpatterns, alx_photo_path(
    "listing-photo/<int:pk>/",
    listing_photo,
    name="alx_listing_photo"
)]


from django.urls import path as alx_enquiry_path
from marketplace.listing_enquiries import listing_enquiry
urlpatterns = [*urlpatterns, alx_enquiry_path(
    "listing-enquiry/<int:pk>/",
    listing_enquiry,
    name="alx_listing_enquiry"
)]


from django.urls import path as alx_dashboard_path
from marketplace.management_dashboard import management_dashboard

urlpatterns = [*urlpatterns, alx_dashboard_path(
    "management-dashboard/",
    management_dashboard,
    name="alx_management_dashboard"
)]


from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path as account_path
from marketplace.alx_accounts import signup, account_dashboard

urlpatterns = [*urlpatterns,
    account_path(
        "account/register/", signup, name="alx_register"
    ),
    account_path(
        "account/login/",
        LoginView.as_view(
            template_name="marketplace/account_access.html",
            extra_context={"heading": "Sign In to ALX"},
            next_page="/account/dashboard/"
        ),
        name="alx_login"
    ),
    account_path(
        "account/dashboard/", account_dashboard,
        name="alx_account_dashboard"
    ),
    account_path(
        "account/logout/",
        LogoutView.as_view(next_page="/"),
        name="alx_logout"
    )
]


from django.urls import path as alx_news_path
from marketplace.alx_news import news_centre, news_article

urlpatterns = [*urlpatterns,
    alx_news_path("news/", news_centre, name="alx_news"),
    alx_news_path("news/<slug:slug>/", news_article, name="alx_news_article")
]


from marketplace.alx_news import news_cover

urlpatterns = [*urlpatterns, alx_news_path(
    "news-cover/<int:pk>/",
    news_cover,
    name="alx_news_cover"
)]


from django.urls import path
from marketplace.alx_alerts import market_alerts

urlpatterns.insert(0, path(
    "market-alerts/",
    market_alerts,
    name="alx_market_alerts"
))


from marketplace.alx_management import market_oversight
from django.urls import path

urlpatterns.insert(0, path(
    "management/market-oversight/",
    market_oversight,
    name="alx_market_oversight"
))


from marketplace.alx_verification_views import (
    request_verification,
    confirm_verification,
)

urlpatterns += [
    path(
        "account/verify-email/",
        request_verification,
        name="alx_request_verification"
    ),
    path(
        "account/verify-email/<str:token>/",
        confirm_verification,
        name="alx_verify_email"
    ),
]


from marketplace.alx_accounts import register_account, ALXLoginView

urlpatterns += [
    path("account/register/", register_account,
         name="alx_account_register"),
    path("account/login/", ALXLoginView.as_view(),
         name="alx_account_login"),
]

# ALX membership logout
from django.contrib.auth.views import LogoutView
from django.urls import path

urlpatterns = [
    path(
        "account/logout/",
        LogoutView.as_view(next_page="/account/login/"),
        name="alx_account_logout",
    ),
] + list(urlpatterns)

from django.urls import path as partnership_path, include as partnership_include
urlpatterns = [*urlpatterns, partnership_path("partnerships/", partnership_include("alx_partnerships.urls"))]

# ALX INTELLIGENCE CENTRE V3
from marketplace.alx_intelligence import intelligence_centre

urlpatterns = [
    path("market-intelligence/", intelligence_centre,
         name="alx_intelligence_centre"),
    path("news-analysis/", intelligence_centre,
         name="alx_news_analysis"),
    path("market-intelligence-classic/", market_intelligence,
         name="alx_intelligence_classic"),
] + [
    pattern for pattern in urlpatterns
    if str(pattern.pattern) != "market-intelligence/"
]

# ALX PUBLIC FARM NETWORK
from marketplace.alx_farm_network_public import farm_network

urlpatterns += [
    path("farm-network/", farm_network,
         name="alx_public_farm_network"),
]

from django.urls import path
from marketplace.alx_analytics_views import market_analytics_api

urlpatterns += [
    path(
        "api/market-analytics/",
        market_analytics_api,
        name="market_analytics_api"
    ),
]

from django.urls import path
from marketplace.alx_matching_views import buyer_matches_api

urlpatterns += [
    path(
        "api/buyer-matches/<int:pk>/",
        buyer_matches_api,
        name="alx_buyer_matches"
    ),
]

from marketplace.alx_news_engine_views import newsroom_analytics_api

urlpatterns += [
    path(
        "api/newsroom-analytics/",
        newsroom_analytics_api,
        name="alx_newsroom_analytics"
    ),
]

from marketplace.alx_news_review import newsroom_review_api

urlpatterns += [
    path(
        "api/newsroom-review/",
        newsroom_review_api,
        name="alx_newsroom_review"
    ),
]

from django.urls import path
from marketplace.alx_search_views import marketplace_search_api

urlpatterns += [
    path(
        "api/marketplace-search/",
        marketplace_search_api,
        name="alx_marketplace_search"
    ),
]

from django.urls import path
from marketplace.alx_procurement_views import buyer_procurement_api

urlpatterns += [
    path(
        "api/my-procurement/",
        buyer_procurement_api,
        name="alx_buyer_procurement"
    ),
]

from marketplace.alx_notification_views import (
    notification_api,
    notification_read
)

urlpatterns += [
    path("api/notifications/", notification_api,
         name="alx_notifications"),

    path("api/notifications/<int:pk>/read/", notification_read,
         name="alx_notification_read"),
]

from django.urls import path
from marketplace.alx_executive_views import executive_analytics_api

urlpatterns += [
    path(
        "api/executive-analytics/",
        executive_analytics_api,
        name="alx_executive_analytics"
    ),
]

from marketplace.alx_farm_directory import verified_farm_directory

urlpatterns += [
    path("verified-farms/", verified_farm_directory, name="alx_verified_farms"),
]

from django.urls import path
from marketplace.alx_notifications import account_notifications

urlpatterns += [
    path(
        "api/my-notifications/",
        account_notifications,
        name="alx_account_notifications"
    ),
]

from django.urls import path
from marketplace.alx_management_summary import management_summary

urlpatterns += [
    path(
        "api/management-summary/",
        management_summary,
        name="alx_management_summary"
    ),
]

from django.urls import path
from investments.views import investor_dashboard

urlpatterns += [
    path(
        "api/my-investments/",
        investor_dashboard,
        name="alx_investor_dashboard"
    ),
]
