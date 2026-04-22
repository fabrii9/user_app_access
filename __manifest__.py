{
    'name': 'Control de Acceso a Módulos por Usuario',
    'version': '16.0.1.0.0',
    'summary': 'Permite seleccionar qué módulos (apps) puede ver cada usuario',
    'description': """
        Agrega una pestaña en el formulario de usuario donde el administrador puede
        seleccionar qué aplicaciones (menús raíz) puede ver ese usuario.
        Si la restricción está activada y no se selecciona ninguna app, el usuario
        no verá ninguna aplicación.
    """,
    'author': '',
    'category': 'Technical',
    'depends': ['base'],
    'data': [
        'views/res_users_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
