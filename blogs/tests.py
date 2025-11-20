from django.test import TestCase
from django.contrib.auth.models import User
from .models import (
    Category, Blog, Comment, ContactInfo,
    ExclusiveLayout, ListTypes, Listings, ListingImage,
    PropertyCategory, Property, PropertyImage
)


class CategoryModelTest(TestCase):
    def test_category_creation(self):
        category = Category.objects.create(category_name="Tech")
        self.assertEqual(str(category), "Tech")


class BlogModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="john", password="password")
        self.category = Category.objects.create(category_name="Lifestyle")

    def test_blog_creation(self):
        blog = Blog.objects.create(
            title="My First Blog",
            category=self.category,
            author=self.user,
            featured_image="uploads/2025/04/15/sample.jpg",
            short_description="Short summary",
            blog_body="Full blog content",
            status=1,
            is_featured=True,
        )
        blog.slug = "my-first-blog"
        blog.save()
        self.assertEqual(str(blog), "My First Blog")
        self.assertTrue(blog.is_featured)


class CommentModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="alice", password="pass")
        self.category = Category.objects.create(category_name="Tech")
        self.blog = Blog.objects.create(
            title="Tech Trends",
            category=self.category,
            author=self.user,
            featured_image="uploads/sample.jpg",
            short_description="Short description",
            blog_body="Full text",
            status=1,
        )

    def test_comment_creation(self):
        comment = Comment.objects.create(user=self.user, blog=self.blog, comment="Nice article!")
        self.assertEqual(str(comment), "Nice article!")


class ContactInfoModelTest(TestCase):
    def test_contact_creation(self):
        contact = ContactInfo.objects.create(
            name="John Doe", ph_no=1234567890, email="john@example.com", info="Inquiry details"
        )
        self.assertEqual(str(contact), "John Doe")


class ExclusiveLayoutModelTest(TestCase):
    def test_exclusive_layout_creation(self):
        layout = ExclusiveLayout.objects.create(
            name="Luxury Villas",
            photo="uploads/sample.jpg",
            short_description="Short desc",
            full_details="Full details"
        )
        self.assertEqual(str(layout), "Luxury Villas")


class ListTypesModelTest(TestCase):
    def test_list_type_creation(self):
        list_type = ListTypes.objects.create(name="Rental")
        self.assertEqual(str(list_type), "Rental")


class ListingsModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="bob", password="test")
        self.list_type = ListTypes.objects.create(name="Sale")

    def test_listing_creation(self):
        listing = Listings.objects.create(
            title="2BHK Apartment",
            author=self.user,
            list_name=self.list_type,
            full_description="Well furnished apartment"
        )
        self.assertEqual(str(listing), "2BHK Apartment")


class ListingImageModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="jane", password="secret")
        self.list_type = ListTypes.objects.create(name="Commercial")
        self.listing = Listings.objects.create(
            title="Office Space", author=self.user, list_name=self.list_type, full_description="Great location"
        )

    def test_listing_image_creation(self):
        image = ListingImage.objects.create(listing=self.listing, image="listing_images/office.jpg")
        self.assertEqual(str(image), "Image for Office Space")


class PropertyCategoryModelTest(TestCase):
    def test_property_category_creation(self):
        category = PropertyCategory.objects.create(name="Plots")
        self.assertEqual(str(category), "Plots")
        self.assertEqual(category.slug, "plots")


class PropertyModelTest(TestCase):
    def setUp(self):
        self.prop_category = PropertyCategory.objects.create(name="Residential")

    def test_property_creation(self):
        prop = Property.objects.create(
            title="Dream House",
            description="Spacious and modern home",
            category=self.prop_category,
            price=5000000.00,
            location="Hyderabad",
            area_size=2400,
            owner_name="Ravi Kumar",
            contact_info="9876543210",
            latitude=17.385044,
            longitude=78.486671
        )
        prop.slug = "dream-house"
        prop.save()
        self.assertEqual(str(prop), "Dream House")


class PropertyImageModelTest(TestCase):
    def setUp(self):
        self.category = PropertyCategory.objects.create(name="Commercial")
        self.property = Property.objects.create(
            title="Shop for Sale",
            description="Prime location",
            category=self.category,
            price=1200000.00,
            location="Vijayawada",
            area_size=900,
            owner_name="Suresh",
            contact_info="9988776655"
        )

    def test_property_image_creation(self):
        img = PropertyImage.objects.create(property=self.property, image="property_images/shop.jpg")
        self.assertEqual(str(img), "Image for Shop for Sale")
