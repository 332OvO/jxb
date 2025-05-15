from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home_view, name='home'),
    path('structure/', views.structure_view, name='structure'),
    path('guide/', views.experiment_guide_view, name='experiment_guide'),
    path('platform/', views.experiment_platform_view, name='experiment_platform'),
    path('experiment/<int:experiment_id>/step/<int:step>/', views.experiment_step_view, name='experiment_step'),
    path('history/', views.experiment_history_view, name='experiment_history'),
    path('experiment/<int:experiment_id>/', views.experiment_detail_view, name='experiment_detail'),
    path('experiment/<int:experiment_id>/delete/', views.experiment_delete_view, name='experiment_delete'),
    path('knowledge_graph/', views.knowledge_graph_view, name='knowledge_graph'),
    path('deepseek_assistant/', views.deepseek_assistant_view, name='deepseek_assistant'),
] 