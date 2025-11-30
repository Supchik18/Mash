from rest_framework import permissions
from rest_framework import status
from rest_framework.response import Response

class CustomBodyTypePermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method == 'GET':
            return True
        perms_map = {
            'GET': ['manager.view_bodytype'],
            'POST': ['manager.add_bodytype'],
            'PUT': ['manager.change_bodytype'],
            'PATCH': ['manager.change_bodytype'],
            'DELETE': ['manager.delete_bodytype'],
        }

        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)

class CustomManufacturerPermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method == 'GET':
            return True
        perms_map = {
            'GET': ['manager.view_manufacturer'],
            'POST': ['manager.add_manufacturer'],
            'PUT': ['manager.change_manufacturer'],
            'PATCH': ['manager.change_manufacturer'],
            'DELETE': ['manager.delete_manufacturer'],
        }
        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)

class CustomCarPermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method == 'GET':
            return True
        perms_map = {
            'GET': ['manager.view_car'],
            'POST': ['manager.add_car'],
            'PUT': ['manager.change_car'],
            'PATCH': ['manager.change_car'],
            'DELETE': ['manager.delete_car'],
        }
        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)

class CustomCarModelPermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method == 'GET':
            return True
        perms_map = {
            'GET': ['manager.view_carmodel'],
            'POST': ['manager.add_carmodel'],
            'PUT': ['manager.change_carmodel'],
            'PATCH': ['manager.change_carmodel'],
            'DELETE': ['manager.delete_carmodel'],
        }
        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)

class CustomCustomerPermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        perms_map = {
            'GET': ['manager.view_customer'],
            'POST': ['manager.add_customer'],
            'PUT': ['manager.change_customer'],
            'PATCH': ['manager.change_customer'],
            'DELETE': ['manager.delete_customer'],
        }
        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)

class CustomSalePermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method == 'GET':
            return True
        perms_map = {
            'GET': ['manager.view_sale'],
            'POST': ['manager.add_sale'],
            'PUT': ['manager.change_sale'],
            'PATCH': ['manager.change_sale'],
            'DELETE': ['manager.delete_sale'],
        }
        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)

class CustomSaleItemPermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method == 'GET':
            return True
        perms_map = {
            'GET': ['manager.view_saleitem'],
            'POST': ['manager.add_saleitem'],
            'PUT': ['manager.change_saleitem'],
            'PATCH': ['manager.change_saleitem'],
            'DELETE': ['manager.delete_saleitem'],
        }
        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)

class CustomReviewPermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method == 'GET':
            return True
        perms_map = {
            'GET': ['manager.view_review'],
            'POST': ['manager.add_review'],
            'PUT': ['manager.change_review'],
            'PATCH': ['manager.change_review'],
            'DELETE': ['manager.delete_review'],
        }
        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)


class CustomServiceRecordPermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method == 'GET':
            return True
        perms_map = {
            'GET': ['manager.view_servicerecord'],
            'POST': ['manager.add_servicerecord'],
            'PUT': ['manager.change_servicerecord'],
            'PATCH': ['manager.change_servicerecord'],
            'DELETE': ['manager.delete_servicerecord'],
        }
        required_perms = perms_map.get(request.method, [])
        if not required_perms:
            return False
        return request.user.has_perms(required_perms)
