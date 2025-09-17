from rest_framework.response import Response as DRFResponse

class Response(DRFResponse):
    def __init__(self, data=None, status=None, template_name=None, headers=None, exception=False, content_type=None):
        response_status = status or 200  # default to 200 only if not provided
        if data is None:
            data = {}

        settings = {
            "success": data.get("success", 0),
            "message": data.get("message", None),
            "status": response_status
        }

        for key in ['count', 'rows_per_page', 'page', 'next_page', 'prev_page', 'per_page']:
            if key in data:
                settings[key] = data.pop(key)

        data.pop('message', None)
        data.pop('success', None)

        data["settings"] = settings

        super().__init__(data, status=response_status, template_name=template_name, headers=headers,
                         exception=exception, content_type=content_type)