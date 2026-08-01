output "cluster_id" {
  value       = aws_ecs_cluster.agent_session_manager_cluster.id
  description = "ECS Cluster ID"
}
