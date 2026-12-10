
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView,
)
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Product, Tag
from shop.forms import ProductForm


class ProductListView(ListView):
    model = Product
    template_name = 'shop/home.html'
    context_object_name = 'products'
    paginate_by = 6

    def get_queryset(self):
        queryset = Product.objects.filter(status='published')

        query = self.request.GET.get('q', '')
        category = self.request.GET.get('category', '')
        tag = self.request.GET.get('tag', '')

        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query)
            )

        if category:
            queryset = queryset.filter(category=category)

        if tag:
            queryset = queryset.filter(tags__id=tag)

        return queryset.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['query'] = self.request.GET.get('q', '')
        context['selected_category'] = self.request.GET.get(
            'category', ''
        )
        context['selected_tag'] = self.request.GET.get('tag', '')
        context['categories'] = Product.CATEGORY_CHOICES
        context['tags'] = Tag.objects.all()

        return context


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'shop/add_product.html'
    success_url = reverse_lazy('home')
    login_url = 'login'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'shop/edit_product.html'
    context_object_name = 'product'
    pk_url_kwarg = 'product_id'
    success_url = reverse_lazy('home')
    login_url = 'login'

    def get_queryset(self):
        return Product.objects.filter(owner=self.request.user)


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'shop/delete_product.html'
    context_object_name = 'product'
    pk_url_kwarg = 'product_id'
    success_url = reverse_lazy('home')
    login_url = 'login'

    def get_queryset(self):
        return Product.objects.filter(owner=self.request.user)


class ProductDetailView(DetailView):
    model = Product
    template_name = 'shop/product_detail.html'
    context_object_name = 'product'

    def get_queryset(self):
        return Product.objects.filter(status='published')

    def get_object(self, queryset=None):
        product = super().get_object(queryset)

        if self.request.user.is_authenticated:
            product.viewed_by_users.add(self.request.user)

        return product
