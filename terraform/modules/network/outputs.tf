output "vpc_id" {
  value       = aws_vpc.agent_session_manager_vpc.id
  description = "Provisioned VPC ID"
}
