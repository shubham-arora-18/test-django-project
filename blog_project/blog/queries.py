# Create a new file: blog/queries.py
# This will contain examples of various ORM queries

from django.db.models import Q, F, Count, Avg, Max, Min
from django.contrib.auth.models import User
from .models import Post, Category, Tag, Comment, UserProfile


# ============================================================================
# BASIC QUERIES
# ============================================================================

def basic_queries():
    """Basic ORM query examples"""

    # Get all published posts
    published_posts = Post.objects.filter(status='published')

    # Get single post by slug
    # post = Post.objects.get(slug='my-first-post')

    # Get or create
    category, created = Category.objects.get_or_create(
        name='Technology',
        defaults={'description': 'Tech posts'}
    )

    # Filter with multiple conditions
    recent_tech_posts = Post.objects.filter(
        category__name='Technology',
        status='published',
        created_at__gte='2024-01-01'
    )

    # return published_posts, post, category, recent_tech_posts
    return published_posts, category, recent_tech_posts


# ============================================================================
# COMPLEX QUERIES WITH Q OBJECTS
# ============================================================================

def complex_queries():
    """Complex queries using Q objects for OR/AND logic"""

    # OR query: Posts that are either published OR by specific author
    posts = Post.objects.filter(
        Q(status='published') | Q(author__username='admin')
    )

    # Complex AND/OR: Published posts in Technology OR by admin user
    complex_posts = Post.objects.filter(
        Q(status='published') &
        (Q(category__name='Technology') | Q(author__username='admin'))
    )

    # NOT query: All posts except drafts
    not_drafts = Post.objects.filter(~Q(status='draft'))

    return posts, complex_posts, not_drafts


# ============================================================================
# RELATIONSHIP QUERIES
# ============================================================================

def relationship_queries():
    """Queries across relationships"""

    # Posts by users with profiles
    posts_with_profiles = Post.objects.filter(author__profile__isnull=False)

    # Posts with specific tags
    django_posts = Post.objects.filter(tags__name='Django')

    # Posts with comments
    posts_with_comments = Post.objects.filter(comments__isnull=False).distinct()

    # Users who have written posts in Technology category
    tech_authors = User.objects.filter(posts__category__name='Technology').distinct()

    # Comments on published posts
    published_comments = Comment.objects.filter(post__status='published')

    return posts_with_profiles, django_posts, posts_with_comments, tech_authors


# ============================================================================
# AGGREGATION QUERIES
# ============================================================================

def aggregation_queries():
    """Aggregation and annotation examples"""

    # Count posts per category
    categories_with_counts = Category.objects.annotate(
        post_count=Count('post')
    )

    # Users with their post counts
    users_with_post_counts = User.objects.annotate(
        total_posts=Count('posts'),
        published_posts=Count('posts', filter=Q(posts__status='published'))
    )

    # Posts with comment counts
    posts_with_comment_counts = Post.objects.annotate(
        comment_count=Count('comments')
    )

    # Statistics
    post_stats = Post.objects.aggregate(
        total_posts=Count('id'),
        avg_comments=Avg('comments__id'),
        latest_post=Max('created_at'),
        oldest_post=Min('created_at')
    )

    return categories_with_counts, users_with_post_counts, post_stats


# ============================================================================
# F EXPRESSIONS FOR DATABASE-LEVEL OPERATIONS
# ============================================================================

def f_expression_examples():
    """F expressions for database operations"""

    # Add a views field to Post model first:
    # views = models.PositiveIntegerField(default=0)

    # Increment views count (database-level operation)
    Post.objects.filter(slug='my-first-post').update(
        views=F('views') + 1
    )

    # Compare fields: Posts where title length > content length
    posts = Post.objects.filter(
        title__length__gt=F('content__length')
    )

    return posts


# ============================================================================
# OPTIMIZATION QUERIES
# ============================================================================

def optimization_queries():
    """Query optimization examples"""

    # select_related for ForeignKey (single query)
    posts_with_authors = Post.objects.select_related('author', 'category')

    # prefetch_related for ManyToMany and reverse ForeignKey
    posts_with_tags_comments = Post.objects.prefetch_related('tags', 'comments')

    # Combined optimization
    optimized_posts = Post.objects.select_related(
        'author', 'category'
    ).prefetch_related(
        'tags', 'comments__author'
    )

    return optimized_posts
