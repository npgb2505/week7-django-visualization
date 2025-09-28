# WSGI configuration cho PythonAnywhere
import os
import sys

# Thêm đường dẫn project
path = '/home/yourusername/week7_project'  # Thay 'yourusername' bằng username của bạn
if path not in sys.path:
    sys.path.append(path)

# Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'week7.settings')

# Import Django WSGI application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()