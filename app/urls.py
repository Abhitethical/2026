from django.urls import path
from . import views

urlpatterns=[
    path(
        'set-timezone/',
        views.set_timezone,
        name='set_timezone'
    ),
    path('',views.home,name="home"),
    path('register',views.register,name="register"),
    path('login',views.login_page,name="login"),
    path('logout',views.logout_page,name="logout"),
    path('carted',views.cart_paged,name="carted"),
    path('orderstatus/', views.orderstatus, name='orderstatus'), 
    path('fav',views.fav_page,name="fav"),
    path('favviewpage',views.favviewpage,name="favviewpage"),
    path('remove_fav/<str:fid>',views.remove_fav,name="remove_fav"),
    path('remove_cart/<str:cid>',views.remove_cart,name="remove_cart"),
    path('collections',views.collections,name="collections"),
    path('collections/<str:name>',views.collectionsview,name="collections"),
    path('collections/<str:cname>/<str:pname>',views.product_details,name="product_details"),
    path('addtocart',views.add_to_cart,name="addtocart"),
    path('checkouts/', views.checkouts, name='checkoutview'),
    path('order/<int:pk>/', views.order_detail, name='orderdetail'),  
    path('add-review/<int:order_id>/', views.add_review, name='add_review'),
    path("return/<int:order_id>/", views.create_return_request, name="return_request"),
    path('my-returns/',views.customer_return_list,name='customer_return_list'),
    path('return-detail/<int:pk>/',views.return_detail, name='return_detail'),
    path('forgot-password/',views.forgot_password,name='forgot_password'),
    path('reset-password/<str:token>/',views.reset_password,name='reset_password'),






    path("productsearch",views.productsearch, name="productsearch"),
    path("profile",views.profile, name="profile"),
    path("helpcenter",views.helpcenter, name="helpcenter"),
    path("contactus",views.contactus, name="contactus"),
    path("shipping",views.shipping, name="shipping"),
    path("returnpolicy",views.returnpolicy, name="returnpolicy"),
    path("privacypolicy",views.privacypolicy, name="privacypolicy"),
    path("termsconditions",views.termsconditions, name="termsconditions"),
    path("cookiepolicy",views.cookiepolicy, name="cookiepolicy"),











  path('step1/', views.seller_register_step1, name='seller_register_step1'),
  path('step2/<int:seller_id>/', views.seller_register_step2, name='seller_register_step2'),
  path('step3/<int:seller_id>/', views.seller_register_step3, name='seller_register_step3'),
  path('logout/', views.seller_logout, name='seller_logout'),
  path('complete/', views.registration_complete, name='registration_complete'),
  path("seller_dashboard/", views.seller_dashboard, name="seller_dashboard"),
  path("saller_product_list/", views.saller_product_list, name="saller_product_list"),
  path("views.saller_product_add/add/", views.saller_product_add, name="saller_product_add"),
  path('seller/product/edit/<int:pk>/', views.edit_product, name='edit_product'),
  path('seller/product/delete/<int:pk>/', views.delete_product, name='delete_product'),
  path("advertisements/",views.saller_advertisements,name="saller_advertisements"),
  path("advertisements/create/",views.create_advertisement,name="create_advertisement"),
  path("advertisement_payment/<int:id>/",views.advertisement_payment,name="advertisement_payment"),
  path("advertisements/payment-success/<int:id>/",views.payment_success,name="payment_success"),
    path("advertisement/<int:pk>/",views.advertisement_detail,name="advertisement_detail"),

    path("advertisement/<int:pk>/edit/",views.edit_advertisement,name="edit_advertisement"),

    path("advertisement/<int:pk>/delete/",views.delete_advertisement,name="delete_advertisement"),
    path("advertisement/<int:id>/renewal-history/",views.renewal_history,name="renewal_history"),
    path("seller/ad/<int:id>/renewal-history/",views.renewal_detail,name="renewal_detail"),
    path("advertisements/status/<int:id>/",views.advertisement_status,name="advertisement_status"),

  path("saller_customer_orders/", views.saller_customer_orders, name="saller_customer_orders"), 
  path('seller_neworders/', views.seller_neworders, name='seller_neworders'),
  path('seller_order_status/', views.seller_order_status, name='seller_order_status'),
  path('saller_sales_report/', views.saller_sales_report, name='saller_sales_report'),
  path('seller_top_selling_products/',views.seller_top_selling_products,name='seller_top_selling_products'),
  path('saller_low_stock/', views.saller_low_stock, name='saller_low_stock'),
  path('seller/returns/',views.seller_return_list,name='seller_return_list'),
  path('seller_ticket_dashboard/', views.seller_ticket_dashboard, name='seller_ticket_dashboard'),
  path('seller/create/', views.create_ticket, name='create_ticket'),
  path('ticket-success/<str:ticket_number>/', views.ticket_success, name='ticket_success'),
  path("ticket/<int:ticket_id>/", views.ticket_detail,name="ticket_detail"),
  path('search/', views.ticket_search, name='ticket_search'),
  path('ticket/<str:ticket_number>/', views.ticket_detailabcd, name='ticket_detailabcd'),
  path('ticket/<str:ticket_number>/cancel/', views.ticket_cancel, name='ticket_cancel'),
  path('bank-view/', views.seller_bank_view, name='seller_bank_view'),  
  path('bank-details/', views.seller_bank_form, name='seller_bank_form'),  
  path('seller_profile/', views.seller_profile, name='seller_profile'),
  path('orders/<int:pk>/', views.customer_order_detail, name='customerorderdetail'),
  path('orders/', views.order_list, name='orderlist'),
  path('seller/returns/<int:pk>/',views.seller_return_detail,name='seller_return_detail'),



    


  path('seller_login/', views.seller_login, name='seller_login'),
  path('unlock/', views.unlock_username, name='unlock_username'),
  path("seller/forgot-password/",views.seller_forgot_password,name="seller_forgot_password"),
















path('admin-login/', views.admin_login, name='admin_login'),
path("forgot-password/",views.admin_forgot_password,name="admin_forgot_password",),
path( "reset-password/<int:profile_id>/",views.admin_forgot_password_reset,name="admin_forgot_password_reset",),
path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
path("advertisement_dashboard/",views.advertisement_dashboard,name="advertisement_dashboard"),
path('returns/', views.admin_return_list, name='admin_return_list'),
path('returns/<int:id>/', views.admin_return_detail, name='admin_return_detail'),
path('returns/<int:id>/edit/',views.admin_return_edit, name='admin_return_edit'),
path('returns/<int:id>/delete/',views.admin_return_delete,name='admin_return_delete'),
path('admin_unlock_seller/', views.admin_unlock_seller, name='admin_unlock_seller'),
path('admin_saller_tickat_dashboard/', views.admin_saller_tickat_dashboard, name='admin_saller_tickat_dashboard'),
path('ticket/<int:ticket_id>/update/', views.admin_update_ticket, name='admin_update_ticket'),
path('admin_seller_tickets_details/<int:ticket_id>/details/',views.admin_seller_tickets_details,name='admin_seller_tickets_details'),
path("category/", views.category_list, name="category_list"),
path("category/add/", views.category_add, name="category_add"),
path('category/edit/<int:id>/', views.category_edit, name='category_edit'),
path('category/delete/<int:id>/', views.category_delete, name='category_delete'),
path("product/", views.product_list, name="product_list"),
path("product/add/", views.product_add, name="product_add"),
path('saller_product_edit/edit/<int:id>/', views.product_edit, name='saller_product_edit'),
path("product/delete/<int:id>/",views.admin_product_delete,name="admin_product_delete"),
path('admin-orders/', views.admin_order_notifications, name='admin_orders'),
path('low-stock/', views.low_stock_products, name='low_stock'),
path('admin-orders/', views.admin_order_notifications, name='admin_orders'),
path("orders/", views.order_list, name="order_list"),
path("orders/update/<int:id>/", views.update_order_status, name="update_order_status"),
path('sales-report/', views.sales_report, name='sales_report'),
path('user-login-history/', views.user_login_history_view, name='user_login_history'),
path('top_selling_products/', views.top_selling_products, name='top_selling_products'),
path('order_status_chart/', views.order_status_chart, name='order_status_chart'),
path('admin_line_sales/', views.admin_line_sales, name='admin_line_sales'),
path('admin_seller_bank_list/', views.admin_seller_bank_list, name='admin_seller_bank_list'),
path('admin_seller_bank_by_seller/<int:seller_id>/banks/',views.admin_seller_bank_by_seller,name='admin_seller_bank_by_seller'),
path( 'admin_seller_bank_edit/edit/<int:bank_id>/',views.admin_seller_bank_edit,name='admin_seller_bank_edit'),
 path('admin_contoll_seller_details/', views.admin_contoll_seller_details, name='admin_contoll_seller_details'),
path('seller/<int:id>/update_status/', views.admin_seller_update_status, name='admin_seller_update_status'),
path('seller/<int:id>/', views.admin_seller_detail, name='admin_seller_detail'),

]
