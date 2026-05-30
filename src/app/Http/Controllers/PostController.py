from src.framework.http.controller import Controller
from src.app.Domain.Posts.Models.Post import Post
from src.app.Http.Resources.PostResource import PostResource
from django.shortcuts import get_object_or_404
from src.app.Http.Requests.StorePostRequest import StorePostRequest

class PostController(Controller):
    def index(self, request):
        from django.core.paginator import Paginator
        
        query = Post.objects.all().select_related('author', 'category').order_by('-created_at')
        
        # Simple search
        search = request.GET.get('search')
        if search:
            query = query.filter(title__icontains=search) | query.filter(content__icontains=search)
        
        # Category filtering
        category_slug = request.GET.get('category')
        if category_slug:
            query = query.filter(category__slug=category_slug)
            
        per_page = request.GET.get('per_page', 10)
        page_number = request.GET.get('page', 1)
        
        paginator = Paginator(query, per_page)
        page_obj = paginator.get_page(page_number)
        
        return PostResource.collection(page_obj)

    def show(self, request, id):
        post = get_object_or_404(Post, id=id)
        return PostResource(post).resolve()

    def store(self, request, post_request: StorePostRequest):
        data = post_request.validated()

        post = Post.objects.create(
            title=data['title'],
            content=data['content'],
            author=request.user if request.user.is_authenticated else None
        )

        return PostResource(post).resolve()

    def update(self, request, post_request: StorePostRequest, id):
        post = get_object_or_404(Post, id=id)
        self.authorize('update', post)
        
        data = post_request.validated()

        post.title = data['title']
        post.content = data['content']
        post.save()

        return PostResource(post).resolve()

    def destroy(self, request, id):
        post = get_object_or_404(Post, id=id)
        self.authorize('delete', post)
        post.delete()
        return {'message': 'Post deleted successfully'}
