from typing import Any

from django.http import HttpRequest, HttpResponse, JsonResponse
from graphene_django.views import GraphQLView  # type: ignore
from rest_framework.settings import api_settings


class ThrottledGraphQLView(GraphQLView):
    """GraphQL isn't a DRF view, so it applies the REST API's throttles (if enabled) itself."""

    def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        # DRF imports the classes named in the setting, its stubs type them as strings.
        for throttle in (throttle_class() for throttle_class in api_settings.DEFAULT_THROTTLE_CLASSES):  # pyrefly: ignore[not-callable]
            if not throttle.allow_request(request, self):
                wait = throttle.wait()
                return JsonResponse(
                    {"errors": [{"message": "Request was throttled."}]},
                    status=429,
                    headers={"Retry-After": str(int(wait))} if wait is not None else None,
                )
        return super().dispatch(request, *args, **kwargs)
