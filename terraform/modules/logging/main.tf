resource "aws_cloudwatch_log_group" "agent_session_manager_log_group" {
  name              = "/aws/agent-session-manager/agent-session-manager"
  retention_in_days = 30
}
