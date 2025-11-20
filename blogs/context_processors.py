from .models import Category,ListTypes,PropertyCategory

def get_categories(request):
    categories=Category.objects.all()
    return dict(categories=categories)


def get_lists(request):
    list_types=ListTypes.objects.all()
    return dict(ltypes=list_types)

def get_property_categories(request):
    property_categories=PropertyCategory.objects.all()
    return dict(property_categories=property_categories)

