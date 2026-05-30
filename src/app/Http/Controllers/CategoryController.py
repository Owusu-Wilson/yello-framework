from src.framework.http.controller import Controller
from src.app.Domain.Categories.Models.Category import Category
from src.app.Http.Resources.CategoryResource import CategoryResource

class CategoryController(Controller):
    def index(self, request):
        categories = Category.objects.all()
        return CategoryResource.collection(categories)
