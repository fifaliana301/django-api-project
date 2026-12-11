from rest_framework import permissions

# Create custom permission
class IsStaffPermission(permissions.DjangoModelPermissions):
    def has_permission(self, request, view):
        # return bool(request.user and request.user.is_staff)
        user = request.user
        if not (user and user.is_staff):
            return False

        perms_map = {
            'GET': 'product.view_product',
            'POST': 'product.add_product',
            'PUT': 'product.change_product',
            'PATCH': 'product.change_product',
            'DELETE': 'product.delete_product',
        }
        perm = perms_map.get(request.method)
        return user.has_perm(perm) if perm else True
    

# class IsStaffPermission(permissions.BasePermission):
#     def has_permission(self, request, view):
#         user = request.user
#         if not user.is_staff:
#             return False
#         perms = [
#             "product.view_product",
#             "product.add_product",
#             "product.delete_product",
#             "product.change_product",
#         ]
#         return any(user.has_perm(p) for p in perms)


# Django crée automatiquement 4 permissions par modèle (add, change, delete, view) lors de migrate.

# Elles sont stockées dans la table auth_permission, sous la forme "<nom_app>.<action>_<nom_modele>" :
#   - add_product      -> peut créer
#   - change_product   -> peut modifier
#   - delete_product   -> peut supprimer
#   - view_product     -> peut voir