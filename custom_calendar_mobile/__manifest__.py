{
    "name": "Calendario Mobile Appuntamenti",
    "version": "18.0.1.0.0",
    "category": "Productivity/Calendar",
    "summary": "Layout mobile per appuntamenti con cliente e recapiti",
    "depends": ["calendar"],
    "data": ["views/calendar_event_views.xml"],
    "assets": {
        "web.assets_backend": [
            "custom_calendar_mobile/static/src/css/calendar_mobile.css",
            "custom_calendar_mobile/static/src/xml/calendar_event_templates.xml",
        ],
    },
    "license": "LGPL-3",
    "installable": True,
    "application": False,
}
