
{
    'name': "cattels",

    'summary': "cattels summary",
    'description': """
Long description of module's purpose
    """,
    'author': "My Company",
    'website': "https://www.yourcompany.com",
    'category': 'Uncategorized',
    'version': '0.1',
    'depends': ['base', 'mail','stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/base_menu.xml',
        'views/cattle_feed_log_views.xml',
        'views/cattle_feed_type_views.xml',
        'views/cattle_batch_views.xml',
        'views/cattle_feed_mix_type_views.xml',
        'views/cattle_mix_views.xml',
        'report/cattles_report.xml'

    ],
}

