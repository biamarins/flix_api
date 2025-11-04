from rest_framework import permissions


class GlobalDefaultPermission(permissions.BasePermission):

    def has_permission(self, request, view):

        model_name = view.queryset.model._meta.model_name
        app = view.queryset.model._meta.app_label
        method = request.method
        action = self.__get_permission_action(method)

        if not action:
            return False

        return request.user.has_perm(f'{app}.{action}_{model_name}')

    def __get_permission_action(self, method):

        methods_actions = {
            'GET': 'view',
            'OPTIONS': 'view',
            'HEAD': 'view',
            'POST': 'add',
            'PATCH': 'change',
            'PUT': 'change',
            'DELETE': 'delete',
        }

        if method not in methods_actions:
            return None

        return methods_actions.get(method, '')
