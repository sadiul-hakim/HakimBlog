from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


######### Development section ##########
X_FRAME_OPTIONS = "SAMEORIGIN"
# Production security settings
DEBUG = True

# Generate a strong secret key
SECRET_KEY = "Zn6+fTl5TQMzZT+yxcRDCNk5GC84filkWr+HE6CjRBs="

######### Development section ###########

######### Deploy section ###########

# Production security settings
# DEBUG = False

# # Generate a strong secret key
# SECRET_KEY = "Zn6+fTl5TQMzZT+yxcRDCNk5GC84filkWr+HE6CjRBs="

# # HTTPS settings
# SECURE_SSL_REDIRECT = True

# SECURE_HSTS_SECONDS = 31536000  # 1 year
# SECURE_HSTS_INCLUDE_SUBDOMAINS = True
# # Enable preload only if you understand its implications
# # SECURE_HSTS_PRELOAD = True

# # Secure cookies
# SESSION_COOKIE_SECURE = True
# CSRF_COOKIE_SECURE = True

# # Prevent clickjacking
# X_FRAME_OPTIONS = "DENY"

######### Deploy section ends ###########


ALLOWED_HOSTS = ["*"]

INTERNAL_IPS = [
    "127.0.0.1",
]

# Application definition

INSTALLED_APPS = [
    "jazzmin",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "debug_toolbar",
    "django_ckeditor_5",
    "mamood_django_admin_log_viewer",
    "django_select2",
    "crispy_forms",
    "crispy_bootstrap5",
    "auditlog",
    "blog",
    "core",
    "security",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "blog.middleware.TrafficTrackingMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "debug_toolbar.middleware.DebugToolbarMiddleware",
    "auditlog.middleware.AuditlogMiddleware",
]

CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"
ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "blog.context_processors.get_categories",
                "blog.context_processors.get_dashboard_home_data",
                "core.context_processors.get_settings",
                "core.context_processors.get_links",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

customColorPalette = [
    {"color": "hsl(4, 90%, 58%)", "label": "Red"},
    {"color": "hsl(340, 82%, 52%)", "label": "Pink"},
    {"color": "hsl(291, 64%, 42%)", "label": "Purple"},
    {"color": "hsl(262, 52%, 47%)", "label": "Deep Purple"},
    {"color": "hsl(231, 48%, 48%)", "label": "Indigo"},
    {"color": "hsl(207, 90%, 54%)", "label": "Blue"},
]

CKEDITOR_5_CONFIGS = {
    "default": {
        "toolbar": {
            "items": [
                "heading",
                "|",
                "fontSize",
                "fontFamily",
                "fontColor",
                "fontBackgroundColor",
                "highlight",
                "|",
                "bold",
                "italic",
                "underline",
                "strikethrough",
                "subscript",
                "superscript",
                "code",
                "removeFormat",
                "|",
                "alignment",
                "|",
                "bulletedList",
                "numberedList",
                "todoList",
                "outdent",
                "indent",
                "|",
                "link",
                "blockQuote",
                "insertTable",
                "codeBlock",
                "horizontalLine",
                "specialCharacters",
                "imageUpload",
                "|",
                "undo",
                "redo",
            ],
            "shouldNotGroupWhenFull": True,
        },
        "image": {
            "toolbar": [
                "imageTextAlternative",
                "|",
                "imageStyle:alignLeft",
                "imageStyle:alignRight",
                "imageStyle:alignCenter",
                "imageStyle:side",
                "|",
            ],
            "styles": [
                "full",
                "side",
                "alignLeft",
                "alignRight",
                "alignCenter",
            ],
        },
        "table": {
            "contentToolbar": [
                "tableColumn",
                "tableRow",
                "mergeTableCells",
                "tableProperties",
                "tableCellProperties",
            ],
            "tableProperties": {
                "borderColors": customColorPalette,
                "backgroundColors": customColorPalette,
            },
            "tableCellProperties": {
                "borderColors": customColorPalette,
                "backgroundColors": customColorPalette,
            },
        },
        "heading": {
            "options": [
                {
                    "model": "paragraph",
                    "title": "Paragraph",
                    "class": "ck-heading_paragraph",
                },
                {
                    "model": "heading1",
                    "view": "h1",
                    "title": "Heading 1",
                    "class": "ck-heading_heading1",
                },
                {
                    "model": "heading2",
                    "view": "h2",
                    "title": "Heading 2",
                    "class": "ck-heading_heading2",
                },
                {
                    "model": "heading3",
                    "view": "h3",
                    "title": "Heading 3",
                    "class": "ck-heading_heading3",
                },
            ]
        },
    }
}
CKEDITOR_5_FILE_UPLOAD_PERMISSION = "staff"

JAZZMIN_SETTINGS = {
    "site_title": "Hakim Blog",
    "site_header": "Hakim Blog",
    "site_brand": "Hakim Blog",
    "welcome_sign": "Welcome to Hakim Blog Dashboard",
    "order_with_respect_to": [],
    "custom_css": "css/jazzmin-custom.css",
    # "site_icon": "images/fav.png",
    # "site_logo": "images/logo.png",
    # "login_logo": "images/login_logo.png",
    "show_theme_chooser": True,
    "language_chooser": False,
    "topmenu_links": [
        {
            "name": "Website",
            "url": "home",
            "permissions": ["auth.view_user"],
            "icon": "fas fa-file-alt",
        },
        {
            "name": "Settings",
            "url": "admin:core_setting_changeList",
            "permissions": ["auth.view_user"],
            "icon": "",
        },
        {
            "name": "Logs",
            "url": "/admin/logs/",
            "permissions": ["auth.view_user"],
            "icon": "fas fa-file-alt",
        },
    ],
    "icons": {
        # Audit log
        "auditlog": "fas fa-history",
        "auditlog.logentry": "fas fa-clipboard-list",
        # Authentication and Authorization
        "auth": "fas fa-shield-alt",
        "auth.user": "fas fa-user",
        "auth.group": "fas fa-users",
        # Blog
        "blog": "fas fa-blog",
        "blog.blog": "fas fa-newspaper",
        "blog.category": "fas fa-folder-open",
        "blog.comment": "fas fa-comments",
        "blog.pageview": "fa fa-line-chart",
        # Core
        "core": "fas fa-cogs",
        "core.navigationlink": "fas fa-link",
        "core.setting": "fas fa-sliders-h",
    },
    # Fallback for any model without an icon
    "default_icon_parents": "fas fa-folder",
    "default_icon_children": "far fa-circle",
    "changeform_format": "horizontal_tabs",
    "show_ui_builder": False,
    "related_modal_active": True,
    "copyright": "Sadi ul Hakim",
    "search_model": ["blog.Blog", "blog.Comment", "auditlog.LogEntry"],
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-dark",
    "accent": "accent-primary",
    "navbar": "navbar-white navbar-light",
    "no_navbar_border": False,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
    "sidebar": "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "sandstone",
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success",
    },
}

# Cache configuration for django-select2 and general caching
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "hakim-blog-default-cache",
    },
    "select2": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "hakim-blog-select2-cache",
    },
}
SELECT2_CACHE_BACKEND = "select2"

# WhiteNoise compressed static file storage
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}

# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = "en-us"

TIME_ZONE = "Asia/Dhaka"

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [
    BASE_DIR / "static",
]

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


LOG_VIEWER_FILES = ["app.log", "error.log"]  # add your actual log file names
LOG_VIEWER_FILES_DIR = BASE_DIR / "logs"  # path to your logs folder
LOG_VIEWER_PAGE_LENGTH = 100

LOG_VIEWER_FORMATS = {
    "bracket_timestamp": {
        "pattern": r"^\[(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3})\]\s+(?P<level>\w+)\s+(?P<module>\S+)\s+\S+:\d+\s+-\s+(?P<message>.*)$",
        "timestamp_format": "%Y-%m-%d %H:%M:%S,%f",
        "description": "Bracketed timestamp, level, module, func:line - message",
    }
}

LOG_VIEWER_FILE_FORMATS = {
    "app.log": "bracket_timestamp",
    "error.log": "bracket_timestamp",
}

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "[{asctime}] {levelname:<8} {name} "
            "{module}.{funcName}:{lineno} - {message}",
            "style": "{",
        },
        "simple": {
            "format": "[{asctime}] {levelname:<8} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "file": {
            "level": "INFO",
            "class": "logging.handlers.RotatingFileHandler",
            "filename": LOG_DIR / "app.log",
            "maxBytes": 5 * 1024 * 1024,  # 5 MB
            "backupCount": 5,
            "formatter": "verbose",
            "delay": True,
        },
        "error_file": {
            "level": "ERROR",
            "class": "logging.handlers.RotatingFileHandler",
            "filename": LOG_DIR / "error.log",
            "maxBytes": 5 * 1024 * 1024,  # 5 MB
            "backupCount": 5,
            "formatter": "verbose",
            "delay": True,
        },
    },
    "root": {
        "handlers": ["file", "error_file"],
        "level": "INFO",
    },
    "loggers": {
        "django": {
            "handlers": ["file"],
            "level": "INFO",
            "propagate": False,
        },
        "django.request": {
            "handlers": ["error_file"],
            "level": "ERROR",
            "propagate": False,
        },
    },
}


LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/auth/login"
