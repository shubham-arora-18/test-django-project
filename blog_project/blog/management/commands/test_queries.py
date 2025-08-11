from django.core.management.base import BaseCommand
from ...queries import basic_queries, complex_queries, relationship_queries, \
    aggregation_queries


class Command(BaseCommand):
    help = 'Test ORM queries'

    def handle(self, *args, **options):
        self.stdout.write('Testing basic queries...')
        print(basic_queries())

        # self.stdout.write('Testing complex queries...')
        # complex_queries()
        #
        # self.stdout.write('Testing relationship queries...')
        # relationship_queries()
        #
        # self.stdout.write('Testing aggregation queries...')
        # categories_with_counts, users_with_post_counts, post_stats = aggregation_queries()
        #
        # # Print some results
        # for category in categories_with_counts:
        #     self.stdout.write(f'{category.name}: {category.post_count} posts')
        #
        # self.stdout.write(f'Post statistics: {post_stats}')

        self.stdout.write(self.style.SUCCESS('All queries executed successfully!'))
