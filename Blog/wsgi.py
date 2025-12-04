import os
import sys

path = '/home/ТВОЙ_ЛОГИН/MyBlog'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'Blog.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
