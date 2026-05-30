from typing import Any, Dict, List, Union
import json

class JsonResource:
    def __init__(self, resource):
        self.resource = resource

    @classmethod
    def collection(cls, resources: Any) -> Union[List[Dict[str, Any]], Dict[str, Any]]:
        from django.core.paginator import Page, Paginator
        from django.db.models.query import QuerySet

        if isinstance(resources, Page):
            return {
                'data': [cls(r).to_array() for r in resources.object_list],
                'meta': {
                    'current_page': resources.number,
                    'last_page': resources.paginator.num_pages,
                    'per_page': resources.paginator.per_page,
                    'total': resources.paginator.count,
                },
                'links': {
                    'first': 1,
                    'last': resources.paginator.num_pages,
                    'prev': resources.previous_page_number() if resources.has_previous() else None,
                    'next': resources.next_page_number() if resources.has_next() else None,
                }
            }
        
        # If it's a QuerySet but we want to auto-paginate (optional, but let's keep it simple for now)
        # For now, just convert to list if not a Page
        return [cls(r).to_array() for r in resources]

    def to_array(self) -> Dict[str, Any]:
        """
        To be overridden by subclasses.
        """
        if hasattr(self.resource, '__dict__'):
            return self.resource.__dict__
        return self.resource

    def resolve(self) -> Dict[str, Any]:
        return self.to_array()
