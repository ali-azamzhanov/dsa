from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied
from .models import Post
from .serializers import PostSerializer


class IsOwnerOrReadOnly(permissions.BasePermission):
	def has_object_permission(self, request, view, obj):
		if request.method in permissions.SAFE_METHODS:
			return True
		return obj.owner == request.user


class PostViewSet(viewsets.ModelViewSet):
	queryset = Post.objects.order_by('-created_at')
	serializer_class = PostSerializer
	permission_classes = (permissions.IsAuthenticatedOrReadOnly,)

	def perform_create(self, serializer):
		serializer.save(owner=self.request.user)

	def get_permissions(self):
		if self.action in ['update', 'partial_update', 'destroy']:
			return [permissions.IsAuthenticated(), IsOwnerOrReadOnly()]
		return super().get_permissions()

