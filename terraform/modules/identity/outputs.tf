output "role_arn" {
  value       = aws_iam_role.agent_session_manager_role.arn
  description = "IAM Role ARN"
}
