from sqladmin import ModelView
from mysite.database.models import (
    UserProfile,
    RefreshToken,
    Category,
    SubCategory,
    Product,
    ProductImage,
    Review,
)


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [
        UserProfile.id,
        UserProfile.first_name,
        UserProfile.last_name,
        UserProfile.user_name,
        UserProfile.email,
        UserProfile.status,
        UserProfile.data_registered,
    ]


class CategoryAdmin(ModelView, model=Category):
    column_list = [
        Category.id,
        Category.category_name,
        Category.category_image,
    ]


class SubCategoryAdmin(ModelView, model=SubCategory):
    column_list = [
        SubCategory.id,
        SubCategory.sub_category_name,
        SubCategory.category_id,
    ]


class ProductAdmin(ModelView, model=Product):
    column_list = [
        Product.id,
        Product.product_name,
        Product.price,
        Product.article_number,
        Product.product_type,
        Product.subcategory_id,
        Product.created_date,
    ]


class ProductImageAdmin(ModelView, model=ProductImage):
    column_list = [
        ProductImage.id,
        ProductImage.product_id,
        ProductImage.image,
    ]


class ReviewAdmin(ModelView, model=Review):
    column_list = [
        Review.id,
        Review.user_id,
        Review.product_id,
        Review.stars,
        Review.created_date,
        Review.text,
    ]


class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [
        RefreshToken.id,
        RefreshToken.user_id,
        RefreshToken.created_date,
        RefreshToken.token,
    ]
