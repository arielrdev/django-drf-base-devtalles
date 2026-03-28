from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwner(BasePermission): 
    def has_object_permission(self, request, view, obj):
        # Se evaluda el objeto y owner_id si es igual al mismo usuario que esta haciendo la petición
        # significa que esta autenticado y es el propietario
        return getattr(obj, "owner_id", None) == request.user.id
        
